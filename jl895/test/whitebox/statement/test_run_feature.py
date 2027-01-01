# white box testing - statement testing
# tool: unittest, coverage.py (statement coverage)
# smallest set of tests that runs every statement in run_feature at least once
# there are this many because a run can only end at one return
# line numbers are from src/main.py, input() is faked with patch

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.main import run_feature

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
DESK = {"asset_id": 3, "name": "Desk", "category": "Furniture",
        "value": 120.0, "status": "Lost", "location": "Warehouse"}


class TestRunFeatureStatement(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_assets(DESK, LAPTOP)

    def tearDown(self):
        self.temp.cleanup()

    def write_assets(self, *assets):
        self.path.write_text(json.dumps({"assets": list(assets)}), encoding="utf-8")

    def read_assets(self):
        return json.loads(self.path.read_text(encoding="utf-8"))["assets"]

    def run_it(self, name, *answers):
        with patch("builtins.input", side_effect=list(answers)):
            return run_feature(name, self.path)

    # S1, covers lines 29-30 (add, it is faked so the real file isnt used)
    def test_s1_add(self):
        with patch("src.main.add_asset", return_value=True):
            self.assertIs(self.run_it("Add an asset"), True)

    # S2, covers lines 32-34 (assets cant load)
    def test_s2_file_missing(self):
        self.path.unlink()
        self.assertIs(self.run_it("Inventory report"), False)

    # S3, covers lines 37-41, 44-45 (id doesnt exist)
    def test_s3_asset_not_found(self):
        self.assertEqual(self.run_it("Remove an asset", "2"), "No asset has that id")

    # S4, covers lines 42-43, 47-50, 53-58 (name is changed then the value isnt a number)
    def test_s4_edit_value_not_number(self):
        self.assertIs(self.run_it("Edit an asset", "1", "HP Laptop", "Computers", "cheap"), False)

    # S5, covers lines 51-52, 59 (details left blank then the asset is saved)
    def test_s5_edit_saved(self):
        self.assertIs(self.run_it("Edit an asset", "1", "", "", "650", "", ""), True)
        self.assertEqual(self.read_assets(), [DESK, dict(LAPTOP, value=650.0)])

    # S6, covers lines 61-64 (not sure about removing)
    def test_s6_remove_not_sure(self):
        self.assertEqual(self.run_it("Remove an asset", "1", "n"), "The asset was not removed")

    # S7, covers line 65 (removed)
    def test_s7_removed(self):
        self.assertIs(self.run_it("Remove an asset", "1", "y"), True)
        self.assertEqual(self.read_assets(), [DESK])

    # S8, covers lines 67-68 (convert)
    def test_s8_convert(self):
        self.assertEqual(self.run_it("Convert an asset value", "1", "EUR"), 877.5)

    # S9, covers line 70 (insurance)
    def test_s9_insurance(self):
        self.assertEqual(self.run_it("Calculate insurance cost", "1"), 37.5)

    # S10, covers lines 72-73 (view by category)
    def test_s10_category(self):
        self.assertEqual(self.run_it("View assets by category", "Furniture"), [DESK])

    # S11, covers lines 75-76 (sort)
    def test_s11_sort(self):
        self.assertIs(self.run_it("Sort saved assets by id"), True)
        self.assertEqual(self.read_assets(), [LAPTOP, DESK])

    # S12, covers lines 78-79 (standardise a status)
    def test_s12_status(self):
        self.assertEqual(self.run_it("Standardise a status", "in use"), "In Use")

    # S13, covers lines 81-82 (duplicates)
    def test_s13_duplicates(self):
        copy = dict(DESK, asset_id=4)
        self.write_assets(DESK, LAPTOP, copy)
        self.assertEqual(self.run_it("Find duplicate assets"), [DESK, copy])

    # S14, covers lines 84-85 (available ids)
    def test_s14_available_ids(self):
        self.assertEqual(self.run_it("Find available ids"), [2])

    # S15, covers lines 87-88 (unrecognised statuses)
    def test_s15_unrecognised(self):
        self.assertEqual(self.run_it("Find unrecognised statuses"), [DESK])

    # S16, covers lines 90-93 (report cant be made)
    def test_s16_report_none(self):
        self.write_assets({"asset_id": 1})
        self.assertIs(self.run_it("Inventory report"), False)

    # S17, covers line 94 (report)
    def test_s17_report(self):
        self.assertEqual(self.run_it("Inventory report"), {"total assets": 2, "electronics": 1, "furniture": 1})

    # S18, covers lines 96-99 (total cant be worked out)
    def test_s18_total_none(self):
        self.write_assets({"asset_id": 1})
        self.assertIs(self.run_it("Total and average value"), False)

    # S19, covers line 100 (total and average)
    def test_s19_total(self):
        self.assertEqual(self.run_it("Total and average value"), {"total": "870.00", "average": "435.00"})

    # S20, covers lines 102-105 (category values cant be worked out)
    def test_s20_category_values_none(self):
        self.write_assets({"asset_id": 1})
        self.assertIs(self.run_it("Value by category"), False)

    # S21, covers lines 106-107 (category values)
    def test_s21_category_values(self):
        self.assertEqual(self.run_it("Value by category"), {"electronics": "total 750.00, average 750.00",
                                                            "furniture": "total 120.00, average 120.00"})

    # S22, covers lines 109-110 (location values)
    def test_s22_location_values(self):
        self.assertEqual(self.run_it("Value by location"), {"office": 750.0, "warehouse": 120.0})

    # S23, covers lines 112-119 (an id for the budget isnt a number)
    def test_s23_budget_not_number(self):
        self.assertIs(self.run_it("Replacement budget", "1,desk", "10"), False)

    # S24, covers line 121 (not a feature)
    def test_s24_not_a_feature(self):
        self.assertIs(self.run_it("Backup"), False)


if __name__ == "__main__":
    unittest.main()