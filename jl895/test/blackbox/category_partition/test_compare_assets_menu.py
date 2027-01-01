# black box testing - category partition
# test cases come from the spec in compare_assets_menu.txt
# input() is faked with patch so each test types a list of answers into the menu

import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from src.compare_assets import compare_assets_menu

LAPTOP = {"asset_id": 3, "name": "Dell Laptop", "category": "Electronics",
          "value": 1750.0, "status": "Available", "location": "Office"}
CHAIR = {"asset_id": 1, "name": "Office Chair", "category": "Furniture",
         "value": 60.0, "status": "In Use", "location": "Warehouse"}

# same details as the laptop but a different id
LAPTOP_2 = dict(LAPTOP, asset_id=5)

# the rows the menu should print when the text details are the same or different
SAME_ROWS = [
    "Name        Dell Laptop              Dell Laptop              Same",
    "Category    Electronics              Electronics              Same",
    "Status      Available                Available                Same",
    "Location    Office                   Office                   Same",
]
DIFFERENT_ROWS = [
    "Name        Dell Laptop              Office Chair             Different",
    "Category    Electronics              Furniture                Different",
    "Status      Available                In Use                   Different",
    "Location    Office                   Warehouse                Different",
]


class TestCompareAssetsMenuCategoryPartition(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_json({"assets": [LAPTOP, CHAIR, LAPTOP_2]})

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
            result = compare_assets_menu(file_path)
        return result, output.getvalue()

    # checks the lines printed under the header and the dashes
    def check_table(self, output, lines):
        self.assertEqual(output.split("-\n")[1].splitlines(), lines)

    # checks a message is shown and no table is printed
    def check_message(self, message, *answers):
        result, output = self.run_menu(*answers)
        self.assertIs(result, True)
        self.assertIn(message, output)
        self.assertNotIn("Difference in value", output)

    # combined cases, both assets exist and one comparison is done

    # TC1 - text all the same, same value
    def test_tc1_text_same_value_same(self):
        result, output = self.run_menu("3", "5", "")
        self.assertIs(result, True)
        self.check_table(output, SAME_ROWS + [
            "Value       1750.0                   1750.0                   Same",
            "Difference in value: 0.00"])

    # TC2 - text all the same, different values
    def test_tc2_text_same_value_different(self):
        self.write_json({"assets": [LAPTOP, dict(LAPTOP_2, value=500.0)]})
        result, output = self.run_menu("3", "5", "")
        self.assertIs(result, True)
        self.check_table(output, SAME_ROWS + [
            "Value       1750.0                   500.0                    Different",
            "Difference in value: 1,250.00"])

    # TC3 - text all different, same value
    def test_tc3_text_different_value_same(self):
        self.write_json({"assets": [LAPTOP, dict(CHAIR, value=1750.0)]})
        result, output = self.run_menu("3", "1", "")
        self.assertIs(result, True)
        self.check_table(output, DIFFERENT_ROWS + [
            "Value       1750.0                   1750.0                   Same",
            "Difference in value: 0.00"])

    # TC4 - text all different, different values
    def test_tc4_text_different_value_different(self):
        result, output = self.run_menu("3", "1", "")
        self.assertIs(result, True)
        self.check_table(output, DIFFERENT_ROWS + [
            "Value       1750.0                   60.0                     Different",
            "Difference in value: 1,690.00"])

    # single cases

    # TC5 - extra spaces and zeros in the first id are ignored
    def test_tc5_extra_spaces_and_zeros(self):
        result, output = self.run_menu("  003 ", "1", "")
        self.assertIs(result, True)
        self.assertIn("Detail      Asset 3                  Asset 1                  Result", output)

    # TC6 - enter straight away to go back
    def test_tc6_enter_to_go_back(self):
        result, output = self.run_menu("")
        self.assertIs(result, True)
        self.assertIn(" Compare Two Assets", output)
        self.assertNotIn("Difference in value", output)

    # TC7 - only one of the assets exists
    def test_tc7_one_does_not_exist(self):
        self.check_message("No asset found with id 99\n", "3", "99", "")

    # TC8 - both assets dont exist
    def test_tc8_neither_exists(self):
        self.check_message("No asset found with id 98\nNo asset found with id 99\n", "98", "99", "")

    # TC9 - second asset has no location so it shows N/A
    def test_tc9_missing_from_one(self):
        second = dict(LAPTOP_2)
        del second["location"]
        self.write_json({"assets": [LAPTOP, second]})
        result, output = self.run_menu("3", "5", "")
        self.assertIs(result, True)
        self.assertIn("Location    Office                   N/A                      Different\n", output)

    # TC10 - value isnt a number so the difference shows N/A
    def test_tc10_value_not_valid(self):
        self.write_json({"assets": [LAPTOP, dict(LAPTOP_2, value="cheap")]})
        result, output = self.run_menu("3", "5", "")
        self.assertIs(result, True)
        self.assertIn("Value       1750.0                   cheap                    Different\n", output)
        self.assertIn("Difference in value: N/A\n", output)

    # TC11 - two comparisons one after the other
    def test_tc11_more_than_one_comparison(self):
        result, output = self.run_menu("3", "5", "3", "1", "")
        self.assertIs(result, True)
        self.assertEqual(output.count("Difference in value"), 2)
        self.assertLess(output.index(SAME_ROWS[0]), output.index(DIFFERENT_ROWS[0]))

    # TC12 - no file path given so it uses the default file
    def test_tc12_default_path(self):
        root = Path(self.temp.name)
        (root / "data").mkdir()
        (root / "data" / "assets.json").write_text(json.dumps({"assets": [LAPTOP, CHAIR]}), encoding="utf-8")
        with patch("src.compare_assets.PROJECT_ROOT", root):
            result, output = self.run_menu("3", "1", "", file_path=None)
        self.assertIs(result, True)
        self.assertIn(DIFFERENT_ROWS[0], output)

    # error cases

    # TC13 - first id is zero
    def test_tc13_first_zero(self):
        self.check_message("Asset ids must be positive whole numbers", "0", "1", "")

    # TC14 - first id is negative
    def test_tc14_first_negative(self):
        self.check_message("Asset ids must be positive whole numbers", "-3", "1", "")

    # TC15 - first id isnt a number
    def test_tc15_first_not_number(self):
        self.check_message("Asset ids must be positive whole numbers", "laptop", "1", "")

    # TC16 - second id is left blank
    def test_tc16_second_blank(self):
        self.check_message("Asset ids must be positive whole numbers", "3", "  ", "")

    # TC17 - second id is zero
    def test_tc17_second_zero(self):
        self.check_message("Asset ids must be positive whole numbers", "3", "0", "")

    # TC18 - second id isnt a number
    def test_tc18_second_not_number(self):
        self.check_message("Asset ids must be positive whole numbers", "3", "chair", "")

    # TC19 - second id is the same as the first
    def test_tc19_same_ids(self):
        self.check_message("Enter two different asset ids", "3", "3", "")

    # TC20 - file is missing or broken so the menu stops
    def test_tc20_file_missing_or_broken(self):
        for broken in ("missing", "{not valid json"):
            if broken == "missing":
                self.path.unlink()
            else:
                self.path.write_text(broken, encoding="utf-8")
            result, output = self.run_menu("3", "1")
            self.assertIs(result, False)
            self.assertIn("Unable to load assets", output)


if __name__ == "__main__":
    unittest.main()