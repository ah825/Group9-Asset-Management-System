# white box testing - statement testing
# tool: unittest, coverage.py (statement coverage)
# small set of tests that runs every statement in compare_assets_menu at least once
# line numbers are from src/compare_assets.py, input() is faked with patch

import io
import json
import runpy
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from src import compare_assets as module
from src.compare_assets import compare_assets_menu

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "status": "Available", "location": "Office", "value": 750.0}
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture",
        "status": "In Use", "location": "Office", "value": 120.0}


class TestCompareAssetsMenuStatement(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_assets(LAPTOP, DESK)

    def tearDown(self):
        self.temp.cleanup()

    def write_assets(self, *assets):
        self.path.write_text(json.dumps({"assets": list(assets)}), encoding="utf-8")

    def run_menu(self, *answers):
        output = io.StringIO()
        with patch("builtins.input", side_effect=list(answers)), redirect_stdout(output):
            result = compare_assets_menu(self.path)
        return result, output.getvalue()

    # S1, covers lines 78-82, 84-86, 89, 93-96 (assets cant load)
    def test_s1_file_missing(self):
        self.path.unlink()
        result, output = self.run_menu("1", "2")
        self.assertIs(result, False)
        self.assertIn("Unable to load assets", output)

    # S2, covers lines 87-88 (id isnt a number), 90-91 (both ids are the same),
    # 98-102 (an id doesnt exist), 83 (enter to go back)
    def test_s2_bad_answers(self):
        result, output = self.run_menu("abc", "2", "1", "1", "1", "9", "")
        self.assertIs(result, True)
        self.assertIn("Asset ids must be positive whole numbers", output)
        self.assertIn("Enter two different asset ids", output)
        self.assertIn("No asset found with id 9", output)

    # S3, covers lines 104-115, 118 (table shown with a difference)
    def test_s3_table(self):
        result, output = self.run_menu("1", "2", "")
        self.assertIs(result, True)
        self.assertIn("Dell Laptop", output)
        self.assertIn("Different", output)
        self.assertIn("Same", output)
        self.assertIn("Difference in value: 630.00", output)

    # S4, covers line 116 (one of the values isnt valid so there is no difference)
    def test_s4_no_difference(self):
        self.write_assets(LAPTOP, dict(DESK, value="free"))
        result, output = self.run_menu("1", "2", "")
        self.assertIs(result, True)
        self.assertIn("Difference in value: N/A", output)

    # S5, covers line 122 (file run on its own opens the menu)
    def test_s5_run_as_main(self):
        output = io.StringIO()
        with patch("builtins.input", side_effect=[""]), redirect_stdout(output):
            runpy.run_path(module.__file__, run_name="__main__")
        self.assertIn(" Compare Two Assets", output.getvalue())


if __name__ == "__main__":
    unittest.main()