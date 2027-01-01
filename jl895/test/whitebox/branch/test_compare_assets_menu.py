# white box testing - branch testing
# tool: unittest, coverage.py (branch coverage)
# small set of tests that takes every branch in compare_assets_menu at least once
# line numbers are from src/compare_assets.py, T = true branch, F = false branch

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


class TestCompareAssetsMenuBranch(unittest.TestCase):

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

    # B1, line 82 F, line 86 T (id isnt a number), line 86 F, line 89 T (both ids are the same),
    #     line 89 F, line 94 F, line 99 T, line 100 enter loop and loop ends (an id doesnt exist), line 82 T (go back)
    def test_b1_bad_answers(self):
        result, output = self.run_menu("abc", "2", "1", "1", "1", "9", "")
        self.assertIs(result, True)
        self.assertIn("Asset ids must be positive whole numbers", output)
        self.assertIn("Enter two different asset ids", output)
        self.assertIn("No asset found with id 9", output)

    # B2, line 94 T
    def test_b2_load_failed(self):
        self.path.unlink()
        result, output = self.run_menu("1", "2")
        self.assertIs(result, False)
        self.assertIn("Unable to load assets", output)

    # B3, line 99 F, line 107 enter loop and loop ends, line 115 F
    def test_b3_table(self):
        result, output = self.run_menu("1", "2", "")
        self.assertIs(result, True)
        self.assertIn("Dell Laptop", output)
        self.assertIn("Difference in value: 630.00", output)

    # B4, line 115 T
    def test_b4_no_difference(self):
        self.write_assets(LAPTOP, dict(DESK, value="free"))
        result, output = self.run_menu("1", "2", "")
        self.assertIs(result, True)
        self.assertIn("Difference in value: N/A", output)

    # B5, line 121 T (line 121 F happens when the tests import the file)
    def test_b5_run_as_main(self):
        output = io.StringIO()
        with patch("builtins.input", side_effect=[""]), redirect_stdout(output):
            runpy.run_path(module.__file__, run_name="__main__")
        self.assertIn(" Compare Two Assets", output.getvalue())


if __name__ == "__main__":
    unittest.main()