# white box testing - condition testing
# tool: unittest, input() is faked with patch
# every condition in run_feature is made True and False at least once
# each ValueError in an except is treated as its own condition

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.main import run_feature

LAPTOP = {"asset_id": 3, "name": "Dell Laptop", "category": "Electronics",
          "value": 800.0, "status": "Available", "location": "Office"}
DESK = {"asset_id": 1, "name": "Desk", "category": "Furniture",
        "value": 100, "status": "Lost", "location": "Office"}
ASSETS = [LAPTOP, DESK]
NO_DETAILS = [{"asset_id": 1}]


class TestRunFeatureCondition(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_assets(ASSETS)

    def tearDown(self):
        self.temp.cleanup()

    def write_assets(self, assets):
        self.path.write_text(json.dumps({"assets": assets}), encoding="utf-8")

    # types the answers in, then checks the result and that every answer was asked for
    def check(self, name, answers, expected):
        with patch("builtins.input", side_effect=answers) as fake_input:
            result = run_feature(name, self.path)
        self.assertEqual(result, expected)
        self.assertIs(type(result), type(expected))
        self.assertEqual(fake_input.call_count, len(answers))

    # checks what is in the file afterwards
    def check_saved(self, expected):
        self.assertEqual(json.loads(self.path.read_text(encoding="utf-8")), {"assets": expected})

    # adding and loading

    # C1 name == "Add an asset" -> True, add_asset is faked so the real file isnt used
    def test_c1_add_true(self):
        with patch("src.main.add_asset", return_value=True) as fake_add:
            self.check("Add an asset", [], True)
        fake_add.assert_called_once_with()

    # C1 -> False, C2 not isinstance(assets, list) -> True
    def test_c2_not_loaded_true(self):
        self.path.unlink()
        self.check("Inventory report", [], False)

    # finding the asset

    # C2 -> False, C3 name in the four features -> True, C4 id matches -> False then True, C5 asset is None -> False
    def test_c3_c4_c5_asset_found(self):
        self.check("Calculate insurance cost", ["3"], 40.0)

    # C4 id matches -> False for every asset, C5 asset is None -> True
    def test_c5_asset_not_found_true(self):
        self.check("Calculate insurance cost", ["2"], "No asset has that id")

    # editing

    # C6 name == "Edit an asset" -> True, C7 answer == "" -> True for every detail
    def test_c7_edit_blank_true(self):
        self.check("Edit an asset", ["3", "", "", "", "", ""], True)
        self.check_saved(ASSETS)

    # C7 -> False, C8 field == "value" -> False
    def test_c8_edit_not_value_false(self):
        self.check("Edit an asset", ["3", "HP Laptop", "", "", "", ""], True)
        self.check_saved([dict(LAPTOP, name="HP Laptop"), DESK])

    # C8 field == "value" -> True, C9 ValueError raised -> False
    def test_c9_edit_value_number_false(self):
        self.check("Edit an asset", ["3", "", "", "5.5", "", ""], True)
        self.check_saved([dict(LAPTOP, value=5.5), DESK])

    # C9 ValueError raised -> True
    def test_c9_edit_value_not_number_true(self):
        self.check("Edit an asset", ["3", "", "", "five"], False)
        self.check_saved(ASSETS)

    # removing

    # C6 -> False, C10 name == "Remove an asset" -> True, C11 answer not in ("y", "yes") -> True
    def test_c11_remove_not_sure_true(self):
        self.check("Remove an asset", ["3", "no"], "The asset was not removed")
        self.check_saved(ASSETS)

    # C11 -> False with y
    def test_c11_remove_y_false(self):
        self.check("Remove an asset", ["3", "y"], True)
        self.check_saved([DESK])

    # C11 -> False with yes
    def test_c11_remove_yes_false(self):
        self.check("Remove an asset", ["3", "yes"], True)
        self.check_saved([DESK])

    # converting and insurance

    # C10 -> False, C12 name == "Convert an asset value" -> True
    def test_c12_convert_true(self):
        self.check("Convert an asset value", ["3", "EUR"], 936.0)

    # C12 -> False so it must be the insurance cost
    def test_c12_insurance_false(self):
        self.check("Calculate insurance cost", ["3"], 40.0)

    # features that work on the whole file

    # C3 -> False, C13 name == "View assets by category" -> True
    def test_c13_category_true(self):
        self.check("View assets by category", ["Furniture"], [DESK])

    # C13 -> False, C14 name == "Sort saved assets by id" -> True
    def test_c14_sort_true(self):
        self.check("Sort saved assets by id", [], True)
        self.check_saved([DESK, LAPTOP])

    # C14 -> False, C15 name == "Standardise a status" -> True
    def test_c15_status_true(self):
        self.check("Standardise a status", ["retired"], "Retired")

    # C15 -> False, C16 name == "Find duplicate assets" -> True
    def test_c16_duplicates_true(self):
        copy = dict(DESK, asset_id=4)
        self.write_assets([DESK, LAPTOP, copy])
        self.check("Find duplicate assets", [], [DESK, copy])

    # C16 -> False, C17 name == "Find available ids" -> True
    def test_c17_available_ids_true(self):
        self.check("Find available ids", [], [2])

    # C17 -> False, C18 name == "Find unrecognised statuses" -> True
    def test_c18_unrecognised_true(self):
        self.check("Find unrecognised statuses", [], [DESK])

    # reports

    # C18 -> False, C19 name == "Inventory report" -> True, C20 report is None -> False
    def test_c20_report_false(self):
        self.check("Inventory report", [], {"total assets": 2, "electronics": 1, "furniture": 1})

    # C20 report is None -> True because the category is missing
    def test_c20_report_true(self):
        self.write_assets(NO_DETAILS)
        self.check("Inventory report", [], False)

    # C19 -> False, C21 name == "Total and average value" -> True, C22 values is None -> False
    def test_c22_total_false(self):
        self.check("Total and average value", [], {"total": "900.00", "average": "450.00"})

    # C22 values is None -> True because the value is missing
    def test_c22_total_true(self):
        self.write_assets(NO_DETAILS)
        self.check("Total and average value", [], False)

    # C21 -> False, C23 name == "Value by category" -> True, C24 values is None -> False
    def test_c24_category_values_false(self):
        self.check("Value by category", [], {"electronics": "total 800.00, average 800.00",
                                             "furniture": "total 100.00, average 100.00"})

    # C24 values is None -> True because the category and value are missing
    def test_c24_category_values_true(self):
        self.write_assets(NO_DETAILS)
        self.check("Value by category", [], False)

    # C23 -> False, C25 name == "Value by location" -> True
    def test_c25_location_true(self):
        self.check("Value by location", [], {"office": 900.0})

    # replacement budget

    # C25 -> False, C26 name == "Replacement budget" -> True, C27 percentage typed -> True, C28 ValueError -> False
    def test_c27_percentage_typed_true(self):
        self.check("Replacement budget", ["1", "50"],
                   {"replacement_count": 1, "base_cost": 100.0, "contingency_cost": 50.0, "total_budget": 150.0})

    # C27 percentage typed -> False so 0 is used
    def test_c27_percentage_blank_false(self):
        self.check("Replacement budget", ["1", ""],
                   {"replacement_count": 1, "base_cost": 100.0, "contingency_cost": 0.0, "total_budget": 100.0})

    # C28 ValueError raised -> True from the ids
    def test_c28_ids_not_numbers_true(self):
        self.check("Replacement budget", ["desk", "50"], False)

    # C28 ValueError raised -> True from the percentage
    def test_c28_percentage_not_number_true(self):
        self.check("Replacement budget", ["1", "half"], False)

    # C26 -> False because it isnt a feature
    def test_c26_not_a_feature_false(self):
        self.check("Backup", [], False)


if __name__ == "__main__":
    unittest.main()