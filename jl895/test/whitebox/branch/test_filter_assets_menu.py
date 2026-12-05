# white box testing - branch testing
# tool: unittest, coverage.py (branch coverage)
# smallest set of tests that takes every branch in filter_assets_menu at least once
# line numbers are from src/filter_assets.py, T = true branch, F = false branch

import io
import json
import runpy
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from src import filter_assets as module
from src.filter_assets import filter_assets_menu

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture",
        "value": 120.0, "status": "In Use", "location": "Office"}


class TestFilterAssetsMenuBranch(unittest.TestCase):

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
            result = filter_assets_menu(self.path)
        return result, output.getvalue()

    # B1, line 92 F then T, line 95 T then F, line 99 T, line 125 T, lines 134 and 137 F, line 152 T
    def test_b1_file_missing(self):
        self.path.unlink()
        result, output = self.run_menu("1", "4", "", "", "")
        self.assertIs(result, True)
        self.assertIn("Unable to load assets", output)
        self.assertIn("Unable to filter assets", output)

    # B2, line 99 F, line 103 enter loop and loop ends, line 105 F, line 108 T
    def test_b2_no_options(self):
        self.write_json({"assets": [dict(LAPTOP, location=" ")]})
        result, output = self.run_menu("3", "")
        self.assertIn("There are no location values to filter by", output)

    # B3, line 105 T, line 108 F, line 113 enter loop and loop ends, line 117 F, line 119 T,
    #     line 152 F, line 155 F, line 162 enter loop and loop ends, line 164 T
    def test_b3_pick_category(self):
        result, output = self.run_menu("1", "1", "")
        self.assertIn("Current filters: category = Electronics", output)
        self.assertIn("750.00", output)
        self.assertIn("Matching assets: 1", output)

    # B4, line 117 T, line 119 F, line 164 F (value missing so shown as N/A)
    def test_b4_remove_filter_and_bad_pick(self):
        self.write_json({"assets": [LAPTOP, dict(DESK, value=None)]})
        result, output = self.run_menu("1", "", "1", "9", "")
        self.assertIn("N/A", output)
        self.assertIn("Matching assets: 2", output)
        self.assertIn("Invalid option", output)

    # B5, line 131 except taken, line 134 T, line 137 T
    def test_b5_bad_value_ranges(self):
        result, output = self.run_menu("4", "abc", "", "4", "-5", "", "4", "10", "5", "")
        self.assertEqual(output.count("Values must be non-negative numbers"), 2)
        self.assertIn("Minimum value cannot be more than maximum value", output)

    # B6, line 155 T
    def test_b6_no_matches(self):
        result, output = self.run_menu("4", "5000", "", "")
        self.assertIn("No assets match the current filters.\nMatching assets: 0", output)

    # B7, line 125 F, line 142 T then F
    def test_b7_clear_and_bad_choice(self):
        result, output = self.run_menu("5", "8", "")
        self.assertIn("Filters cleared", output)
        self.assertIn("Invalid option", output)

    # B8, line 177 T (line 177 F happens when the tests import the file)
    def test_b8_run_as_main(self):
        output = io.StringIO()
        with patch("builtins.input", side_effect=[""]), redirect_stdout(output):
            runpy.run_path(module.__file__, run_name="__main__")
        self.assertIn(" Filter Assets", output.getvalue())


if __name__ == "__main__":
    unittest.main()