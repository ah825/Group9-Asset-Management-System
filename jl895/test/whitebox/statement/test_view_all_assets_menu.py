# white box testing - statement testing
# tool: unittest, coverage.py (statement coverage)
# smallest set of tests that runs every statement in view_all_assets_menu at least once
# line numbers are from src/view_all_assets.py, input() is faked with patch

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


class TestViewAllAssetsMenuStatement(unittest.TestCase):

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

    # S1, covers lines 62-72 (assets cant load)
    def test_s1_file_missing(self):
        self.path.unlink()
        result, output = self.run_menu()
        self.assertIs(result, False)
        self.assertIn("Unable to load assets", output)

    # S2, covers lines 86 (no assets), 133-134, 138-141 (no categories), 115 (enter to go back)
    def test_s2_no_assets(self):
        self.write_json({"assets": []})
        result, output = self.run_menu("2", "")
        self.assertIs(result, True)
        self.assertIn("There are no assets to view", output)
        self.assertIn("There are no categories to view", output)

    # S3, covers lines 88-107 (table shown), 118-121, 124-125, 128-129 (sorted by value descending)
    def test_s3_sort(self):
        result, output = self.run_menu("1", "4", "2", "")
        self.assertIn("Sorted by: value (descending)", output)
        self.assertIn("750.00", output)
        self.assertIn("Total value: 870.00", output)

    # S4, covers lines 122-123 (bad field number), 126-127 (bad direction)
    def test_s4_bad_sort_answers(self):
        result, output = self.run_menu("1", "7", "1", "1", "3", "")
        self.assertEqual(output.count("Invalid option"), 2)

    # S5, covers lines 76-77, 80 (one category shown), 135-137, 143-152 (category picked, removed, then a bad pick)
    def test_s5_pick_category(self):
        result, output = self.run_menu("2", "1", "2", "", "2", "9", "")
        self.assertIn("Category: Electronics", output)
        self.assertIn("Total assets: 1", output)
        self.assertIn("Invalid option", output)

    # S6, covers lines 78-79 (category cant load)
    def test_s6_category_failed(self):
        with patch("src.view_all_assets.organise_categories", return_value=False):
            result, output = self.run_menu("2", "1")
        self.assertIs(result, False)
        self.assertIn("Unable to load category", output)

    # S7, covers lines 154-155 (filter menu opened), 157-158 (bad menu choice)
    def test_s7_filter_and_bad_choice(self):
        with patch("src.view_all_assets.filter_assets_menu") as filter_menu:
            result, output = self.run_menu("3", "8", "")
        filter_menu.assert_called_once_with(self.path)
        self.assertIn("Invalid option", output)

    # S8, covers line 162 (file run on its own opens the menu)
    def test_s8_run_as_main(self):
        output = io.StringIO()
        with patch("builtins.input", side_effect=[""]), redirect_stdout(output):
            runpy.run_path(module.__file__, run_name="__main__")
        self.assertIn(" View All Assets", output.getvalue())


if __name__ == "__main__":
    unittest.main()