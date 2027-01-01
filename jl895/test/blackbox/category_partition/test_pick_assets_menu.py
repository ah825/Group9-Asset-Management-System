# black box testing - category partition
# test cases come from the spec in pick_assets_menu.txt
# input() is faked with patch so each test types a list of answers into the menu

import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from src.pick_assets import pick_assets_menu

LAPTOP = {"asset_id": 3, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
CHAIR = {"asset_id": 1, "name": "Office Chair", "category": "Furniture",
         "value": 60.0, "status": "In Use", "location": "Office"}
VAN = {"asset_id": 4, "name": "Van", "category": "Vehicles",
       "value": 9000.0, "status": "In Use", "location": "Warehouse"}

# how the table should look when it is printed
HEADER = "ID    Name                     Category            Status        Location        "
LAPTOP_ROW = "3     Dell Laptop              Electronics         Available     Office          "
CHAIR_ROW = "1     Office Chair             Furniture           In Use        Office          "
VAN_ROW = "4     Van                      Vehicles            In Use        Warehouse       "
MISSING_ROW = "N/A   N/A                      N/A                 N/A           N/A             "

ALL_ROWS = [LAPTOP_ROW, CHAIR_ROW, VAN_ROW]
OFFICE_ROWS = [LAPTOP_ROW, CHAIR_ROW]

BAD_NUMBER = "Enter a whole number of at least 1\n"


class TestPickAssetsMenuCategoryPartition(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_json({"assets": [LAPTOP, CHAIR, VAN]})

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # types the answers into the menu and gives back what it returned and printed
    def run_menu(self, *answers, file_path="use temp file"):
        if file_path == "use temp file":
            file_path = self.path
        output = io.StringIO()
        with patch("builtins.input", side_effect=list(answers)), redirect_stdout(output):
            result = pick_assets_menu(file_path)
        return result, output.getvalue()

    # the assets are random so this checks how many rows are in the table,
    # that they were all allowed to be picked and that none are repeated
    def check_table(self, output, expected, allowed):
        self.assertIn(f"\nAssets to check: {expected}\n{HEADER}\n{'-' * len(HEADER)}\n", output)
        rows = output.split("-" * len(HEADER) + "\n")[1].splitlines()
        self.assertEqual(len(rows), expected)
        self.assertEqual(len(set(rows)), expected)
        for row in rows:
            self.assertIn(row, allowed)

    # checks the table when there are enough assets
    def check_picked(self, expected, allowed, *answers):
        result, output = self.run_menu(*answers)
        self.assertIs(result, True)
        self.check_table(output, expected, allowed)
        self.assertNotIn("You asked for", output)

    # checks the table and the message when there are fewer assets than asked for
    def check_fewer(self, asked, expected, allowed, *answers):
        result, output = self.run_menu(*answers)
        self.assertIs(result, True)
        self.check_table(output, expected, allowed)
        self.assertIn(f"You asked for {asked} but only {expected} could be picked\n", output)

    # checks a message is shown and nothing is picked
    def check_message(self, message, *answers):
        result, output = self.run_menu(*answers)
        self.assertIs(result, True)
        self.assertIn(message, output)
        self.assertNotIn("Assets to check", output)

    # combined cases, there are assets to pick from and one pick is done

    # TC1 - fewer than there are, all locations
    def test_tc1_fewer_all_locations(self):
        self.check_picked(2, ALL_ROWS, "2", "", "")

    # TC2 - fewer than there are, one location
    def test_tc2_fewer_one_location(self):
        self.check_picked(1, OFFICE_ROWS, "1", "Office", "")

    # TC3 - more than there are, all locations
    def test_tc3_more_all_locations(self):
        self.check_fewer(10, 3, ALL_ROWS, "10", "", "")

    # TC4 - more than there are, one location
    def test_tc4_more_one_location(self):
        self.check_fewer(3, 2, OFFICE_ROWS, "3", "Office", "")

    # single cases

    # TC5 - same as there are so there is no message about fewer assets
    def test_tc5_same_as_available(self):
        self.check_picked(3, ALL_ROWS, "3", "", "")

    # TC6 - spaces around the number are ignored
    def test_tc6_number_with_spaces(self):
        self.check_picked(2, ALL_ROWS, "  2 ", "", "")

    # TC7 - enter straight away to go back
    def test_tc7_enter_to_go_back(self):
        self.check_message(" Pick Assets for Audit\n", "")

    # TC8 - location has different capitals and spaces
    def test_tc8_location_capitals_and_spaces(self):
        self.check_picked(2, OFFICE_ROWS, "2", "  OFF ice ", "")

    # TC9 - no assets in the file
    def test_tc9_no_assets_in_file(self):
        self.write_json({"assets": []})
        self.check_message("No assets to pick from\n", "2", "", "")

    # TC10 - no assets in the location that was typed
    def test_tc10_no_assets_in_location(self):
        self.check_message("No assets to pick from in 'Garage'\n", "2", "Garage", "")

    # TC11 - retired assets arent picked
    def test_tc11_some_retired(self):
        self.write_json({"assets": [dict(LAPTOP, status="Retired"), CHAIR, VAN]})
        self.check_fewer(3, 2, [CHAIR_ROW, VAN_ROW], "3", "", "")

    # TC12 - details that are missing are shown as N/A
    def test_tc12_details_missing(self):
        self.write_json({"assets": [{"value": 5}]})
        self.check_picked(1, [MISSING_ROW], "1", "", "")

    # TC13 - two picks one after the other
    def test_tc13_more_than_one_pick(self):
        result, output = self.run_menu("1", "Warehouse", "2", "Office", "")
        self.assertIs(result, True)
        first, second = output.split("\nAssets to check: ")[1:]
        self.assertEqual(first.splitlines()[3:], [VAN_ROW])
        self.assertCountEqual(second.splitlines()[3:], OFFICE_ROWS)

    # TC14 - no file path given so it uses the default file
    def test_tc14_default_path(self):
        data = Path(self.temp.name) / "data"
        data.mkdir()
        (data / "assets.json").write_text(json.dumps({"assets": [VAN]}), encoding="utf-8")
        with patch("src.pick_assets.PROJECT_ROOT", Path(self.temp.name)):
            result, output = self.run_menu("1", "", "", file_path=None)
        self.assertIs(result, True)
        self.check_table(output, 1, [VAN_ROW])

    # error cases

    # TC15 - zero
    def test_tc15_number_zero(self):
        self.check_message(BAD_NUMBER, "0", "")

    # TC16 - negative number
    def test_tc16_number_negative(self):
        self.check_message(BAD_NUMBER, "-2", "")

    # TC17 - decimal number
    def test_tc17_number_decimal(self):
        self.check_message(BAD_NUMBER, "2.5", "")

    # TC18 - not a number
    def test_tc18_not_a_number(self):
        self.check_message(BAD_NUMBER, "two", "")

    # TC19 - file is missing or broken so the menu stops
    def test_tc19_file_missing_or_broken(self):
        for broken in ("missing", "{not valid json"):
            if broken == "missing":
                self.path.unlink()
            else:
                self.path.write_text(broken, encoding="utf-8")
            result, output = self.run_menu("2", "")
            self.assertIs(result, False)
            self.assertIn("Unable to load assets\n", output)


if __name__ == "__main__":
    unittest.main()