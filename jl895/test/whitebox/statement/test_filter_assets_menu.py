# white box testing - statement testing
# tool: unittest, coverage.py (statement coverage)
# smallest set of tests that runs every statement in filter_assets_menu at least once
# line numbers are from src/filter_assets.py, input() is faked with patch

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


class TestFilterAssetsMenuStatement(unittest.TestCase):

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

    # S1, covers lines 75-101 (assets cant load), 125-130, 140, 151-153 (filter fails)
    def test_s1_file_missing(self):
        self.path.unlink()
        result, output = self.run_menu("1", "4", "", "", "")
        self.assertIs(result, True)
        self.assertIn("Unable to load assets", output)
        self.assertIn("Unable to filter assets", output)

    # S2, covers lines 102-104, 107-110 (no location values)
    def test_s2_no_options(self):
        self.write_json({"assets": [dict(LAPTOP, location=" ")]})
        result, output = self.run_menu("3", "")
        self.assertIn("There are no location values to filter by", output)

    # S3, covers lines 106, 112-117, 119-120, 155, 159-174 (category picked and table shown)
    def test_s3_pick_category(self):
        result, output = self.run_menu("1", "1", "")
        self.assertIn("Current filters: category = Electronics", output)
        self.assertIn("750.00", output)
        self.assertIn("Matching assets: 1", output)

    # S4, covers lines 118, 122-123 (filter removed, then a bad pick)
    def test_s4_remove_filter_and_bad_pick(self):
        result, output = self.run_menu("1", "", "1", "9", "")
        self.assertIn("Matching assets: 2", output)
        self.assertIn("Invalid option", output)

    # S5, covers lines 131-139 (value range not a number, negative, then minimum more than maximum)
    def test_s5_bad_value_ranges(self):
        result, output = self.run_menu("4", "abc", "", "4", "-5", "", "4", "10", "5", "")
        self.assertEqual(output.count("Values must be non-negative numbers"), 2)
        self.assertIn("Minimum value cannot be more than maximum value", output)

    # S6, covers lines 156-157 (no assets match)
    def test_s6_no_matches(self):
        result, output = self.run_menu("4", "5000", "", "")
        self.assertIn("No assets match the current filters.\nMatching assets: 0", output)

    # S7, covers lines 143-145 (filters cleared), 148-149 (bad menu choice)
    def test_s7_clear_and_bad_choice(self):
        result, output = self.run_menu("5", "8", "")
        self.assertIn("Filters cleared", output)
        self.assertIn("Invalid option", output)

    # S8, covers line 178 (file run on its own opens the menu)
    def test_s8_run_as_main(self):
        output = io.StringIO()
        with patch("builtins.input", side_effect=[""]), redirect_stdout(output):
            runpy.run_path(module.__file__, run_name="__main__")
        self.assertIn(" Filter Assets", output.getvalue())


if __name__ == "__main__":
    unittest.main()