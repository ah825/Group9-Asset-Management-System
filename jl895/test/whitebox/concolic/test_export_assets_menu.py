# white box testing - concolic testing
# tool: unittest
# run 1 uses real answers, then each run after it flips one condition from the path, starting from the last
# n = file name typed in, d = details typed in, F = the details from d as a list, y = answer to the replace question
# R = what export_assets returns, c = R[0] the count, A = list of assets in the file

import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from src.export_assets import export_assets_menu

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}

BAD_NAME = "File name cannot be blank or contain any of"
BAD_DETAILS = "Details must be from the list and only entered once"
UNABLE = "Unable to load assets or save the file"


class TestExportAssetsMenuConcolic(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.folder = Path(self.temp.name)
        self.path = self.folder / "assets.json"
        self.csv_path = self.folder / "report.csv"
        self.write_assets(LAPTOP)

    def tearDown(self):
        self.temp.cleanup()

    def write_assets(self, *assets):
        self.path.write_text(json.dumps({"assets": list(assets)}), encoding="utf-8")

    # before_replace is run when the menu asks about replacing the file, it can change the assets at that point
    def run_menu(self, *answers, before_replace=None):
        output = io.StringIO()
        typed = iter(answers)

        def type_answer(prompt=""):
            if "replace it" in prompt and before_replace is not None:
                before_replace()
            return next(typed)

        with patch("builtins.input", side_effect=type_answer), redirect_stdout(output):
            result = export_assets_menu(self.path)
        return result, output.getvalue()

    def read_csv(self):
        return self.csv_path.read_text(encoding="utf-8-sig")

    # run 1 (starting input), n = "report", d = "name, value", A = [LAPTOP], then n = "" to go back
    # path: n isnt blank and n isnt ".csv" and n has no invalid characters
    #       and d isnt blank and F only has real details and F has no repeats
    #       and R isnt None and R is a tuple and c isnt 0 and the next n is blank
    def test_run1_starting_input(self):
        result, output = self.run_menu("report", "name, value", "")
        self.assertIs(result, True)
        self.assertIn(f"Assets exported: 1\nSaved to: {self.csv_path}\n", output)
        self.assertEqual(self.read_csv(), "name,value\nDell Laptop,750.0\n")

    # run 2, flip the next n is blank -> next n = "list" (a second file is made)
    def test_run2_second_export(self):
        result, output = self.run_menu("report", "name, value", "list", "name, value", "")
        self.assertIs(result, True)
        self.assertEqual(output.count("Assets exported: 1"), 2)
        self.assertTrue((self.folder / "list.csv").exists())

    # run 3, flip c isnt 0 -> A = []
    def test_run3_no_assets(self):
        self.write_assets()
        result, output = self.run_menu("report", "name, value", "")
        self.assertIs(result, True)
        self.assertIn("No assets to export", output)
        self.assertFalse(self.csv_path.exists())

    # run 4, flip R is a tuple -> the assets file is missing so R = False
    def test_run4_file_missing(self):
        self.path.unlink()
        result, output = self.run_menu("report", "name, value")
        self.assertIs(result, False)
        self.assertIn(UNABLE, output)

    # run 5, flip R isnt None -> report.csv is already there, y = "n"
    def test_run5_file_exists_not_replaced(self):
        self.csv_path.write_text("old report", encoding="utf-8")
        result, output = self.run_menu("report", "name, value", "n", "")
        self.assertIs(result, True)
        self.assertIn("Export cancelled", output)
        self.assertEqual(self.read_csv(), "old report")

    # run 6, run 5 checks y isnt y or yes, flip that -> y = "y"
    def test_run6_file_replaced(self):
        self.csv_path.write_text("old report", encoding="utf-8")
        result, output = self.run_menu("report", "name, value", "y", "")
        self.assertIs(result, True)
        self.assertIn("Assets exported: 1", output)
        self.assertEqual(self.read_csv(), "name,value\nDell Laptop,750.0\n")

    # run 7, run 6 checks c isnt 0 as well, flip that -> A = [] by the time y is typed in
    def test_run7_no_assets_when_replacing(self):
        self.csv_path.write_text("old report", encoding="utf-8")
        result, output = self.run_menu("report", "name, value", "y", "", before_replace=self.write_assets)
        self.assertIs(result, True)
        self.assertIn("No assets to export", output)
        self.assertEqual(self.read_csv(), "old report")

    # run 8, run 6 checks R is a tuple as well, flip that -> the assets file is gone by the time y is typed in
    def test_run8_file_missing_when_replacing(self):
        self.csv_path.write_text("old report", encoding="utf-8")
        result, output = self.run_menu("report", "name, value", "y", before_replace=self.path.unlink)
        self.assertIs(result, False)
        self.assertIn(UNABLE, output)
        self.assertEqual(self.read_csv(), "old report")

    # run 9, flip F has no repeats -> d = "name, name"
    def test_run9_detail_repeated(self):
        result, output = self.run_menu("report", "name, name", "")
        self.assertIs(result, True)
        self.assertIn(BAD_DETAILS, output)
        self.assertFalse(self.csv_path.exists())

    # run 10, flip F only has real details -> d = "name, price"
    def test_run10_detail_unknown(self):
        result, output = self.run_menu("report", "name, price", "")
        self.assertIs(result, True)
        self.assertIn(BAD_DETAILS, output)
        self.assertFalse(self.csv_path.exists())

    # run 11, flip d isnt blank -> d = "" (every detail is used)
    def test_run11_all_details(self):
        result, output = self.run_menu("report", "", "")
        self.assertIs(result, True)
        self.assertEqual(self.read_csv(), "asset_id,name,category,value,status,location\n"
                                          "1,Dell Laptop,Electronics,750.0,Available,Office\n")

    # run 12, flip n has no invalid characters -> n = "report?"
    def test_run12_name_invalid_character(self):
        result, output = self.run_menu("report?", "")
        self.assertIs(result, True)
        self.assertIn(BAD_NAME, output)

    # run 13, flip n isnt ".csv" -> n = ".csv"
    def test_run13_name_only_csv(self):
        result, output = self.run_menu(".csv", "")
        self.assertIs(result, True)
        self.assertIn(BAD_NAME, output)

    # run 14, flip n isnt blank -> n = ""
    def test_run14_name_blank(self):
        result, output = self.run_menu("")
        self.assertIs(result, True)
        self.assertEqual(output, "\n Export Assets to CSV\n")


if __name__ == "__main__":
    unittest.main()