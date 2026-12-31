# white box testing - statement testing
# tool: unittest, coverage.py (statement coverage)
# smallest set of tests that runs every statement in pick_assets_menu at least once
# line numbers are from src/pick_assets.py, input() is faked with patch

import io
import json
import runpy
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from src import pick_assets as module
from src.pick_assets import pick_assets_menu

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture",
        "value": 120.0, "status": "In Use", "location": "Office"}


class TestPickAssetsMenuStatement(unittest.TestCase):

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
            result = pick_assets_menu(self.path)
        return result, output.getvalue()

    # S1, covers lines 62-66, 70-71, 74, 78-80, 82-85 (assets cant load)
    def test_s1_file_missing(self):
        self.path.unlink()
        result, output = self.run_menu("1", "")
        self.assertIs(result, False)
        self.assertIn("Unable to load assets", output)

    # S2, covers lines 72-73, 75-76 (not a number), 87-88, 91-92 (nothing in the location),
    # 67 (enter to go back)
    def test_s2_bad_answers(self):
        result, output = self.run_menu("abc", "1", "garage", "")
        self.assertIs(result, True)
        self.assertIn("Enter a whole number of at least 1", output)
        self.assertIn("No assets to pick from in 'garage'", output)

    # S3, covers line 89 (no assets at all)
    def test_s3_no_assets(self):
        self.write_json({"assets": []})
        result, output = self.run_menu("1", "", "")
        self.assertIs(result, True)
        self.assertIn("No assets to pick from\n", output)

    # S4, covers lines 94-108 (table shown, with the message about fewer assets)
    def test_s4_table(self):
        result, output = self.run_menu("3", "", "")
        self.assertIs(result, True)
        self.assertIn("You asked for 3 but only 2 could be picked", output)
        self.assertIn("Assets to check: 2", output)
        self.assertIn("Dell Laptop", output)
        self.assertIn("Desk", output)

    # S5, covers line 112 (file run on its own opens the menu)
    def test_s5_run_as_main(self):
        output = io.StringIO()
        with patch("builtins.input", side_effect=[""]), redirect_stdout(output):
            runpy.run_path(module.__file__, run_name="__main__")
        self.assertIn(" Pick Assets for Audit", output.getvalue())


if __name__ == "__main__":
    unittest.main()