# white box testing - statement testing
# tool: unittest, coverage.py (statement coverage)
# smallest set of tests that runs every statement in search_assets_menu at least once
# line numbers are from src/search_assets.py, input() is faked with patch

import io
import json
import runpy
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from src import search_assets as module
from src.search_assets import search_assets_menu

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture",
        "value": 120.0, "status": "In Use", "location": "Office"}


class TestSearchAssetsMenuStatement(unittest.TestCase):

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
            result = search_assets_menu(self.path)
        return result, output.getvalue()

    # S1, covers lines 62-67, 69, 72, 76-77, 79, 82, 86-89 (assets cant load)
    def test_s1_file_missing(self):
        self.path.unlink()
        result, output = self.run_menu("1", "dell")
        self.assertIs(result, False)
        self.assertIn("Unable to load assets", output)

    # S2, covers lines 73-74 (bad menu choice), 80-81 (blank search), 83-84 (bad id),
    # 91-93 (nothing found), 70 (enter to go back)
    def test_s2_bad_answers(self):
        result, output = self.run_menu("5", "1", "", "2", "0", "2", "9", "")
        self.assertIs(result, True)
        self.assertIn("Invalid option", output)
        self.assertIn("Search cannot be blank", output)
        self.assertIn("Asset id must be a positive whole number", output)
        self.assertIn("No assets found for asset id '9'", output)

    # S3, covers lines 95-110 (table shown)
    def test_s3_table(self):
        result, output = self.run_menu("1", "dell", "")
        self.assertIn("Dell Laptop", output)
        self.assertIn("750.00", output)
        self.assertIn("Assets found: 1", output)

    # S4, covers line 114 (file run on its own opens the menu)
    def test_s4_run_as_main(self):
        output = io.StringIO()
        with patch("builtins.input", side_effect=[""]), redirect_stdout(output):
            runpy.run_path(module.__file__, run_name="__main__")
        self.assertIn(" Search Assets", output.getvalue())


if __name__ == "__main__":
    unittest.main()