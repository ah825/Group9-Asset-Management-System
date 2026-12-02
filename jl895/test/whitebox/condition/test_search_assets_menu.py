# white box testing - condition testing
# tool: unittest
# every condition in search_assets_menu is made True and False at least once
# input() is faked with patch so each test types a list of answers into the menu

import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from src.search_assets import search_assets_menu

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture",
        "value": 120, "status": "In Use", "location": "Office"}


class TestSearchAssetsMenuCondition(unittest.TestCase):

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
            result = search_assets_menu(self.path)
        return result, output.getvalue()

    # menu choice

    # M1 choice == "" -> True
    def test_m1_choice_blank_true(self):
        result, output = self.run_menu("")
        self.assertIs(result, True)
        self.assertEqual(output.count("1. Search by name"), 1)

    # M1 -> False, M2 choice not in ("1", "2") -> True
    def test_m2_invalid_choice_true(self):
        result, output = self.run_menu("3", "")
        self.assertIn("Invalid option", output)

    # the search text

    # M2 -> False, M3 query == "" -> True
    def test_m3_blank_search_true(self):
        result, output = self.run_menu("1", "", "")
        self.assertIn("Search cannot be blank", output)

    # M3 -> False, M4 search_by == "asset_id" -> False, M7 -> False, M8 -> False,
    # M9 type(value) in (int, float) -> True, M10 math.isfinite(value) -> True
    def test_m3_m4_m8_name_search_false(self):
        result, output = self.run_menu("1", "dell", "")
        self.assertIn("750.00", output)
        self.assertIn("Assets found: 1", output)

    # M4 -> True, M5 not query.isdecimal() -> True
    def test_m5_id_not_whole_number_true(self):
        result, output = self.run_menu("2", "abc", "")
        self.assertIn("Asset id must be a positive whole number", output)

    # M5 -> False, M6 int(query) <= 0 -> True
    def test_m6_id_zero_true(self):
        result, output = self.run_menu("2", "0", "")
        self.assertIn("Asset id must be a positive whole number", output)

    # M5 -> False, M6 int(query) <= 0 -> False
    def test_m5_m6_id_positive_false(self):
        result, output = self.run_menu("2", "2", "")
        self.assertIn("Desk", output)
        self.assertIn("Assets found: 1", output)

    # the search results

    # M7 not isinstance(results, list) -> True
    def test_m7_load_failed_true(self):
        self.path.unlink()
        result, output = self.run_menu("1", "dell")
        self.assertIs(result, False)
        self.assertIn("Unable to load assets", output)

    # M7 -> False, M8 not results -> True
    def test_m8_no_results_true(self):
        result, output = self.run_menu("1", "sofa", "")
        self.assertIn("No assets found for name 'sofa'", output)
        self.assertNotIn("Assets found", output)

    # showing the table

    # M9 type(value) in (int, float) -> False, M11 value is not None -> True
    def test_m9_false_m11_text_value_true(self):
        self.write_json({"assets": [dict(LAPTOP, value="priceless")]})
        result, output = self.run_menu("1", "dell", "")
        self.assertIn("priceless", output)

    # M9 -> False for a bool, it is shown as True
    def test_m9_bool_value_false(self):
        self.write_json({"assets": [dict(LAPTOP, value=True)]})
        result, output = self.run_menu("1", "dell", "")
        laptop_row = [line for line in output.splitlines() if "Dell Laptop" in line][0]
        self.assertTrue(laptop_row.endswith("True"))

    # M9 -> True, M10 math.isfinite(value) -> False
    def test_m10_not_finite_false(self):
        self.write_json({"assets": [dict(LAPTOP, value=float("inf"))]})
        result, output = self.run_menu("1", "dell", "")
        laptop_row = [line for line in output.splitlines() if "Dell Laptop" in line][0]
        self.assertTrue(laptop_row.endswith("inf"))

    # M9 -> False, M11 value is not None -> False
    def test_m11_value_none_false(self):
        self.write_json({"assets": [dict(LAPTOP, value=None)]})
        result, output = self.run_menu("1", "dell", "")
        laptop_row = [line for line in output.splitlines() if "Dell Laptop" in line][0]
        self.assertTrue(laptop_row.endswith("N/A"))


if __name__ == "__main__":
    unittest.main()