# white box testing - branch testing
# tool: unittest, coverage.py (branch coverage)
# smallest set of tests that takes every branch in search_assets_menu at least once
# line numbers are from src/search_assets.py, T = true branch, F = false branch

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
MONITOR = {"asset_id": 2, "name": "Dell Monitor", "category": "Electronics",
           "value": "unknown", "status": "In Use", "location": "Warehouse"}


class TestSearchAssetsMenuBranch(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_json({"assets": [LAPTOP, MONITOR]})

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    def run_menu(self, *answers):
        output = io.StringIO()
        with patch("builtins.input", side_effect=list(answers)), redirect_stdout(output):
            result = search_assets_menu(self.path)
        return result, output.getvalue()

    # B1, line 69 T
    def test_b1_go_back(self):
        result, output = self.run_menu("")
        self.assertIs(result, True)

    # B2, line 69 F, line 72 T (bad choice), line 72 F, line 79 T (blank search),
    #     line 79 F, line 82 T (bad id), line 82 F, line 87 F, line 91 T (nothing found)
    def test_b2_bad_answers(self):
        result, output = self.run_menu("5", "1", "", "2", "0", "2", "9", "")
        self.assertIs(result, True)
        self.assertIn("Invalid option", output)
        self.assertIn("Search cannot be blank", output)
        self.assertIn("Asset id must be a positive whole number", output)
        self.assertIn("No assets found for asset id '9'", output)

    # B3, line 87 T
    def test_b3_load_failed(self):
        self.path.unlink()
        result, output = self.run_menu("1", "dell")
        self.assertIs(result, False)
        self.assertIn("Unable to load assets", output)

    # B4, line 91 F, line 98 enter loop and loop ends, line 100 T and F
    def test_b4_table(self):
        result, output = self.run_menu("1", "dell", "")
        self.assertIn("750.00", output)
        self.assertIn("unknown", output)
        self.assertIn("Assets found: 2", output)

    # B5, line 113 T (line 113 F happens when the tests import the file)
    def test_b5_run_as_main(self):
        output = io.StringIO()
        with patch("builtins.input", side_effect=[""]), redirect_stdout(output):
            runpy.run_path(module.__file__, run_name="__main__")
        self.assertIn(" Search Assets", output.getvalue())


if __name__ == "__main__":
    unittest.main()