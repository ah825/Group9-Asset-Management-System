# white box testing - branch testing
# tool: unittest, coverage.py (branch coverage)
# smallest set of tests that takes every branch in pick_assets_menu at least once
# line numbers are from src/pick_assets.py, T = true branch, F = false branch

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


class TestPickAssetsMenuBranch(unittest.TestCase):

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

    # B1, line 66 F, line 72 except taken, line 74 T (not a number), line 74 F, line 79 F, line 83 F,
    #     line 87 T, line 88 F (nothing in the location), line 66 T (go back)
    def test_b1_bad_answers(self):
        result, output = self.run_menu("abc", "1", "garage", "")
        self.assertIs(result, True)
        self.assertIn("Enter a whole number of at least 1", output)
        self.assertIn("No assets to pick from in 'garage'", output)

    # B2, line 79 T, line 83 T
    def test_b2_load_failed(self):
        self.path.unlink()
        result, output = self.run_menu("1", "")
        self.assertIs(result, False)
        self.assertIn("Unable to load assets", output)

    # B3, line 88 T
    def test_b3_no_assets(self):
        self.write_json({"assets": []})
        result, output = self.run_menu("1", "", "")
        self.assertIs(result, True)
        self.assertIn("No assets to pick from\n", output)

    # B4, line 87 F, line 94 F (first pick) and T (second pick), line 101 enter loop and loop ends
    def test_b4_enough_then_fewer(self):
        result, output = self.run_menu("2", "", "3", "", "")
        self.assertIs(result, True)
        first, second = output.split("You asked for 3 but only 2 could be picked\n")
        for table in (first, second):
            self.assertIn("Assets to check: 2", table)
            self.assertIn("Dell Laptop", table)
            self.assertIn("Desk", table)

    # B5, line 111 T (line 111 F happens when the tests import the file)
    def test_b5_run_as_main(self):
        output = io.StringIO()
        with patch("builtins.input", side_effect=[""]), redirect_stdout(output):
            runpy.run_path(module.__file__, run_name="__main__")
        self.assertIn(" Pick Assets for Audit", output.getvalue())


if __name__ == "__main__":
    unittest.main()