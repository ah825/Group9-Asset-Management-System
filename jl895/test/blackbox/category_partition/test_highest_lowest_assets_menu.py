# black box testing - category partition
# test cases come from the spec in highest_lowest_assets_menu.txt
# input() is faked with patch so each test types a list of answers into the menu

import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from src.highest_lowest_assets import highest_lowest_assets_menu

LAPTOP = {"asset_id": 3, "name": "Dell Laptop", "category": "Electronics",
          "value": 1750.0, "status": "Available", "location": "Office"}
DESK = {"asset_id": 1, "name": "Standing Desk", "category": "Furniture",
        "value": 120.0, "status": "In Use", "location": "Office"}
MONITOR = {"asset_id": 2, "name": "Dell Monitor", "category": "Electronics",
           "value": 200.0, "status": "In Use", "location": "Warehouse"}
CHAIR = {"asset_id": 4, "name": "Office Chair", "category": "Furniture",
         "value": 60.0, "status": "Available", "location": "Warehouse"}

ASSETS = [LAPTOP, DESK, MONITOR, CHAIR]

# copies with the same value, used for the tied cases
LAPTOP_2 = dict(LAPTOP, asset_id=5)
DESK_2 = dict(DESK, asset_id=6)
MONITOR_2 = dict(MONITOR, asset_id=7)
CHAIR_2 = dict(CHAIR, asset_id=8)

# the rows the menu should print for each asset
LAPTOP_ROW = "3     Dell Laptop              Electronics         Available     Office              1,750.00"
LAPTOP_2_ROW = "5" + LAPTOP_ROW[1:]
DESK_ROW = "1     Standing Desk            Furniture           In Use        Office                120.00"
DESK_2_ROW = "6" + DESK_ROW[1:]
MONITOR_ROW = "2     Dell Monitor             Electronics         In Use        Warehouse             200.00"
MONITOR_2_ROW = "7" + MONITOR_ROW[1:]
CHAIR_ROW = "4     Office Chair             Furniture           Available     Warehouse              60.00"
CHAIR_2_ROW = "8" + CHAIR_ROW[1:]


