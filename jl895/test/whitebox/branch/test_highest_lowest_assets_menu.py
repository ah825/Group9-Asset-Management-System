# white box testing - branch testing
# tool: unittest, coverage.py (branch coverage)
# smallest set of tests that takes every branch in highest_lowest_assets_menu at least once
# line numbers are from src/highest_lowest_assets.py, T = true branch, F = false branch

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


class TestHighestLowestAssetsMenuBranch(unittest.TestCase):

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

    # B1, line 75 F, line 78 T (bad choice), line 78 F, line 83 T, line 85 T (blank category),
    #     line 85 F, line 90 F, line 95 T, line 96 F (nothing in the category), line 75 T (go back)
    def test_b1_bad_answers(self):
        result, output = self.run_menu("5", "2", "", "2", "vehicles", "")
        self.assertIs(result, True)
        self.assertIn("Invalid option", output)
        self.assertIn("Category cannot be blank", output)
        self.assertIn("No assets with a valid value found in 'vehicles'", output)

    # B2, line 83 F, line 90 T
    def test_b2_load_failed(self):
        self.path.unlink()
        result, output = self.run_menu("1")
        self.assertIs(result, False)
        self.assertIn("Unable to load assets", output)

    # B3, line 96 T
    def test_b3_no_assets(self):
        self.write_json({"assets": []})
        result, output = self.run_menu("1", "")
        self.assertIs(result, True)
        self.assertIn("No assets with a valid value found\n", output)

    # B4, line 95 F, line 103 enter loop and loop ends, line 107 enter loop and loop ends
    def test_b4_tables(self):
        result, output = self.run_menu("1", "")
        self.assertIs(result, True)
        highest, lowest = output.split("Lowest value\n")
        self.assertIn("Dell Laptop", highest)
        self.assertIn("Desk", lowest)

    # B5, line 118 T (line 118 F happens when the tests import the file)
    def test_b5_run_as_main(self):
        output = io.StringIO()
        with patch("builtins.input", side_effect=[""]), redirect_stdout(output):
            runpy.run_path(module.__file__, run_name="__main__")
        self.assertIn(" Highest and Lowest Value Assets", output.getvalue())


if __name__ == "__main__":
    unittest.main()