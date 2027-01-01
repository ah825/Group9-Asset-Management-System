# white box testing - condition testing
# tool: unittest
# every condition in highest_lowest_assets_menu is made True and False at least once
# input() is faked with patch so each test types a list of answers into the menu

import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from src.highest_lowest_assets import highest_lowest_assets_menu

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture",
        "value": 120, "status": "In Use", "location": "Office"}


class TestHighestLowestAssetsMenuCondition(unittest.TestCase):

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
            result = highest_lowest_assets_menu(self.path)
        return result, output.getvalue()

    # menu choice

    # M1 choice == "" -> True
    def test_m1_choice_blank_true(self):
        result, output = self.run_menu("")
        self.assertIs(result, True)
        self.assertEqual(output.count("1. Check all assets"), 1)

    # M1 -> False, M2 choice not in ("1", "2") -> True
    def test_m2_invalid_choice_true(self):
        result, output = self.run_menu("3", "")
        self.assertIn("Invalid option", output)
        self.assertNotIn("Highest value", output)

    # M2 -> False, M3 choice == "2" -> False, M5 -> False, M6 -> False
    def test_m2_m3_all_assets_false(self):
        result, output = self.run_menu("1", "")
        self.assertIs(result, True)
        highest, lowest = output.split("Lowest value")
        self.assertIn("Dell Laptop", highest)
        self.assertIn("Desk", lowest)

    # the category

    # M3 choice == "2" -> True, M4 category == "" -> True
    def test_m4_blank_category_true(self):
        result, output = self.run_menu("2", "  ", "")
        self.assertIn("Category cannot be blank", output)
        self.assertNotIn("Highest value", output)

    # M3 -> True, M4 category == "" -> False
    def test_m4_category_given_false(self):
        result, output = self.run_menu("2", "furniture", "")
        self.assertIn("Highest value", output)
        self.assertNotIn("Dell Laptop", output)

    # the results

    # M5 not isinstance(results, tuple) -> True
    def test_m5_load_failed_true(self):
        self.path.unlink()
        result, output = self.run_menu("1")
        self.assertIs(result, False)
        self.assertIn("Unable to load assets", output)

    # M5 -> False, M6 not highest -> True, M7 category is None -> True
    def test_m6_m7_no_assets_true(self):
        self.write_json({"assets": []})
        result, output = self.run_menu("1", "")
        self.assertIs(result, True)
        self.assertIn("No assets with a valid value found\n", output)

    # M6 -> True, M7 category is None -> False
    def test_m7_no_assets_in_category_false(self):
        result, output = self.run_menu("2", "Vehicles", "")
        self.assertIs(result, True)
        self.assertIn("No assets with a valid value found in 'Vehicles'", output)


if __name__ == "__main__":
    unittest.main()