# white box testing - condition testing
# tool: unittest
# every condition in filter_assets_menu is made True and False at least once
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


class TestFilterAssetsMenuCondition(unittest.TestCase):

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
            result = filter_assets_menu(self.path)
        return result, output.getvalue()

    # main menu choice

    # M1 choice == "" -> True, M22 active -> False (no filters so "none" is shown)
    def test_m1_choice_blank_true(self):
        result, output = self.run_menu("")
        self.assertIs(result, True)
        self.assertIn("Current filters: none", output)

    # M1 -> False, M2 choice in 1/2/3 -> False, M11 choice == "4" -> False, M17 choice == "5" -> False
    def test_m2_m11_m17_invalid_choice_false(self):
        result, output = self.run_menu("7", "")
        self.assertIn("Invalid option", output)

    # M2 choice in 1/2/3 -> True
    def test_m2_text_choice_true(self):
        result, output = self.run_menu("2", "1", "")
        self.assertIn("Existing status options:", output)

    # M11 choice == "4" -> True
    def test_m11_value_choice_true(self):
        result, output = self.run_menu("4", "", "", "")
        self.assertIn("Matching assets: 2", output)

    # M17 choice == "5" -> True
    def test_m17_clear_choice_true(self):
        result, output = self.run_menu("5", "")
        self.assertIn("Filters cleared", output)

    # options 1, 2, 3

    # M3 not isinstance(all_assets, list) -> True
    def test_m3_load_failed_true(self):
        self.path.unlink()
        result, output = self.run_menu("1", "")
        self.assertIn("Unable to load assets", output)

    # M3 -> False, M4 isinstance(value, str) -> True, M5 value.strip() -> True
    def test_m3_m4_m5_load_ok_true(self):
        result, output = self.run_menu("1", "1", "")
        self.assertIn("1. Electronics", output)

    # M4 isinstance(value, str) -> False, M6 not options -> True
    def test_m4_m6_no_string_values_true(self):
        self.write_json({"assets": [dict(LAPTOP, location=5)]})
        result, output = self.run_menu("3", "")
        self.assertIn("There are no location values to filter by", output)

    # M4 -> True, M5 value.strip() -> False (blank value skipped), M6 -> True
    def test_m5_blank_value_false(self):
        self.write_json({"assets": [dict(LAPTOP, status="   ")]})
        result, output = self.run_menu("2", "")
        self.assertIn("There are no status values to filter by", output)

    # M6 not options -> False, M7 pick == "" -> True
    def test_m7_pick_blank_true(self):
        result, output = self.run_menu("1", "", "")
        self.assertIn("Matching assets: 2", output)

    # M7 -> False, M8 pick.isdecimal() -> False
    def test_m8_pick_not_decimal_false(self):
        result, output = self.run_menu("1", "one", "")
        self.assertIn("Invalid option", output)

    # M8 -> True, M9 1 <= int(pick) -> False
    def test_m9_pick_too_small_false(self):
        result, output = self.run_menu("1", "0", "")
        self.assertIn("Invalid option", output)

    # M9 -> True, M10 int(pick) <= len(options) -> False
    def test_m10_pick_too_big_false(self):
        result, output = self.run_menu("1", "3", "")
        self.assertIn("Invalid option", output)

    # M9 -> True, M10 -> True (last option still counts)
    def test_m10_pick_last_true(self):
        result, output = self.run_menu("1", "2", "")
        self.assertIn("Matching assets: 1", output)
        self.assertIn("Desk", output)

    # option 4

    # M12 min_text -> True, M13 max_text -> True, M14 ValueError -> False
    def test_m12_m13_both_given_true(self):
        result, output = self.run_menu("4", "100", "200", "")
        self.assertIn("Matching assets: 1", output)

    # M12 min_text -> False, M13 max_text -> False
    def test_m12_m13_both_blank_false(self):
        result, output = self.run_menu("4", "", "", "")
        self.assertIn("Matching assets: 2", output)

    # M14 ValueError raised -> True
    def test_m14_value_error_true(self):
        result, output = self.run_menu("4", "1", "two", "")
        self.assertIn("Values must be non-negative numbers", output)

    # M15 value is not None -> True, not isfinite -> True
    def test_m15_not_finite_true(self):
        result, output = self.run_menu("4", "nan", "", "")
        self.assertIn("Values must be non-negative numbers", output)

    # M15 not isfinite -> False, value < 0 -> True
    def test_m15_negative_true(self):
        result, output = self.run_menu("4", "", "-3", "")
        self.assertIn("Values must be non-negative numbers", output)

    # M16 min not None -> True, max not None -> True, min > max -> True
    def test_m16_min_more_than_max_true(self):
        result, output = self.run_menu("4", "300", "200", "")
        self.assertIn("Minimum value cannot be more than maximum value", output)

    # M16 min > max -> False (equal values allowed)
    def test_m16_min_equals_max_false(self):
        result, output = self.run_menu("4", "120", "120", "")
        self.assertIn("Matching assets: 1", output)

    # M16 min not None -> True, max not None -> False
    def test_m16_max_none_false(self):
        result, output = self.run_menu("4", "500", "", "")
        self.assertIn("Matching assets: 1", output)

    # showing the results

    # M18 not isinstance(results, list) -> True
    def test_m18_results_failed_true(self):
        self.path.write_text("{bad json", encoding="utf-8")
        result, output = self.run_menu("4", "", "", "")
        self.assertIn("Unable to filter assets", output)

    # M18 -> False, M19 not results -> True
    def test_m19_no_results_true(self):
        result, output = self.run_menu("4", "1000", "", "")
        self.assertIn("No assets match the current filters.", output)

    # M19 -> False, M20 value is a number -> True, M22 active -> True
    def test_m19_m20_number_value_true(self):
        result, output = self.run_menu("1", "1", "")
        self.assertIn("750.00", output)
        self.assertIn("Current filters: category = Electronics", output)

    # M20 value is a number -> False, M21 value is not None -> True
    def test_m20_m21_text_value(self):
        self.write_json({"assets": [dict(LAPTOP, value="priceless")]})
        result, output = self.run_menu("1", "1", "")
        self.assertIn("priceless", output)

    # M20 -> False, M21 value is not None -> False
    def test_m21_value_none_false(self):
        self.write_json({"assets": [dict(LAPTOP, value=None)]})
        result, output = self.run_menu("1", "1", "")
        self.assertIn("N/A", output)

    # M20 -> False for a bool value, it is shown as True not 1.00
    def test_m20_bool_value_false(self):
        self.write_json({"assets": [dict(LAPTOP, value=True)]})
        result, output = self.run_menu("1", "1", "")
        self.assertIn("True", output)
        self.assertNotIn("1.00", output)


if __name__ == "__main__":
    unittest.main()