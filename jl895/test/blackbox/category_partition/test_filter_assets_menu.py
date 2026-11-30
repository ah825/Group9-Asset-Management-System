# black box testing - category partition
# test cases come from the spec in filter_assets_menu.txt
# input() is faked with patch so each test types a list of answers into the menu

import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from src.filter_assets import filter_assets_menu

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture",
        "value": 120.0, "status": "In Use", "location": "Office"}
MONITOR = {"asset_id": 3, "name": "Monitor", "category": "Electronics",
           "value": 200.0, "status": "In Use", "location": "Warehouse"}
CHAIR = {"asset_id": 4, "name": "Chair", "category": "Furniture",
         "value": 60.0, "status": "Available", "location": "Warehouse"}

ASSETS = [LAPTOP, DESK, MONITOR, CHAIR]


class TestFilterAssetsMenuCategoryPartition(unittest.TestCase):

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
            result = filter_assets_menu(file_path)
        return result, output.getvalue()

    # combined cases, valid file and one filter used

    # TC1, enter straight away to go back
    def test_tc1_enter_to_go_back(self):
        result, output = self.run_menu("")
        self.assertIs(result, True)
        self.assertIn("Current filters: none", output)

    # TC2, filter by category, pick a valid number, some matches
    def test_tc2_category_valid_pick(self):
        result, output = self.run_menu("1", "1", "")
        self.assertIs(result, True)
        self.assertIn("1. Electronics\n2. Furniture\n", output)
        self.assertIn("Dell Laptop", output)
        self.assertIn("Monitor", output)
        self.assertNotIn("Desk", output)
        self.assertIn("Matching assets: 2", output)
        self.assertIn("Current filters: category = Electronics", output)

    # TC3, filter by value range with both min and max, some matches
    def test_tc3_value_range_both_given(self):
        result, output = self.run_menu("4", "100", "500", "")
        self.assertIs(result, True)
        self.assertIn("Desk", output)
        self.assertIn("Monitor", output)
        self.assertNotIn("Dell Laptop", output)
        self.assertIn("Matching assets: 2", output)
        self.assertIn("Current filters: min value = 100.0, max value = 500.0", output)

    # single cases

    # TC4, filter by status
    def test_tc4_status(self):
        result, output = self.run_menu("2", "1", "")
        self.assertIn("1. Available\n2. In Use\n", output)
        self.assertIn("Dell Laptop", output)
        self.assertIn("Chair", output)
        self.assertIn("Matching assets: 2", output)

    # TC5, filter by location
    def test_tc5_location(self):
        result, output = self.run_menu("3", "2", "")
        self.assertIn("1. Office\n2. Warehouse\n", output)
        self.assertIn("Monitor", output)
        self.assertIn("Chair", output)
        self.assertIn("Matching assets: 2", output)

    # TC6, clear filters
    def test_tc6_clear_filters(self):
        result, output = self.run_menu("1", "1", "5", "")
        self.assertIn("Filters cleared", output)
        self.assertTrue(output.rstrip().endswith("Current filters: none\n1. Filter by category\n"
                                                 "2. Filter by status\n3. Filter by location\n"
                                                 "4. Filter by value range\n5. Clear filters"))

    # TC7, no values to pick from
    def test_tc7_no_values(self):
        self.write_json({"assets": [{"asset_id": 1, "name": "Box", "category": "Storage", "value": 5.0}]})
        result, output = self.run_menu("3", "")
        self.assertIn("There are no location values to filter by", output)

    # TC8, same value with different capitals only shows once
    def test_tc8_same_value_different_capitals(self):
        lower = dict(MONITOR, category=" electronics ")
        self.write_json({"assets": [LAPTOP, DESK, lower]})
        result, output = self.run_menu("1", "1", "")
        self.assertIn("1. Electronics\n2. Furniture\n", output)
        self.assertNotIn("3.", output.split("Existing category options:")[1].split("ID")[0])
        self.assertIn("Matching assets: 2", output)

    # TC9, blank pick removes the filter
    def test_tc9_blank_pick_removes_filter(self):
        result, output = self.run_menu("1", "1", "1", "", "")
        self.assertIn("Matching assets: 4", output)
        self.assertTrue(output.split("Current filters:")[-1].startswith(" none"))

    # TC10, minimum blank
    def test_tc10_minimum_blank(self):
        result, output = self.run_menu("4", "", "150", "")
        self.assertIn("Matching assets: 2", output)
        self.assertIn("Current filters: max value = 150.0", output)

    # TC11, maximum blank
    def test_tc11_maximum_blank(self):
        result, output = self.run_menu("4", "150", "", "")
        self.assertIn("Matching assets: 2", output)
        self.assertIn("Current filters: min value = 150.0", output)

    # TC12, both blank so there is no value limit
    def test_tc12_both_blank(self):
        result, output = self.run_menu("4", "", "", "")
        self.assertIn("Matching assets: 4", output)

    # TC13, more than one filter used together
    def test_tc13_more_than_one_filter(self):
        result, output = self.run_menu("1", "1", "4", "100", "500", "")
        self.assertIn("Monitor", output.split("Current filters:")[-2])
        self.assertIn("Matching assets: 1", output)
        self.assertIn("Current filters: category = Electronics, min value = 100.0, max value = 500.0", output)

    # TC14, no file path given so it uses the default file
    def test_tc14_default_path(self):
        root = Path(self.temp.name)
        (root / "data").mkdir()
        (root / "data" / "assets.json").write_text(json.dumps({"assets": [DESK]}), encoding="utf-8")
        with patch("src.filter_assets.PROJECT_ROOT", root):
            result, output = self.run_menu("1", "1", "", file_path=None)
        self.assertIn("1. Furniture", output)
        self.assertIn("Matching assets: 1", output)

    # TC15, no assets match
    def test_tc15_no_matches(self):
        result, output = self.run_menu("4", "1000", "2000", "")
        self.assertIn("No assets match the current filters.\nMatching assets: 0", output)

    # TC16, value is not a number so it is shown as it is
    def test_tc16_value_not_number(self):
        self.write_json({"assets": [dict(LAPTOP, value="unknown"), dict(DESK, value=None)]})
        result, output = self.run_menu("3", "1", "")
        self.assertIn("unknown", output)
        self.assertIn("N/A", output)
        self.assertIn("Matching assets: 2", output)

    # TC17, asset is missing fields so N/A is shown
    def test_tc17_missing_fields(self):
        self.write_json({"assets": [{"category": "Electronics"}]})
        result, output = self.run_menu("1", "1", "")
        self.assertEqual(output.count("N/A"), 5)
        self.assertIn("Matching assets: 1", output)

    # error cases, the menu shows a message and keeps going

    # TC18, invalid menu option
    def test_tc18_invalid_option(self):
        result, output = self.run_menu("9", "")
        self.assertIs(result, True)
        self.assertIn("Invalid option", output)

    # TC19, picked number is out of range
    def test_tc19_pick_out_of_range(self):
        result, output = self.run_menu("1", "5", "")
        self.assertIn("Invalid option", output)
        self.assertNotIn("Matching assets", output)

    # TC20, pick isnt a number
    def test_tc20_pick_not_number(self):
        result, output = self.run_menu("1", "abc", "")
        self.assertIn("Invalid option", output)
        self.assertNotIn("Matching assets", output)

    # TC21, min or max isnt a number
    def test_tc21_value_not_number(self):
        result, output = self.run_menu("4", "abc", "", "")
        self.assertIn("Values must be non-negative numbers", output)
        self.assertNotIn("Matching assets", output)

    # TC22, negative number
    def test_tc22_negative_number(self):
        result, output = self.run_menu("4", "-5", "", "")
        self.assertIn("Values must be non-negative numbers", output)
        self.assertNotIn("Matching assets", output)

    # TC23, infinity or nan
    def test_tc23_infinity_or_nan(self):
        result, output = self.run_menu("4", "inf", "", "4", "", "nan", "")
        self.assertEqual(output.count("Values must be non-negative numbers"), 2)
        self.assertNotIn("Matching assets", output)

    # TC24, minimum more than maximum
    def test_tc24_minimum_more_than_maximum(self):
        result, output = self.run_menu("4", "500", "100", "")
        self.assertIn("Minimum value cannot be more than maximum value", output)
        self.assertNotIn("Matching assets", output)

    # TC25, file is missing when picking a value
    def test_tc25_missing_file_when_picking(self):
        missing = Path(self.temp.name) / "missing.json"
        result, output = self.run_menu("1", "", file_path=missing)
        self.assertIs(result, True)
        self.assertIn("Unable to load assets", output)

    # TC26, file is broken when filtering by value
    def test_tc26_broken_file_when_filtering(self):
        self.path.write_text("{not valid json", encoding="utf-8")
        result, output = self.run_menu("4", "100", "500", "")
        self.assertIs(result, True)
        self.assertIn("Unable to filter assets", output)


if __name__ == "__main__":
    unittest.main()