class TestHighestLowestAssetsMenuCategoryPartition(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_json({"assets": ASSETS})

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
            result = highest_lowest_assets_menu(file_path)
        return result, output.getvalue()

    # checks the rows printed under each title, the first 2 lines are the header and the dashes
    def check_tables(self, output, highest, lowest):
        top, bottom = output.split("Highest value\n")[1].split("\nLowest value\n")
        self.assertEqual(top.splitlines()[2:], highest)
        self.assertEqual(bottom.split("\n\n")[0].splitlines()[2:], lowest)

    # combined cases, valid file with some assets and one check done

    # TC1 - all assets, one highest, one lowest
    def test_tc1_all_one_highest_one_lowest(self):
        result, output = self.run_menu("1", "")
        self.assertIs(result, True)
        self.check_tables(output, [LAPTOP_ROW], [CHAIR_ROW])

    # TC2 - all assets, one highest, tied lowest
    def test_tc2_all_one_highest_tied_lowest(self):
        self.write_json({"assets": ASSETS + [CHAIR_2]})
        result, output = self.run_menu("1", "")
        self.check_tables(output, [LAPTOP_ROW], [CHAIR_ROW, CHAIR_2_ROW])

    # TC3 - all assets, tied highest, one lowest
    def test_tc3_all_tied_highest_one_lowest(self):
        self.write_json({"assets": ASSETS + [LAPTOP_2]})
        result, output = self.run_menu("1", "")
        self.check_tables(output, [LAPTOP_ROW, LAPTOP_2_ROW], [CHAIR_ROW])

    # TC4 - all assets, tied highest, tied lowest
    def test_tc4_all_tied_highest_tied_lowest(self):
        self.write_json({"assets": ASSETS + [LAPTOP_2, CHAIR_2]})
        result, output = self.run_menu("1", "")
        self.check_tables(output, [LAPTOP_ROW, LAPTOP_2_ROW], [CHAIR_ROW, CHAIR_2_ROW])

    # TC5 - one category, one highest, one lowest
    def test_tc5_category_one_highest_one_lowest(self):
        result, output = self.run_menu("2", "Furniture", "")
        self.assertIs(result, True)
        self.check_tables(output, [DESK_ROW], [CHAIR_ROW])

    # TC6 - one category, one highest, tied lowest
    def test_tc6_category_one_highest_tied_lowest(self):
        self.write_json({"assets": ASSETS + [MONITOR_2]})
        result, output = self.run_menu("2", "Electronics", "")
        self.check_tables(output, [LAPTOP_ROW], [MONITOR_ROW, MONITOR_2_ROW])

    # TC7 - one category, tied highest, one lowest
    def test_tc7_category_tied_highest_one_lowest(self):
        self.write_json({"assets": ASSETS + [DESK_2]})
        result, output = self.run_menu("2", "Furniture", "")
        self.check_tables(output, [DESK_ROW, DESK_2_ROW], [CHAIR_ROW])

    # TC8 - one category, tied highest, tied lowest
    def test_tc8_category_tied_highest_tied_lowest(self):
        self.write_json({"assets": ASSETS + [LAPTOP_2, MONITOR_2]})
        result, output = self.run_menu("2", "Electronics", "")
        self.check_tables(output, [LAPTOP_ROW, LAPTOP_2_ROW], [MONITOR_ROW, MONITOR_2_ROW])

    # single cases

    # TC9 - enter straight away to go back
    def test_tc9_enter_to_go_back(self):
        result, output = self.run_menu("")
        self.assertIs(result, True)
        self.assertIn(" Highest and Lowest Value Assets", output)
        self.assertNotIn("Highest value", output)

    # TC10 - capitals and spaces in the category are ignored
    def test_tc10_different_capitals_and_spaces(self):
        result, output = self.run_menu("2", "  fURNI ture ", "")
        self.check_tables(output, [DESK_ROW], [CHAIR_ROW])

    # TC11 - no assets are in the category
    def test_tc11_no_assets_match(self):
        result, output = self.run_menu("2", "Vehicles", "")
        self.assertIs(result, True)
        self.assertIn("No assets with a valid value found in 'Vehicles'", output)
        self.assertNotIn("Highest value", output)

    # TC12 - two checks one after the other
    def test_tc12_more_than_one_check(self):
        result, output = self.run_menu("1", "2", "Furniture", "")
        self.assertIs(result, True)
        self.assertEqual(output.count("Highest value"), 2)
        self.assertLess(output.index(LAPTOP_ROW), output.index(DESK_ROW))

    # TC13 - no file path given so it uses the default file
    def test_tc13_default_path(self):
        root = Path(self.temp.name)
        (root / "data").mkdir()
        (root / "data" / "assets.json").write_text(json.dumps({"assets": [DESK, MONITOR]}), encoding="utf-8")
        with patch("src.highest_lowest_assets.PROJECT_ROOT", root):
            result, output = self.run_menu("1", "", file_path=None)
        self.check_tables(output, [MONITOR_ROW], [DESK_ROW])

    # TC14 - none of the assets have a valid value
    def test_tc14_no_valid_values(self):
        self.write_json({"assets": [dict(DESK, value="cheap"), dict(LAPTOP, value=None)]})
        result, output = self.run_menu("1", "")
        self.assertIs(result, True)
        self.assertIn("No assets with a valid value found\n", output)
        self.assertNotIn("Highest value", output)

    # TC15 - record with missing fields shows N/A for them
    def test_tc15_missing_fields(self):
        self.write_json({"assets": [{"value": 5}]})
        result, output = self.run_menu("1", "")
        row = [line for line in output.splitlines() if line.endswith(" 5.00")][0]
        self.assertEqual(row.split(), ["N/A", "N/A", "N/A", "N/A", "N/A", "5.00"])

    # error cases

    # TC16 - menu choice isnt 1 or 2
    def test_tc16_invalid_option(self):
        result, output = self.run_menu("3", "")
        self.assertIs(result, True)
        self.assertIn("Invalid option", output)

    # TC17 - category is left blank
    def test_tc17_blank_category(self):
        result, output = self.run_menu("2", "  ", "")
        self.assertIs(result, True)
        self.assertIn("Category cannot be blank", output)
        self.assertNotIn("Highest value", output)

    # TC18 - file is missing or broken so the menu stops
    def test_tc18_file_missing_or_broken(self):
        for broken in ("missing", "{not valid json"):
            if broken == "missing":
                self.path.unlink()
            else:
                self.path.write_text(broken, encoding="utf-8")
            result, output = self.run_menu("1")
            self.assertIs(result, False)
            self.assertIn("Unable to load assets", output)


if __name__ == "__main__":
    unittest.main()