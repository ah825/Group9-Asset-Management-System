# black box testing - category partition
# test cases come from the spec in export_assets.txt

import csv
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.export_assets import export_assets

LAPTOP = {"asset_id": 3, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
CHAIR = {"asset_id": 1, "name": "Office Chair", "category": "Furniture",
         "value": 60, "status": "In Use", "location": "Warehouse"}

# what the csv should have in it when every detail is exported
HEADINGS = ["asset_id", "name", "category", "value", "status", "location"]
LAPTOP_ROW = ["3", "Dell Laptop", "Electronics", "750.0", "Available", "Office"]
CHAIR_ROW = ["1", "Office Chair", "Furniture", "60", "In Use", "Warehouse"]


class TestExportAssetsCategoryPartition(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.folder = Path(self.temp.name)
        self.path = self.folder / "assets.json"
        self.csv_path = self.folder / "report.csv"
        self.write_json({"assets": [LAPTOP, CHAIR]})

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    def read_csv(self):
        with self.csv_path.open(newline="", encoding="utf-8-sig") as file:
            return list(csv.reader(file))

    # exports to report.csv then checks what was returned and every row in the file
    def check(self, rows, file_name="report", fields=None, replace=False):
        self.assertEqual(export_assets(file_name, fields, replace, self.path), (len(rows) - 1, self.csv_path))
        self.assertEqual(self.read_csv(), rows)

    # the export should return False and not make a csv
    def check_error(self, file_name="report", fields=None):
        self.assertIs(export_assets(file_name, fields, False, self.path), False)
        self.assertEqual(list(self.folder.glob("*.csv")), [])

    # combined cases, the file name is valid and every record is valid

    # TC1 - all the details, new file
    def test_tc1_all_details_new_file(self):
        self.check([HEADINGS, LAPTOP_ROW, CHAIR_ROW])

    # TC2 - all the details, replaces a file
    def test_tc2_all_details_replace(self):
        self.csv_path.write_text("old report", encoding="utf-8")
        self.check([HEADINGS, LAPTOP_ROW, CHAIR_ROW], replace=True)

    # TC3 - one detail, new file
    def test_tc3_one_detail_new_file(self):
        self.check([["name"], ["Dell Laptop"], ["Office Chair"]], fields=["name"])

    # TC4 - one detail, replaces a file
    def test_tc4_one_detail_replace(self):
        self.csv_path.write_text("old report", encoding="utf-8")
        self.check([["value"], ["750.0"], ["60"]], fields=["value"], replace=True)

    # TC5 - several details in a different order, new file
    def test_tc5_several_details_new_file(self):
        self.check([["location", "asset_id"], ["Office", "3"], ["Warehouse", "1"]],
                   fields=["location", "asset_id"])

    # TC6 - several details in a different order, replaces a file
    def test_tc6_several_details_replace(self):
        self.csv_path.write_text("old report", encoding="utf-8")
        self.check([["status", "name"], ["Available", "Dell Laptop"], ["In Use", "Office Chair"]],
                   fields=("status", "name"), replace=True)

    # single cases

    # TC7 - file name already has .csv so it isnt added again
    def test_tc7_name_with_csv(self):
        self.check([HEADINGS, LAPTOP_ROW, CHAIR_ROW], file_name="report.csv")

    # TC8 - capitals in .csv and spaces around the name
    def test_tc8_name_capitals_and_spaces(self):
        self.check([HEADINGS, LAPTOP_ROW, CHAIR_ROW], file_name="  report.CSV ")

    # TC9 - file already exists so None is returned and it isnt changed
    def test_tc9_file_exists_no_replace(self):
        self.csv_path.write_text("old report", encoding="utf-8")
        self.assertIsNone(export_assets("report", None, False, self.path))
        self.assertEqual(self.csv_path.read_text(encoding="utf-8"), "old report")

    # TC10 - no file path given so it uses the default file
    def test_tc10_default_path(self):
        data = self.folder / "data"
        data.mkdir()
        (data / "assets.json").write_text(json.dumps({"assets": [CHAIR]}), encoding="utf-8")
        self.csv_path = data / "report.csv"
        with patch("src.export_assets.PROJECT_ROOT", self.folder):
            self.assertEqual(export_assets("report"), (1, self.csv_path))
        self.assertEqual(self.read_csv(), [HEADINGS, CHAIR_ROW])

    # TC11 - file has an empty assets list so no csv is made
    def test_tc11_empty_assets_list(self):
        self.write_json({"assets": []})
        self.assertEqual(export_assets("report", None, False, self.path), (0, self.csv_path))
        self.assertFalse(self.csv_path.exists())

    # TC12 - some of the records arent dictionaries so they get skipped
    def test_tc12_some_records_not_dictionaries(self):
        self.write_json({"assets": ["Dell Laptop", LAPTOP, 5, None, CHAIR]})
        self.check([HEADINGS, LAPTOP_ROW, CHAIR_ROW])

    # TC13 - none of the records are dictionaries so no csv is made
    def test_tc13_no_records_are_dictionaries(self):
        self.write_json({"assets": ["Dell Laptop", 5, None]})
        self.assertEqual(export_assets("report", None, False, self.path), (0, self.csv_path))
        self.assertFalse(self.csv_path.exists())

    # TC14 - asset has no location so it is left blank
    def test_tc14_detail_missing(self):
        laptop = dict(LAPTOP)
        del laptop["location"]
        self.write_json({"assets": [laptop, CHAIR]})
        self.check([HEADINGS, LAPTOP_ROW[:5] + [""], CHAIR_ROW])

    # TC15 - asset has a value of null so it is left blank
    def test_tc15_detail_null(self):
        self.write_json({"assets": [LAPTOP, dict(CHAIR, value=None)]})
        self.check([HEADINGS, LAPTOP_ROW, ["1", "Office Chair", "Furniture", "", "In Use", "Warehouse"]])

    # TC16 - commas, quotes and accents stay in the same column
    def test_tc16_commas_quotes_and_accents(self):
        name = 'Café table, 30" wide'
        self.write_json({"assets": [dict(CHAIR, name=name)]})
        self.check([["name", "status"], [name, "In Use"]], fields=["name", "status"])

    # error cases, these should all return False

    # TC17 - file name is only spaces or empty
    def test_tc17_name_only_spaces(self):
        self.check_error(file_name="   ")
        self.check_error(file_name="")

    # TC18 - file name is only .csv
    def test_tc18_name_only_csv(self):
        self.check_error(file_name=".csv")
        self.check_error(file_name=" .CSV ")

    # TC19 - file name has a character that isnt allowed
    def test_tc19_name_character_not_allowed(self):
        for character in '<>:"/\\|?*':
            with self.subTest(character=character):
                self.check_error(file_name=f"my{character}report")

    # TC20 - file name isnt text
    def test_tc20_name_not_text(self):
        self.check_error(file_name=None)
        self.check_error(file_name=2027)

    # TC21 - no details in the list
    def test_tc21_details_empty(self):
        self.check_error(fields=[])

    # TC22 - details arent in a list
    def test_tc22_details_not_list(self):
        self.check_error(fields="name")
        self.check_error(fields=5)

    # TC23 - detail isnt one that assets have
    def test_tc23_detail_unknown(self):
        self.check_error(fields=["name", "price"])
        self.check_error(fields=["Name"])
        self.check_error(fields=[None])

    # TC24 - same detail twice
    def test_tc24_detail_twice(self):
        self.check_error(fields=["name", "value", "name"])

    # TC25 - a folder is already called report.csv so the file cant be saved
    def test_tc25_folder_with_same_name(self):
        self.csv_path.mkdir()
        self.assertIs(export_assets("report", None, True, self.path), False)

    # TC26 - file doesnt exist
    def test_tc26_file_missing(self):
        self.path.unlink()
        self.check_error()

    # TC27 - path is a folder not a file
    def test_tc27_path_is_directory(self):
        self.assertIs(export_assets("report", None, False, self.temp.name), False)

    # TC28 - path isnt a string or Path
    def test_tc28_path_not_text_or_path(self):
        self.assertIs(export_assets("report", None, False, 123), False)

    # TC29 - file has invalid json
    def test_tc29_invalid_json(self):
        self.path.write_text("{not valid json", encoding="utf-8")
        self.check_error()

    # TC30 - file isnt utf-8 text
    def test_tc30_not_utf8(self):
        self.path.write_bytes(b"\xff\xfe\xfa")
        self.check_error()

    # TC31 - json is a list instead of an object
    def test_tc31_json_not_object(self):
        self.write_json([LAPTOP, CHAIR])
        self.check_error()

    # TC32 - no assets key in the file
    def test_tc32_missing_assets_key(self):
        self.write_json({"items": [LAPTOP, CHAIR]})
        self.check_error()

    # TC33 - assets isnt a list
    def test_tc33_assets_not_list(self):
        self.write_json({"assets": "Dell Laptop"})
        self.check_error()


if __name__ == "__main__":
    unittest.main()