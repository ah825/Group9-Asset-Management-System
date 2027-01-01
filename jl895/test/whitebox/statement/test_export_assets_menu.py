# white box testing - statement testing
# tool: unittest, coverage.py (statement coverage)
# small set of tests that runs every statement in export_assets_menu at least once
# line numbers are from src/export_assets.py, input() is faked with patch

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


class TestExportAssetsMenuStatement(unittest.TestCase):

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

    # S1, covers lines 78-82, 84, 88-91, 97-98, 104-106 (assets cant load)
    def test_s1_file_missing(self):
        self.path.unlink()
        result, output = self.run_menu("report", "")
        self.assertIs(result, False)
        self.assertIn("Unable to load assets or save the file", output)

    # S2, covers lines 85-86 (bad file name), 92-95 (bad details), 83 (enter to go back)
    def test_s2_bad_answers(self):
        result, output = self.run_menu("report?", "report", "price", "")
        self.assertIs(result, True)
        self.assertIn("File name cannot be blank or contain any of", output)
        self.assertIn("Details must be from the list and only entered once", output)

    # S3, covers lines 99-101 (file isnt replaced), 102 (file is replaced), 108-109, 112-113 (exported)
    def test_s3_file_exists(self):
        self.csv_path.write_text("old report", encoding="utf-8")
        result, output = self.run_menu("report", "name", "n", "report", "name", "y", "")
        self.assertIs(result, True)
        self.assertIn("Export cancelled", output)
        self.assertIn(f"Assets exported: 1\nSaved to: {self.csv_path}\n", output)
        self.assertEqual(self.csv_path.read_text(encoding="utf-8-sig"), "name\nDell Laptop\n")

    # S4, covers line 110 (there are no assets)
    def test_s4_no_assets(self):
        self.write_assets()
        result, output = self.run_menu("report", "", "")
        self.assertIs(result, True)
        self.assertIn("No assets to export", output)

    # S5, covers line 117 (file run on its own opens the menu)
    def test_s5_run_as_main(self):
        output = io.StringIO()
        with patch("builtins.input", side_effect=[""]), redirect_stdout(output):
            runpy.run_path(module.__file__, run_name="__main__")
        self.assertIn(" Export Assets to CSV", output.getvalue())


if __name__ == "__main__":
    unittest.main()