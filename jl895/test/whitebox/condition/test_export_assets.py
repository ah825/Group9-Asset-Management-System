# white box testing - condition testing
# tool: unittest
# every condition in export_assets is made True and False at least once
# each error type in the excepts is treated as its own condition

import csv
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.export_assets import export_assets

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture",
        "value": 120, "status": "In Use", "location": "Office"}

NAMES = [["name"], ["Dell Laptop"], ["Desk"]]


class TestExportAssetsCondition(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.folder = Path(self.temp.name)
        self.path = self.folder / "assets.json"
        self.csv_path = self.folder / "report.csv"
        self.write_json({"assets": [LAPTOP, DESK]})

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # checks report.csv was made with these rows in it
    def check_csv(self, result, rows):
        self.assertEqual(result, (len(rows) - 1, self.csv_path))
        with self.csv_path.open(newline="", encoding="utf-8-sig") as file:
            self.assertEqual(list(csv.reader(file)), rows)

    # file name checks

    # C1 not isinstance(file_name, str) -> True
    def test_c1_name_not_string_true(self):
        self.assertIs(export_assets(5, ["name"], False, self.path), False)

    # C1 -> False, C2 any(character in INVALID_CHARACTERS ...) -> True
    def test_c2_name_invalid_character_true(self):
        self.assertIs(export_assets("my:report", ["name"], False, self.path), False)

    # C2 -> False, C3 name.lower().endswith(".csv") -> False, C4 name == "" -> False
    def test_c2_c3_c4_valid_name_false(self):
        self.check_csv(export_assets("report", ["name"], False, self.path), NAMES)

    # C3 name.lower().endswith(".csv") -> True, C4 name == "" -> False
    def test_c3_name_ends_with_csv_true(self):
        self.check_csv(export_assets("report.CSV", ["name"], False, self.path), NAMES)

    # C3 -> False, C4 name == "" -> True
    def test_c4_name_blank_true(self):
        self.assertIs(export_assets("  ", ["name"], False, self.path), False)

    # checks on the details

    # C5 fields is None -> True, C6 -> False, C7 -> False
    def test_c5_fields_not_given_true(self):
        self.check_csv(export_assets("report", None, False, self.path), [
            ["asset_id", "name", "category", "value", "status", "location"],
            ["1", "Dell Laptop", "Electronics", "750.0", "Available", "Office"],
            ["2", "Desk", "Furniture", "120", "In Use", "Office"]])

    # C5 fields is None -> False, C6 not isinstance(fields, (list, tuple)) -> True
    def test_c6_fields_not_list_true(self):
        self.assertIs(export_assets("report", "name", False, self.path), False)

    # C6 -> False, C7 len(fields) == 0 -> True
    def test_c7_fields_empty_true(self):
        self.assertIs(export_assets("report", [], False, self.path), False)

    # C7 -> False, C8 field not in EXPORT_FIELDS -> True
    def test_c8_field_unknown_true(self):
        self.assertIs(export_assets("report", ["price"], False, self.path), False)

    # C8 -> False, C9 field in chosen -> True for the second one and False for the first
    def test_c9_field_repeated_true(self):
        self.assertIs(export_assets("report", ["name", "name"], False, self.path), False)

    # C8, C9 -> False for both details
    def test_c8_c9_different_fields_false(self):
        self.check_csv(export_assets("report", ("name", "value"), False, self.path),
                       [["name", "value"], ["Dell Laptop", "750.0"], ["Desk", "120"]])

    # file path checks

    # C10 file_path is not None -> True, C11 not isinstance(file_path, (str, Path)) -> True
    def test_c11_path_wrong_type_true(self):
        self.assertIs(export_assets("report", ["name"], False, 3.5), False)

    # C10 -> True, C11 -> False with a str path, C12 file_path is None -> False
    def test_c11_c12_string_path_false(self):
        self.check_csv(export_assets("report", ["name"], False, str(self.path)), NAMES)

    # C10 file_path is not None -> False, C12 file_path is None -> True
    def test_c10_c12_default_path(self):
        data = self.folder / "data"
        data.mkdir()
        (data / "assets.json").write_text(json.dumps({"assets": [DESK]}), encoding="utf-8")
        self.csv_path = data / "report.csv"
        with patch("src.export_assets.PROJECT_ROOT", self.folder):
            self.check_csv(export_assets("report", ["name"]), [["name"], ["Desk"]])

    # reading the file

    # C13 OSError raised -> True (missing file)
    def test_c13_os_error_missing_true(self):
        self.assertIs(export_assets("report", ["name"], False, self.folder / "nope.json"), False)

    # C13 OSError raised -> True (path is a folder)
    def test_c13_os_error_folder_true(self):
        self.assertIs(export_assets("report", ["name"], False, self.folder), False)

    # C14 ValueError raised -> True (bad json)
    def test_c14_value_error_json_true(self):
        self.path.write_text("{bad json", encoding="utf-8")
        self.assertIs(export_assets("report", ["name"], False, self.path), False)

    # C14 ValueError raised -> True (not utf-8)
    def test_c14_value_error_not_utf8_true(self):
        self.path.write_bytes(b"\xff\xfe")
        self.assertIs(export_assets("report", ["name"], False, self.path), False)

    # C13, C14 -> False, C15 not isinstance(data, dict) -> True
    def test_c15_data_not_dict_true(self):
        self.write_json([LAPTOP, DESK])
        self.assertIs(export_assets("report", ["name"], False, self.path), False)

    # C15 -> False, C16 not isinstance(assets, list) -> True
    def test_c16_assets_not_list_true(self):
        self.write_json({"assets": {"1": LAPTOP}})
        self.assertIs(export_assets("report", ["name"], False, self.path), False)

    # making the rows

    # C16 -> False, C17 isinstance(asset, dict) -> False for the junk and True for the others, C19 not rows -> False
    def test_c17_asset_not_dict_false(self):
        self.write_json({"assets": ["junk", LAPTOP, DESK]})
        self.check_csv(export_assets("report", ["name"], False, self.path), NAMES)

    # C18 asset.get(field) is not None -> False for the missing name and the null name, True for the desk
    def test_c18_detail_missing_false(self):
        self.write_json({"assets": [{"asset_id": 3}, dict(LAPTOP, name=None), DESK]})
        self.check_csv(export_assets("report", ["name"], False, self.path), [["name"], [""], [""], ["Desk"]])

    # C19 not rows -> True
    def test_c19_no_rows_true(self):
        self.write_json({"assets": []})
        self.assertEqual(export_assets("report", ["name"], False, self.path), (0, self.csv_path))
        self.assertFalse(self.csv_path.exists())

    # saving the csv

    # C20 replace -> True
    def test_c20_replace_true(self):
        self.csv_path.write_text("old report", encoding="utf-8")
        self.check_csv(export_assets("report", ["name"], True, self.path), NAMES)

    # C20 replace -> False, C21 FileExistsError raised -> True
    def test_c21_file_exists_true(self):
        self.csv_path.write_text("old report", encoding="utf-8")
        self.assertIsNone(export_assets("report", ["name"], False, self.path))
        self.assertEqual(self.csv_path.read_text(encoding="utf-8"), "old report")

    # C21 -> False, C22 OSError raised -> True (a folder is already called report.csv)
    def test_c22_os_error_saving_true(self):
        self.csv_path.mkdir()
        self.assertIs(export_assets("report", ["name"], True, self.path), False)

    # C22 -> False, C23 ValueError raised -> True (half of an emoji cant be saved as utf-8)
    def test_c23_value_error_saving_true(self):
        self.write_json({"assets": [dict(LAPTOP, name="\ud83d")]})
        self.assertIs(export_assets("report", ["name"], False, self.path), False)

    # C20, C21, C22, C23 -> False
    def test_c21_c22_c23_new_file_false(self):
        self.write_json({"assets": [DESK]})
        self.check_csv(export_assets("report", ["name"], False, self.path), [["name"], ["Desk"]])


if __name__ == "__main__":
    unittest.main()