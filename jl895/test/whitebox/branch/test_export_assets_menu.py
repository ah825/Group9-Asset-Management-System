# white box testing - branch testing
# tool: unittest, coverage.py (branch coverage)
# small set of tests that takes every branch in export_assets_menu at least once
# line numbers are from src/export_assets.py, T = true branch, F = false branch

import io
import json
import runpy
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from src import export_assets as module
from src.export_assets import export_assets_menu

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}


class TestExportAssetsMenuBranch(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.csv_path = Path(self.temp.name) / "report.csv"
        self.write_assets(LAPTOP)

    def tearDown(self):
        self.temp.cleanup()

    def write_assets(self, *assets):
        self.path.write_text(json.dumps({"assets": list(assets)}), encoding="utf-8")

    def run_menu(self, *answers):
        output = io.StringIO()
        with patch("builtins.input", side_effect=list(answers)), redirect_stdout(output):
            result = export_assets_menu(self.path)
        return result, output.getvalue()

    # B1, line 82 F, line 84 T (bad file name), line 84 F, line 91 T, line 93 T (bad details), line 82 T (go back)
    def test_b1_bad_answers(self):
        result, output = self.run_menu(".csv", "report", "name, name", "")
        self.assertIs(result, True)
        self.assertIn("File name cannot be blank or contain any of", output)
        self.assertIn("Details must be from the list and only entered once", output)

    # B2, line 91 F, line 98 F, line 104 T
    def test_b2_load_failed(self):
        self.path.unlink()
        result, output = self.run_menu("report", "")
        self.assertIs(result, False)
        self.assertIn("Unable to load assets or save the file", output)

    # B3, line 93 F, line 98 T, line 99 T (file isnt replaced), line 99 F (file is replaced), line 104 F, line 109 F
    def test_b3_file_exists(self):
        self.csv_path.write_text("old report", encoding="utf-8")
        result, output = self.run_menu("report", "value", "no", "report", "value", "yes", "")
        self.assertIs(result, True)
        self.assertIn("Export cancelled", output)
        self.assertIn(f"Assets exported: 1\nSaved to: {self.csv_path}\n", output)
        self.assertEqual(self.csv_path.read_text(encoding="utf-8-sig"), "value\n750.0\n")

    # B4, line 109 T
    def test_b4_no_assets(self):
        self.write_assets()
        result, output = self.run_menu("report", "", "")
        self.assertIs(result, True)
        self.assertIn("No assets to export", output)

    # B5, line 116 T (line 116 F happens when the tests import the file)
    def test_b5_run_as_main(self):
        output = io.StringIO()
        with patch("builtins.input", side_effect=[""]), redirect_stdout(output):
            runpy.run_path(module.__file__, run_name="__main__")
        self.assertIn(" Export Assets to CSV", output.getvalue())


if __name__ == "__main__":
    unittest.main()