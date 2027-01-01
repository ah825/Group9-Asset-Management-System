# white box testing - condition testing
# tool: unittest
# every condition in export_assets_menu is made True and False at least once
# input() is faked with patch so each test types a list of answers into the menu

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
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture",
        "value": 120, "status": "In Use", "location": "Office"}

BAD_NAME = "File name cannot be blank or contain any of"
BAD_DETAILS = "Details must be from the list and only entered once"


class TestExportAssetsMenuCondition(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.csv_path = Path(self.temp.name) / "report.csv"
        self.write_json({"assets": [LAPTOP, DESK]})

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    def run_menu(self, *answers):
        output = io.StringIO()
        with patch("builtins.input", side_effect=list(answers)), redirect_stdout(output):
            result = export_assets_menu(self.path)
        return result, output.getvalue()

    # the first line in report.csv, it has the details that were exported
    def headings(self):
        return self.csv_path.read_text(encoding="utf-8-sig").splitlines()[0]

    # the file name

    # M1 file_name == "" -> True
    def test_m1_name_blank_true(self):
        result, output = self.run_menu("")
        self.assertIs(result, True)
        self.assertEqual(output, "\n Export Assets to CSV\n")

    # M1 -> False, M2 file_name.lower() == ".csv" -> True
    def test_m2_name_only_csv_true(self):
        result, output = self.run_menu(".CSV", "")
        self.assertIs(result, True)
        self.assertIn(BAD_NAME, output)

    # M2 -> False, M3 any(character in INVALID_CHARACTERS ...) -> True
    def test_m3_name_invalid_character_true(self):
        result, output = self.run_menu("what?", "")
        self.assertIs(result, True)
        self.assertIn(BAD_NAME, output)

    # the details

    # M1, M2, M3 -> False, M4 answer != "" -> False
    def test_m4_details_not_given_false(self):
        result, output = self.run_menu("report", "", "")
        self.assertIs(result, True)
        self.assertNotIn(BAD_NAME, output)
        self.assertEqual(self.headings(), "asset_id,name,category,value,status,location")

    # M4 -> True, M5 any(field not in EXPORT_FIELDS ...) -> True
    def test_m5_unknown_detail_true(self):
        result, output = self.run_menu("report", "name, colour", "")
        self.assertIn(BAD_DETAILS, output)
        self.assertFalse(self.csv_path.exists())

    # M5 -> False, M6 len(set(fields)) != len(fields) -> True
    def test_m6_repeated_detail_true(self):
        result, output = self.run_menu("report", "name, name", "")
        self.assertIn(BAD_DETAILS, output)
        self.assertFalse(self.csv_path.exists())

    # M4 -> True, M5, M6 -> False
    def test_m5_m6_valid_details_false(self):
        result, output = self.run_menu("report", "name, value", "")
        self.assertNotIn(BAD_DETAILS, output)
        self.assertEqual(self.headings(), "name,value")

    # the results

    # M7 results is None -> True, M8 answer not in ("y", "yes") -> True
    def test_m8_not_replaced_true(self):
        self.csv_path.write_text("old report", encoding="utf-8")
        result, output = self.run_menu("report", "", "n", "")
        self.assertIs(result, True)
        self.assertIn("Export cancelled", output)
        self.assertEqual(self.headings(), "old report")

    # M7 -> True, M8 answer not in ("y", "yes") -> False
    def test_m8_replaced_false(self):
        self.csv_path.write_text("old report", encoding="utf-8")
        result, output = self.run_menu("report", "name", "y", "")
        self.assertIs(result, True)
        self.assertNotIn("Export cancelled", output)
        self.assertEqual(self.headings(), "name")

    # M7 -> False, M9 not isinstance(results, tuple) -> True
    def test_m9_load_failed_true(self):
        self.path.unlink()
        result, output = self.run_menu("report", "")
        self.assertIs(result, False)
        self.assertIn("Unable to load assets or save the file", output)

    # M9 -> False, M10 count == 0 -> True
    def test_m10_nothing_exported_true(self):
        self.write_json({"assets": []})
        result, output = self.run_menu("report", "", "")
        self.assertIs(result, True)
        self.assertIn("No assets to export", output)
        self.assertFalse(self.csv_path.exists())

    # M7, M9 -> False, M10 count == 0 -> False
    def test_m7_m9_m10_exported_false(self):
        result, output = self.run_menu("report", "", "")
        self.assertIs(result, True)
        self.assertIn("Assets exported: 2", output)
        self.assertNotIn("No assets to export", output)


if __name__ == "__main__":
    unittest.main()