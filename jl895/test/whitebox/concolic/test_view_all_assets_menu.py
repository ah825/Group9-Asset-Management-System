# white box testing - concolic testing
# tool: unittest
# run 1 uses real answers, then each run after it flips one condition from the path, starting from the last
# A = assets, a = first asset, v = its value, ch = menu choice, f = field number, dr = direction
# O = categories listed, pk = category picked, C = assets in that category

import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from src.view_all_assets import view_all_assets_menu

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture",
        "value": 120.0, "status": "In Use", "location": "Office"}


class TestViewAllAssetsMenuConcolic(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_json({"assets": [LAPTOP, DESK]})

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    def run_menu(self, *answers):
        output = io.StringIO()
        with patch("builtins.input", side_effect=list(answers)), redirect_stdout(output):
            result = view_all_assets_menu(self.path)
        return result, output.getvalue()

    # run 1 (starting input), ch = "2", pk = "1", then enter to go back
    # path: A is a list and A isnt empty and v is a number and v is finite and ch != "" and ch != 1 and ch = 2
    #       and O isnt empty and pk != "" and pk is a number and pk >= 1 and pk <= len(O)
    #       and C is a list and a in C
    def test_run1_starting_input(self):
        result, output = self.run_menu("2", "1", "")
        self.assertIs(result, True)
        table = output.split("Category: Electronics")[1]
        self.assertIn("Dell Laptop", table)
        self.assertIn("Total assets: 1\nTotal value: 750.00", table)

    # run 2, flip a in C -> pk = "2" so only the desk is in C
    def test_run2_asset_not_in_category(self):
        result, output = self.run_menu("2", "2", "")
        table = output.split("Category: Furniture")[1]
        self.assertNotIn("Dell Laptop", table)
        self.assertIn("Total assets: 1\nTotal value: 120.00", table)

    # run 3, flip C is a list -> the category cant be loaded
    def test_run3_category_failed(self):
        with patch("src.view_all_assets.organise_categories", return_value=False):
            result, output = self.run_menu("2", "1")
        self.assertIs(result, False)
        self.assertIn("Unable to load category", output)

    # run 4, flip pk <= len(O) -> pk = "3"
    def test_run4_pick_too_big(self):
        result, output = self.run_menu("2", "3", "")
        self.assertIn("Invalid option", output)

    # run 5, flip pk >= 1 -> pk = "0"
    def test_run5_pick_too_small(self):
        result, output = self.run_menu("2", "0", "")
        self.assertIn("Invalid option", output)

    # run 6, flip pk is a number -> pk = "first"
    def test_run6_pick_not_number(self):
        result, output = self.run_menu("2", "first", "")
        self.assertIn("Invalid option", output)

    # run 7, flip pk != "" -> pk = "" (all the categories are shown)
    def test_run7_pick_blank(self):
        result, output = self.run_menu("2", "", "")
        self.assertEqual(output.count("Category: all"), 2)

    # run 8, flip O isnt empty -> no asset has a category
    def test_run8_no_categories(self):
        self.write_json({"assets": [dict(LAPTOP, category=None), dict(DESK, category=" ")]})
        result, output = self.run_menu("2", "")
        self.assertIn("There are no categories to view", output)

    # run 9, flip ch = 2 -> ch = "3"
    # new path: ... and ch != 2 and ch = 3
    def test_run9_filter(self):
        with patch("src.view_all_assets.filter_assets_menu") as filter_menu:
            result, output = self.run_menu("3", "")
        self.assertIs(result, True)
        filter_menu.assert_called_once_with(self.path)

    # run 10, flip ch = 3 -> ch = "4"
    def test_run10_invalid_choice(self):
        result, output = self.run_menu("4", "")
        self.assertIn("Invalid option", output)

    # run 11, flip ch != 1 -> ch = "1" with f = "4", dr = "2"
    # new path: ... and ch = 1 and f is 1 to 6 and dr is 1 or 2 and dr = 2
    def test_run11_sort_descending(self):
        result, output = self.run_menu("1", "4", "2", "")
        table = output.split("Sorted by: value (descending)")[1]
        self.assertLess(table.index("Dell Laptop"), table.index("Desk"))

    # run 12, flip dr = 2 -> dr = "1"
    def test_run12_sort_ascending(self):
        result, output = self.run_menu("1", "4", "1", "")
        table = output.split("Sorted by: value (ascending)")[1]
        self.assertLess(table.index("Desk"), table.index("Dell Laptop"))

    # run 13, flip dr is 1 or 2 -> dr = "3"
    def test_run13_bad_direction(self):
        result, output = self.run_menu("1", "4", "3", "")
        self.assertIn("Invalid option", output)

    # run 14, flip f is 1 to 6 -> f = "7"
    def test_run14_bad_field(self):
        result, output = self.run_menu("1", "7", "")
        self.assertIn("Invalid option", output)

    # run 15, flip ch != "" -> ch = "" (go straight back)
    def test_run15_go_back(self):
        result, output = self.run_menu("")
        self.assertIs(result, True)
        self.assertIn("Total assets: 2\nTotal value: 870.00", output)

    # run 16, flip v is finite -> v = infinity (not added to the total)
    def test_run16_value_not_finite(self):
        self.write_json({"assets": [dict(LAPTOP, value=float("inf")), DESK]})
        result, output = self.run_menu("")
        self.assertIn("Total value: 120.00", output)

    # run 17, flip v is a number -> v = "cheap" (shown as it is)
    # new path: ... and v isnt a number and v != None
    def test_run17_value_not_number(self):
        self.write_json({"assets": [dict(LAPTOP, value="cheap"), DESK]})
        result, output = self.run_menu("")
        self.assertIn("cheap", output)
        self.assertIn("Total value: 120.00", output)

    # run 18, flip v != None -> v = None (shown as N/A)
    def test_run18_value_none(self):
        self.write_json({"assets": [dict(LAPTOP, value=None), DESK]})
        result, output = self.run_menu("")
        self.assertIn("N/A", output)

    # run 19, flip A isnt empty -> A = []
    def test_run19_no_assets(self):
        self.write_json({"assets": []})
        result, output = self.run_menu("")
        self.assertIs(result, True)
        self.assertIn("There are no assets to view", output)

    # run 20, flip A is a list -> the file is missing
    def test_run20_load_failed(self):
        self.path.unlink()
        result, output = self.run_menu()
        self.assertIs(result, False)
        self.assertIn("Unable to load assets", output)


if __name__ == "__main__":
    unittest.main()