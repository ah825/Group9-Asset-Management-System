# black box testing - category partition
# test cases come from the spec in export_assets_menu.txt
# input() is faked with patch so each test types a list of answers into the menu

import csv
import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from src.export_assets import export_assets_menu

LAPTOP = {"asset_id": 3, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
CHAIR = {"asset_id": 1, "name": "Office Chair", "category": "Furniture",
         "value": 60, "status": "In Use", "location": "Warehouse"}

# what the csv should have in it with every detail and with only the name and value
ALL_ROWS = [
    ["asset_id", "name", "category", "value", "status", "location"],
    ["3", "Dell Laptop", "Electronics", "750.0", "Available", "Office"],
    ["1", "Office Chair", "Furniture", "60", "In Use", "Warehouse"],
]
NAME_AND_VALUE_ROWS = [["name", "value"], ["Dell Laptop", "750.0"], ["Office Chair", "60"]]

BAD_NAME = 'File name cannot be blank or contain any of <>:"/\\|?*\n'
BAD_DETAILS = "Details must be from the list and only entered once\n"


class TestExportAssetsMenuCategoryPartition(unittest.TestCase):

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

    # makes a report.csv that is already there before the export
    def write_old_report(self):
        self.csv_path.write_text("old report", encoding="utf-8")

    # types the answers into the menu and gives back what it returned and printed
    def run_menu(self, *answers, file_path="use temp file"):
        if file_path == "use temp file":
            file_path = self.path
        output = io.StringIO()
        with patch("builtins.input", side_effect=list(answers)), redirect_stdout(output):
            result = export_assets_menu(file_path)
        return result, output.getvalue()

    # checks the messages and every row in report.csv
    def check_export(self, rows, *answers):
        result, output = self.run_menu(*answers)
        self.assertIs(result, True)
        self.assertIn(f"Assets exported: {len(rows) - 1}\nSaved to: {self.csv_path}\n", output)
        with self.csv_path.open(newline="", encoding="utf-8-sig") as file:
            self.assertEqual(list(csv.reader(file)), rows)

    # checks a message is shown and nothing is exported
    def check_message(self, message, *answers):
        result, output = self.run_menu(*answers)
        self.assertIs(result, True)
        self.assertIn(message, output)
        self.assertNotIn("Assets exported", output)

    # combined cases, the file name is valid and one export is done

    # TC1 - all the details, new file
    def test_tc1_all_details_new_file(self):
        self.check_export(ALL_ROWS, "report", "", "")

    # TC2 - all the details, replaces a file
    def test_tc2_all_details_replace(self):
        self.write_old_report()
        self.check_export(ALL_ROWS, "report", "", "y", "")

    # TC3 - several details, new file
    def test_tc3_several_details_new_file(self):
        self.check_export(NAME_AND_VALUE_ROWS, "report", "name, value", "")

    # TC4 - several details, replaces a file
    def test_tc4_several_details_replace(self):
        self.write_old_report()
        self.check_export(NAME_AND_VALUE_ROWS, "report", "name, value", "y", "")

    # single cases

    # TC5 - .csv and spaces in the file name
    def test_tc5_name_with_csv_and_spaces(self):
        self.check_export(ALL_ROWS, "  report.csv ", "", "")

    # TC6 - enter straight away to go back
    def test_tc6_enter_to_go_back(self):
        self.check_message(" Export Assets to CSV\n", "")

    # TC7 - one detail
    def test_tc7_one_detail(self):
        self.check_export([["location"], ["Office"], ["Warehouse"]], "report", "location", "")

    # TC8 - capitals and spaces in the details are ignored
    def test_tc8_details_capitals_and_spaces(self):
        self.check_export([["asset_id", "status"], ["3", "Available"], ["1", "In Use"]],
                          "report", "  Asset ID ,STATUS", "")

    # TC9 - yes also replaces the file
    def test_tc9_yes_in_full(self):
        self.write_old_report()
        self.check_export(ALL_ROWS, "report", "", " YES ", "")

    # TC10 - n keeps the old file
    def test_tc10_not_replaced(self):
        self.write_old_report()
        self.check_message("Export cancelled\n", "report", "", "n", "")
        self.assertEqual(self.csv_path.read_text(encoding="utf-8"), "old report")

    # TC11 - pressing enter also keeps the old file
    def test_tc11_replace_answer_blank(self):
        self.write_old_report()
        self.check_message("Export cancelled\n", "report", "", "", "")
        self.assertEqual(self.csv_path.read_text(encoding="utf-8"), "old report")

    # TC12 - no assets so no csv is made
    def test_tc12_no_assets(self):
        self.write_json({"assets": []})
        self.check_message("No assets to export\n", "report", "", "")
        self.assertFalse(self.csv_path.exists())

    # TC13 - two exports one after the other
    def test_tc13_more_than_one_export(self):
        result, output = self.run_menu("first", "", "second", "name", "")
        self.assertIs(result, True)
        self.assertEqual(output.count("Assets exported: 2\n"), 2)
        self.assertTrue((self.folder / "first.csv").exists())
        self.assertTrue((self.folder / "second.csv").exists())

    # TC14 - no file path given so it uses the default file
    def test_tc14_default_path(self):
        data = self.folder / "data"
        data.mkdir()
        (data / "assets.json").write_text(json.dumps({"assets": [CHAIR]}), encoding="utf-8")
        with patch("src.export_assets.PROJECT_ROOT", self.folder):
            result, output = self.run_menu("report", "", "", file_path=None)
        self.assertIs(result, True)
        self.assertIn(f"Assets exported: 1\nSaved to: {data / 'report.csv'}\n", output)
        self.assertTrue((data / "report.csv").exists())

    # error cases

    # TC15 - file name is only .csv
    def test_tc15_name_only_csv(self):
        self.check_message(BAD_NAME, ".CSV", "")

    # TC16 - file name has a character that isnt allowed
    def test_tc16_name_character_not_allowed(self):
        self.check_message(BAD_NAME, "reports/june", "")

    # TC17 - one of the details isnt in the list
    def test_tc17_detail_not_in_list(self):
        self.check_message(BAD_DETAILS, "report", "name, price", "")

    # TC18 - same detail twice
    def test_tc18_detail_twice(self):
        self.check_message(BAD_DETAILS, "report", "name, value, Name", "")

    # TC19 - nothing after the comma
    def test_tc19_detail_blank_after_comma(self):
        self.check_message(BAD_DETAILS, "report", "name,", "")

    # TC20 - a folder is already called report.csv so the file cant be saved and the menu stops
    # the y is only used on computers that ask about replacing the folder first
    def test_tc20_folder_with_same_name(self):
        self.csv_path.mkdir()
        result, output = self.run_menu("report", "", "y")
        self.assertIs(result, False)
        self.assertIn("Unable to load assets or save the file\n", output)

    # TC21 - file is missing or broken so the menu stops
    def test_tc21_file_missing_or_broken(self):
        for broken in ("missing", "{not valid json"):
            if broken == "missing":
                self.path.unlink()
            else:
                self.path.write_text(broken, encoding="utf-8")
            result, output = self.run_menu("report", "")
            self.assertIs(result, False)
            self.assertIn("Unable to load assets or save the file\n", output)


if __name__ == "__main__":
    unittest.main()