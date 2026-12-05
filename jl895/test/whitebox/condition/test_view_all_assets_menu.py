# white box testing - condition testing
# tool: unittest
# every condition in view_all_assets_menu is made True and False at least once
# input() is faked with patch so each test types a list of answers into the menu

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


class TestViewAllAssetsMenuCondition(unittest.TestCase):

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

    # loading the assets

    # M1 not isinstance(all_assets, list) -> True
    def test_m1_load_failed_true(self):
        self.path.unlink()
        result, output = self.run_menu()
        self.assertIs(result, False)
        self.assertIn("Unable to load assets", output)

    # M1 -> False, M2 category is not None -> False, M5 category shown -> False, M6 descending -> False
    def test_m1_m2_m5_m6_first_view_false(self):
        result, output = self.run_menu("")
        self.assertIs(result, True)
        self.assertIn("Category: all\nSorted by: asset id (ascending)", output)

    # M2 category is not None -> True, M3 not isinstance(in_category, list) -> True
    def test_m3_category_failed_true(self):
        with patch("src.view_all_assets.organise_categories", return_value=False):
            result, output = self.run_menu("2", "1")
        self.assertIs(result, False)
        self.assertIn("Unable to load category", output)

    # M3 -> False, M4 asset in in_category -> True for the laptop and False for the desk, M5 -> True
    def test_m3_m4_m5_category_shown(self):
        result, output = self.run_menu("2", "1", "")
        table = output.split("Category: Electronics")[1]
        self.assertIn("Dell Laptop", table)
        self.assertNotIn("Desk", table)

    # showing the table

    # M7 not shown -> True
    def test_m7_no_assets_true(self):
        self.write_json({"assets": []})
        result, output = self.run_menu("")
        self.assertIn("There are no assets to view", output)
        self.assertNotIn("Name", output)

    # M7 -> False, M8 type(value) in (int, float) -> True, M9 math.isfinite(value) -> True
    def test_m7_false_m8_m9_number_true(self):
        result, output = self.run_menu("")
        self.assertIn("Name", output)
        self.assertIn("Total value: 870.00", output)

    # M8 type(value) in (int, float) -> False, M10 value is not None -> True
    def test_m8_false_m10_text_value_true(self):
        self.write_json({"assets": [dict(LAPTOP, value="priceless")]})
        result, output = self.run_menu("")
        self.assertIn("priceless", output)
        self.assertIn("Total value: 0.00", output)

    # M8 -> False for a bool, it is shown as True and not added to the total
    def test_m8_bool_value_false(self):
        self.write_json({"assets": [dict(LAPTOP, value=True)]})
        result, output = self.run_menu("")
        self.assertIn("True", output)
        self.assertIn("Total value: 0.00", output)

    # M8 -> True, M9 math.isfinite(value) -> False
    def test_m9_not_finite_false(self):
        self.write_json({"assets": [dict(LAPTOP, value=float("inf")), DESK]})
        result, output = self.run_menu("")
        self.assertIn("Total value: 120.00", output)

    # M8 -> False, M10 value is not None -> False
    def test_m10_value_none_false(self):
        self.write_json({"assets": [dict(LAPTOP, value=None)]})
        result, output = self.run_menu("")
        self.assertIn("N/A", output)

    # main menu choice

    # M11 choice == "" -> True
    def test_m11_choice_blank_true(self):
        result, output = self.run_menu("")
        self.assertIs(result, True)
        self.assertEqual(output.count("1. Sort assets"), 1)

    # M11 -> False, M12 choice == "1" -> False, M16 choice == "2" -> False, M24 choice == "3" -> False
    def test_m12_m16_m24_invalid_choice_false(self):
        result, output = self.run_menu("4", "")
        self.assertIn("Invalid option", output)

    # M12 choice == "1" -> True
    def test_m12_sort_choice_true(self):
        result, output = self.run_menu("1", "", "")
        self.assertIn("1. asset id\n2. name\n", output)

    # M16 choice == "2" -> True
    def test_m16_category_choice_true(self):
        result, output = self.run_menu("2", "", "")
        self.assertIn("1. Electronics\n2. Furniture\n", output)

    # M24 choice == "3" -> True
    def test_m24_filter_choice_true(self):
        with patch("src.view_all_assets.filter_assets_menu") as filter_menu:
            result, output = self.run_menu("3", "")
        filter_menu.assert_called_once_with(self.path)

    # option 1

    # M13 pick not in 1 to 6 -> True
    def test_m13_bad_field_number_true(self):
        result, output = self.run_menu("1", "0", "")
        self.assertIn("Invalid option", output)

    # M13 -> False, M14 direction not in 1/2 -> True
    def test_m14_bad_direction_true(self):
        result, output = self.run_menu("1", "6", "", "")
        self.assertIn("Invalid option", output)

    # M13 -> False, M14 -> False, M15 direction == "2" -> False
    def test_m15_ascending_false(self):
        result, output = self.run_menu("1", "4", "1", "")
        self.assertIn("Sorted by: value (ascending)", output)

    # M15 direction == "2" -> True, M6 descending -> True
    def test_m15_m6_descending_true(self):
        result, output = self.run_menu("1", "6", "2", "")
        self.assertIn("Sorted by: location (descending)", output)

    # option 2

    # M17 isinstance(value, str) -> False, M19 not options -> True
    def test_m17_false_m19_true(self):
        self.write_json({"assets": [dict(LAPTOP, category=5)]})
        result, output = self.run_menu("2", "")
        self.assertIn("There are no categories to view", output)

    # M17 -> True, M18 value.strip() -> False (blank category skipped), M19 -> True
    def test_m18_blank_category_false(self):
        self.write_json({"assets": [dict(LAPTOP, category="   ")]})
        result, output = self.run_menu("2", "")
        self.assertIn("There are no categories to view", output)

    # M17 -> True, M18 -> True, M19 not options -> False, M20 pick == "" -> True
    def test_m17_m18_m20_pick_blank_true(self):
        result, output = self.run_menu("2", "", "")
        self.assertEqual(output.count("Category: all"), 2)

    # M20 -> False, M21 pick.isdecimal() -> False
    def test_m21_pick_not_decimal_false(self):
        result, output = self.run_menu("2", "one", "")
        self.assertIn("Invalid option", output)

    # M21 -> True, M22 1 <= int(pick) -> False
    def test_m22_pick_too_small_false(self):
        result, output = self.run_menu("2", "0", "")
        self.assertIn("Invalid option", output)

    # M22 -> True, M23 int(pick) <= len(options) -> False
    def test_m23_pick_too_big_false(self):
        result, output = self.run_menu("2", "3", "")
        self.assertIn("Invalid option", output)

    # M21, M22, M23 -> all True (last option still counts)
    def test_m21_m22_m23_pick_last_true(self):
        result, output = self.run_menu("2", "2", "")
        self.assertIn("Category: Furniture", output)


if __name__ == "__main__":
    unittest.main()