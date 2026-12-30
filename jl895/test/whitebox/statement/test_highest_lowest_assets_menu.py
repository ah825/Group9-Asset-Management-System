# white box testing - statement testing
# tool: unittest, coverage.py (statement coverage)
# smallest set of tests that runs every statement in highest_lowest_assets_menu at least once
# line numbers are from src/highest_lowest_assets.py, input() is faked with patch

import io
import json
import runpy
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from src import highest_lowest_assets as module
from src.highest_lowest_assets import highest_lowest_assets_menu

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture",
        "value": 120.0, "status": "In Use", "location": "Office"}


class TestHighestLowestAssetsMenuStatement(unittest.TestCase):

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
            result = highest_lowest_assets_menu(self.path)
        return result, output.getvalue()

    # S1, covers lines 68-75, 78, 82-83, 89-92 (assets cant load)
    def test_s1_file_missing(self):
        self.path.unlink()
        result, output = self.run_menu("1")
        self.assertIs(result, False)
        self.assertIn("Unable to load assets", output)

    # S2, covers lines 79-80 (bad menu choice), 84-87 (blank category),
    # 94-96, 99-100 (nothing in the category), 76 (enter to go back)
    def test_s2_bad_answers(self):
        result, output = self.run_menu("5", "2", "", "2", "vehicles", "")
        self.assertIs(result, True)
        self.assertIn("Invalid option", output)
        self.assertIn("Category cannot be blank", output)
        self.assertIn("No assets with a valid value found in 'vehicles'", output)

    # S3, covers line 97 (no assets at all)
    def test_s3_no_assets(self):
        self.write_json({"assets": []})
        result, output = self.run_menu("1", "")
        self.assertIs(result, True)
        self.assertIn("No assets with a valid value found\n", output)

    # S4, covers lines 102-115 (both tables shown)
    def test_s4_tables(self):
        result, output = self.run_menu("1", "")
        self.assertIs(result, True)
        highest, lowest = output.split("Lowest value\n")
        self.assertIn("Dell Laptop", highest)
        self.assertIn("750.00", highest)
        self.assertIn("Desk", lowest)
        self.assertIn("120.00", lowest)

    # S5, covers line 119 (file run on its own opens the menu)
    def test_s5_run_as_main(self):
        output = io.StringIO()
        with patch("builtins.input", side_effect=[""]), redirect_stdout(output):
            runpy.run_path(module.__file__, run_name="__main__")
        self.assertIn(" Highest and Lowest Value Assets", output.getvalue())


if __name__ == "__main__":
    unittest.main()