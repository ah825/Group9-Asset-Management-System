# white box testing - condition testing
# tool: unittest
# every condition in pick_assets_menu is made True and False at least once
# the error type in the except is treated as its own condition
# input() is faked with patch so each test types a list of answers into the menu

import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from src.pick_assets import pick_assets_menu

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture",
        "value": 120, "status": "In Use", "location": "Warehouse"}

BAD_NUMBER = "Enter a whole number of at least 1"


class TestPickAssetsMenuCondition(unittest.TestCase):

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
            result = pick_assets_menu(self.path)
        return result, output.getvalue()

    # the number of assets

    # M1 answer == "" -> True
    def test_m1_number_blank_true(self):
        result, output = self.run_menu("")
        self.assertIs(result, True)
        self.assertEqual(output, "\n Pick Assets for Audit\n")

    # M1 -> False, M2 ValueError raised -> True, M3 count < 1 -> True
    def test_m2_value_error_true(self):
        result, output = self.run_menu("lots", "")
        self.assertIs(result, True)
        self.assertIn(BAD_NUMBER, output)

    # M2 -> False, M3 count < 1 -> True
    def test_m3_number_zero_true(self):
        result, output = self.run_menu("0", "")
        self.assertIs(result, True)
        self.assertIn(BAD_NUMBER, output)

    # M1, M2, M3 -> False with the smallest number allowed
    def test_m1_m2_m3_number_one_false(self):
        result, output = self.run_menu("1", "", "")
        self.assertIs(result, True)
        self.assertNotIn(BAD_NUMBER, output)
        self.assertIn("Assets to check: 1\n", output)

    # the location

    # M4 location == "" -> True so both locations are used
    def test_m4_location_blank_true(self):
        result, output = self.run_menu("2", "", "")
        self.assertIs(result, True)
        self.assertIn("Dell Laptop", output)
        self.assertIn("Desk", output)

    # M4 location == "" -> False so only one location is used
    def test_m4_location_given_false(self):
        result, output = self.run_menu("1", "Warehouse", "")
        self.assertIs(result, True)
        self.assertNotIn("Dell Laptop", output)
        self.assertIn("Desk", output)

    # the results

    # M5 not isinstance(picked, list) -> True
    def test_m5_load_failed_true(self):
        self.path.unlink()
        result, output = self.run_menu("1", "")
        self.assertIs(result, False)
        self.assertIn("Unable to load assets", output)

    # M5 -> False, M6 not picked -> True, M7 location is None -> True
    def test_m6_m7_nothing_in_file_true(self):
        self.write_json({"assets": []})
        result, output = self.run_menu("1", "", "")
        self.assertIs(result, True)
        self.assertIn("No assets to pick from\n", output)

    # M6 -> True, M7 location is None -> False
    def test_m7_nothing_in_location_false(self):
        result, output = self.run_menu("1", "Garage", "")
        self.assertIs(result, True)
        self.assertIn("No assets to pick from in 'Garage'\n", output)

    # M6 -> False, M8 len(picked) < count -> True
    def test_m8_fewer_than_asked_true(self):
        result, output = self.run_menu("3", "", "")
        self.assertIs(result, True)
        self.assertIn("You asked for 3 but only 2 could be picked\n", output)
        self.assertIn("Assets to check: 2\n", output)

    # M5, M6 -> False, M8 len(picked) < count -> False
    def test_m5_m6_m8_enough_assets_false(self):
        result, output = self.run_menu("2", "", "")
        self.assertIs(result, True)
        self.assertNotIn("No assets to pick from", output)
        self.assertNotIn("You asked for", output)
        self.assertIn("Assets to check: 2\n", output)


if __name__ == "__main__":
    unittest.main()