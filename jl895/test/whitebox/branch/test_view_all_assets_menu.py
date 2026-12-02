# white box testing - branch testing
# tool: unittest, coverage.py (branch coverage)
# smallest set of tests that takes every branch in view_all_assets_menu at least once
# line numbers are from src/view_all_assets.py, T = true branch, F = false branch

import io
import json
import runpy
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from src import view_all_assets as module
from src.view_all_assets import view_all_assets_menu

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture",
        "value": 120.0, "status": "In Use", "location": "Office"}


class TestViewAllAssetsMenuBranch(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_json({"assets": [LAPTOP, DESK]})

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    def run_menu(self, *answers):
        output = io.StringIO()
        with patch("builtins.input", side_effect=list(answers)), redirect_stdout(output):
            result = view_all_assets_menu(self.path)
        return result, output.getvalue()

    # B1, line 70 T
    def test_b1_file_missing(self):
        self.path.unlink()
        result, output = self.run_menu()
        self.assertIs(result, False)
        self.assertIn("Unable to load assets", output)

    # B2, line 70 F, line 75 F, line 85 T, line 93 loop never runs, line 114 F then T,
    #     line 117 F, line 131 T, line 134 loop never runs, line 139 T
    def test_b2_no_assets(self):
        self.write_json({"assets": []})
        result, output = self.run_menu("2", "")
        self.assertIs(result, True)
        self.assertIn("There are no assets to view", output)
        self.assertIn("There are no categories to view", output)

    # B3, line 85 F, line 93 enter loop and loop ends, line 95 T, line 117 T,
    #     line 118 enter loop and loop ends, lines 121 and 125 F
    def test_b3_sort(self):
        result, output = self.run_menu("1", "4", "2", "")
        self.assertIn("Sorted by: value (descending)", output)
        self.assertIn("Total value: 870.00", output)

    # B4, line 121 T (bad field number), line 125 T (bad direction)
    def test_b4_bad_sort_answers(self):
        result, output = self.run_menu("1", "7", "1", "1", "3", "")
        self.assertEqual(output.count("Invalid option"), 2)

    # B5, line 75 T, line 77 F, line 95 F, line 134 enter loop and loop ends, line 136 T and F,
    #     line 139 F, line 143 enter loop and loop ends, line 147 F then T, line 149 T then F
    def test_b5_pick_category(self):
        no_category = dict(DESK, value=None, category=" ")    # line 95 F, line 136 F
        self.write_json({"assets": [LAPTOP, no_category]})
        result, output = self.run_menu("2", "1", "2", "", "2", "9", "")
        self.assertIn("Category: Electronics", output)
        self.assertIn("N/A", output)
        self.assertIn("Invalid option", output)

    # B6, line 77 T
    def test_b6_category_failed(self):
        with patch("src.view_all_assets.organise_categories", return_value=False):
            result, output = self.run_menu("2", "1")
        self.assertIs(result, False)
        self.assertIn("Unable to load category", output)

    # B7, line 131 F, line 154 T then F
    def test_b7_filter_and_bad_choice(self):
        with patch("src.view_all_assets.filter_assets_menu") as filter_menu:
            result, output = self.run_menu("3", "8", "")
        filter_menu.assert_called_once_with(self.path)
        self.assertIn("Invalid option", output)

    # B8, line 161 T (line 161 F happens when the tests import the file)
    def test_b8_run_as_main(self):
        output = io.StringIO()
        with patch("builtins.input", side_effect=[""]), redirect_stdout(output):
            runpy.run_path(module.__file__, run_name="__main__")
        self.assertIn(" View All Assets", output.getvalue())


if __name__ == "__main__":
    unittest.main()