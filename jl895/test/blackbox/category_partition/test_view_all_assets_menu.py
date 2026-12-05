# black box testing - category partition
# test cases come from the spec in view_all_assets_menu.txt
# input() is faked with patch so each test types a list of answers into the menu

import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from src.view_all_assets import view_all_assets_menu

LAPTOP = {"asset_id": 3, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
DESK = {"asset_id": 1, "name": "Standing Desk", "category": "Furniture",
        "value": 120.0, "status": "In Use", "location": "Office"}
MONITOR = {"asset_id": 2, "name": "Monitor", "category": "Electronics",
           "value": 200.0, "status": "In Use", "location": "Warehouse"}
CHAIR = {"asset_id": 4, "name": "Chair", "category": "Furniture",
         "value": 60.0, "status": "Available", "location": "Warehouse"}

ASSETS = [LAPTOP, DESK, MONITOR, CHAIR]
NAMES = [asset["name"] for asset in ASSETS]


class TestViewAllAssetsMenuCategoryPartition(unittest.TestCase):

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
            result = view_all_assets_menu(file_path)
        return result, output.getvalue()

    # the asset names in the last table, in the order they were shown
    def last_table(self, output):
        table = output.split("Sorted by:")[-1]
        found = [name for name in NAMES if name in table]
        return sorted(found, key=table.index)

    # combined cases, valid file with some assets and one option used

    # TC1 - enter straight away to go back
    def test_tc1_enter_to_go_back(self):
        result, output = self.run_menu("")
        self.assertIs(result, True)
        self.assertIn("Category: all\nSorted by: asset id (ascending)", output)
        self.assertEqual(self.last_table(output), ["Standing Desk", "Monitor", "Dell Laptop", "Chair"])
        self.assertIn("Total assets: 4\nTotal value: 1,130.00", output)

    # TC2 - sort by name, a to z
    def test_tc2_sort_ascending(self):
        result, output = self.run_menu("1", "2", "1", "")
        self.assertIs(result, True)
        self.assertIn("Sorted by: name (ascending)", output)
        self.assertEqual(self.last_table(output), ["Chair", "Dell Laptop", "Monitor", "Standing Desk"])

    # TC3 - sort by value, highest first
    def test_tc3_sort_descending(self):
        result, output = self.run_menu("1", "4", "2", "")
        self.assertIs(result, True)
        self.assertIn("Sorted by: value (descending)", output)
        self.assertEqual(self.last_table(output), ["Dell Laptop", "Monitor", "Standing Desk", "Chair"])

    # TC4 - view one category
    def test_tc4_category_valid_number(self):
        result, output = self.run_menu("2", "1", "")
        self.assertIs(result, True)
        self.assertIn("1. Electronics\n2. Furniture\n", output)
        self.assertIn("Category: Electronics", output)
        self.assertEqual(self.last_table(output), ["Monitor", "Dell Laptop"])
        self.assertIn("Total assets: 2\nTotal value: 950.00", output)

    # TC5 - blank category goes back to all of them
    def test_tc5_category_blank(self):
        result, output = self.run_menu("2", "1", "2", "", "")
        self.assertIs(result, True)
        self.assertEqual(len(self.last_table(output)), 4)
        self.assertTrue(output.split("Category:")[-1].startswith(" all"))

    # single cases

    # TC6 - filter assets opens the filter menu then comes back
    def test_tc6_filter_assets(self):
        result, output = self.run_menu("3", "4", "500", "", "", "")
        self.assertIs(result, True)
        self.assertIn("Filter Assets", output)
        self.assertIn("Matching assets: 1", output)
        self.assertEqual(output.count("Total assets: 4"), 2)

    # TC7 - no categories to pick from
    def test_tc7_no_categories(self):
        self.write_json({"assets": [{"asset_id": 1, "name": "Box", "value": 5.0}]})
        result, output = self.run_menu("2", "")
        self.assertIn("There are no categories to view", output)

    # TC8 - same category with different capitals and spaces only shows once
    def test_tc8_same_category_different_capitals_and_spaces(self):
        self.write_json({"assets": [dict(DESK, category="Office Furniture"),
                                    dict(CHAIR, category="officefurniture"), LAPTOP]})
        result, output = self.run_menu("2", "2", "")
        self.assertIn("1. Electronics\n2. Office Furniture\n", output)
        self.assertNotIn("3. ", output.split("1. Electronics")[1].split("Category:")[0])
        self.assertEqual(self.last_table(output), ["Standing Desk", "Chair"])

    # TC9 - sort and category used together
    def test_tc9_sort_and_category(self):
        result, output = self.run_menu("1", "4", "2", "2", "2", "")
        self.assertIn("Category: Furniture\nSorted by: value (descending)", output)
        self.assertEqual(self.last_table(output), ["Standing Desk", "Chair"])

    # TC10 - no file path given so it uses the default file
    def test_tc10_default_path(self):
        root = Path(self.temp.name)
        (root / "data").mkdir()
        (root / "data" / "assets.json").write_text(json.dumps({"assets": [DESK]}), encoding="utf-8")
        with patch("src.view_all_assets.PROJECT_ROOT", root):
            result, output = self.run_menu("", file_path=None)
        self.assertEqual(self.last_table(output), ["Standing Desk"])
        self.assertIn("Total assets: 1", output)

    # TC11 - no assets
    def test_tc11_no_assets(self):
        self.write_json({"assets": []})
        result, output = self.run_menu("")
        self.assertIs(result, True)
        self.assertIn("There are no assets to view\nTotal assets: 0\nTotal value: 0.00", output)

    # TC12 - value is not a number so it is shown but not added to the total
    def test_tc12_value_not_number(self):
        self.write_json({"assets": [dict(LAPTOP, value="unknown"), dict(CHAIR, value=None), DESK]})
        result, output = self.run_menu("")
        self.assertIn("unknown", output)
        self.assertIn("N/A", output)
        self.assertIn("Total assets: 3\nTotal value: 120.00", output)

    # TC13 - asset is missing fields so N/A is shown
    def test_tc13_missing_fields(self):
        self.write_json({"assets": [{"category": "Electronics"}]})
        result, output = self.run_menu("")
        self.assertEqual(output.count("N/A"), 5)
        self.assertIn("Total assets: 1", output)

    # error cases, the menu shows a message

    # TC14 - invalid menu option
    def test_tc14_invalid_option(self):
        result, output = self.run_menu("9", "")
        self.assertIs(result, True)
        self.assertIn("Invalid option", output)

    # TC15 - sort field number is out of range
    def test_tc15_sort_field_out_of_range(self):
        result, output = self.run_menu("1", "7", "")
        self.assertIn("Invalid option", output)
        self.assertEqual(output.count("Sorted by: asset id (ascending)"), 2)

    # TC16 - sort field isnt a number
    def test_tc16_sort_field_not_number(self):
        result, output = self.run_menu("1", "name", "")
        self.assertIn("Invalid option", output)
        self.assertEqual(output.count("Sorted by: asset id (ascending)"), 2)

    # TC17 - sort direction is invalid
    def test_tc17_invalid_direction(self):
        result, output = self.run_menu("1", "2", "3", "")
        self.assertIn("Invalid option", output)
        self.assertEqual(output.count("Sorted by: asset id (ascending)"), 2)

    # TC18 - category number is out of range
    def test_tc18_category_out_of_range(self):
        result, output = self.run_menu("2", "3", "")
        self.assertIn("Invalid option", output)
        self.assertEqual(output.count("Category: all"), 2)

    # TC19 - category isnt a number
    def test_tc19_category_not_number(self):
        result, output = self.run_menu("2", "abc", "")
        self.assertIn("Invalid option", output)
        self.assertEqual(output.count("Category: all"), 2)

    # TC20 - file is missing or broken so the menu ends
    def test_tc20_missing_or_broken_file(self):
        missing = Path(self.temp.name) / "missing.json"
        result, output = self.run_menu(file_path=missing)
        self.assertIs(result, False)
        self.assertIn("Unable to load assets", output)
        self.path.write_text("{not valid json", encoding="utf-8")
        result, output = self.run_menu()
        self.assertIs(result, False)
        self.assertIn("Unable to load assets", output)

    # TC21 - the category cant be loaded so the menu ends
    def test_tc21_category_cannot_be_loaded(self):
        with patch("src.view_all_assets.organise_categories", return_value=False):
            result, output = self.run_menu("2", "1")
        self.assertIs(result, False)
        self.assertIn("Unable to load category", output)


if __name__ == "__main__":
    unittest.main()