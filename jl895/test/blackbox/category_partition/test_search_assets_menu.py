# black box testing - category partition
# test cases come from the spec in search_assets_menu.txt
# input() is faked with patch so each test types a list of answers into the menu

import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from src.search_assets import search_assets_menu

LAPTOP = {"asset_id": 3, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
DESK = {"asset_id": 1, "name": "Standing Desk", "category": "Furniture",
        "value": 120.0, "status": "In Use", "location": "Office"}
MONITOR = {"asset_id": 2, "name": "Dell Monitor", "category": "Electronics",
           "value": 200.0, "status": "In Use", "location": "Warehouse"}
CHAIR = {"asset_id": 4, "name": "Office Chair", "category": "Furniture",
         "value": 60.0, "status": "Available", "location": "Warehouse"}

ASSETS = [LAPTOP, DESK, MONITOR, CHAIR]

CHAIR_ROW = "4     Office Chair             Furniture           Available     Warehouse              60.00"
MONITOR_ROW = "2     Dell Monitor             Electronics         In Use        Warehouse             200.00"


class TestSearchAssetsMenuCategoryPartition(unittest.TestCase):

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
            result = search_assets_menu(file_path)
        return result, output.getvalue()

    # combined cases, valid file with some assets and one search done

    # TC1 - search by name, part of a name, one match
    def test_tc1_name_one_match(self):
        result, output = self.run_menu("1", "chair", "")
        self.assertIs(result, True)
        self.assertIn(CHAIR_ROW, output.splitlines())
        self.assertIn("Assets found: 1", output)

    # TC2 - search by name, part of a name, more than one match
    def test_tc2_name_more_than_one(self):
        result, output = self.run_menu("1", "dell", "")
        self.assertIs(result, True)
        self.assertLess(output.index("Dell Laptop"), output.index("Dell Monitor"))
        self.assertIn("Assets found: 2", output)

    # TC3 - search by name, part of a name, no match
    def test_tc3_name_no_match(self):
        result, output = self.run_menu("1", "sofa", "")
        self.assertIs(result, True)
        self.assertIn("No assets found for name 'sofa'", output)
        self.assertNotIn("Assets found", output)

    # TC4 - search by asset id, positive whole number, one match
    def test_tc4_id_one_match(self):
        result, output = self.run_menu("2", "2", "")
        self.assertIs(result, True)
        self.assertIn(MONITOR_ROW, output.splitlines())
        self.assertIn("Assets found: 1", output)

    # TC5 - search by asset id, positive whole number, no match
    def test_tc5_id_no_match(self):
        result, output = self.run_menu("2", "9", "")
        self.assertIs(result, True)
        self.assertIn("No assets found for asset id '9'", output)

    # single cases

    # TC6 - enter straight away to go back
    def test_tc6_enter_to_go_back(self):
        result, output = self.run_menu("")
        self.assertIs(result, True)
        self.assertIn(" Search Assets", output)
        self.assertNotIn("Assets found", output)

    # TC7 - capitals and extra spaces in the search are ignored
    def test_tc7_different_capitals_and_spaces(self):
        result, output = self.run_menu("1", "  dELL   laP ", "")
        self.assertIn("Dell Laptop", output)
        self.assertNotIn("Dell Monitor", output)
        self.assertIn("Assets found: 1", output)

    # TC8 - two searches one after the other
    def test_tc8_more_than_one_search(self):
        result, output = self.run_menu("1", "desk", "2", "4", "")
        self.assertIs(result, True)
        self.assertLess(output.index("Standing Desk"), output.index("Office Chair"))
        self.assertEqual(output.count("Assets found: 1"), 2)

    # TC9 - no file path given so it uses the default file
    def test_tc9_default_path(self):
        root = Path(self.temp.name)
        (root / "data").mkdir()
        (root / "data" / "assets.json").write_text(json.dumps({"assets": [DESK]}), encoding="utf-8")
        with patch("src.search_assets.PROJECT_ROOT", root):
            result, output = self.run_menu("1", "desk", "", file_path=None)
        self.assertIn("Standing Desk", output)
        self.assertIn("Assets found: 1", output)

    # TC10 - value isnt a number so it is shown as it is, or N/A if missing
    def test_tc10_value_not_number(self):
        self.write_json({"assets": [dict(DESK, value="cheap"), dict(LAPTOP, value=None)]})
        result, output = self.run_menu("1", "desk", "1", "dell", "")
        laptop_row = [line for line in output.splitlines() if "Dell Laptop" in line][0]
        self.assertIn("cheap", output)
        self.assertTrue(laptop_row.endswith("N/A"))

    # TC11 - record with missing fields shows N/A for them
    def test_tc11_missing_fields(self):
        self.write_json({"assets": [{"asset_id": 5, "name": "Box"}]})
        result, output = self.run_menu("1", "box", "")
        self.assertIn("5     Box" + " " * 22 + "N/A", output)
        self.assertIn("Assets found: 1", output)

    # error cases

    # TC12 - menu choice isnt 1 or 2
    def test_tc12_invalid_option(self):
        result, output = self.run_menu("3", "")
        self.assertIs(result, True)
        self.assertIn("Invalid option", output)

    # TC13 - search is left blank
    def test_tc13_blank_search(self):
        result, output = self.run_menu("1", "", "")
        self.assertIs(result, True)
        self.assertIn("Search cannot be blank", output)

    # TC14 - asset id is zero or negative
    def test_tc14_id_zero_or_negative(self):
        result, output = self.run_menu("2", "0", "2", "-1", "")
        self.assertEqual(output.count("Asset id must be a positive whole number"), 2)

    # TC15 - asset id isnt a whole number
    def test_tc15_id_not_whole_number(self):
        result, output = self.run_menu("2", "2.5", "2", "two", "")
        self.assertEqual(output.count("Asset id must be a positive whole number"), 2)

    # TC16 - file is missing or broken so the menu stops
    def test_tc16_file_missing_or_broken(self):
        for broken in ("missing", "{not valid json"):
            if broken == "missing":
                self.path.unlink()
            else:
                self.path.write_text(broken, encoding="utf-8")
            result, output = self.run_menu("1", "dell")
            self.assertIs(result, False)
            self.assertIn("Unable to load assets", output)


if __name__ == "__main__":
    unittest.main()