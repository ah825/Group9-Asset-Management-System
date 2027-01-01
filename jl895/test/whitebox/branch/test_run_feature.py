# white box testing - branch testing
# tool: unittest, coverage.py (branch coverage)
# smallest set of tests that takes every branch in run_feature at least once
# an except is counted as a branch too, it is either taken or not taken
# line numbers are from src/main.py, T = true branch, F = false branch, input() is faked with patch

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.main import run_feature

LAPTOP = {"asset_id": 2, "name": "Dell Laptop", "category": "Electronics",
          "value": 900.0, "status": "In Use", "location": "Office"}
VAN = {"asset_id": 4, "name": "Van", "category": "Vehicles",
       "value": 5000.0, "status": "Stolen", "location": "Depot"}


class TestRunFeatureBranch(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_assets(VAN, LAPTOP)

    def tearDown(self):
        self.temp.cleanup()

    def write_assets(self, *assets):
        self.path.write_text(json.dumps({"assets": list(assets)}), encoding="utf-8")

    def read_assets(self):
        return json.loads(self.path.read_text(encoding="utf-8"))["assets"]

    def run_it(self, name, *answers):
        with patch("builtins.input", side_effect=list(answers)):
            return run_feature(name, self.path)

    # B1, line 29 T, add_asset is faked so the real file isnt used
    def test_b1_add(self):
        with patch("src.main.add_asset", return_value=True):
            self.assertIs(self.run_it("Add an asset"), True)

    # B2, line 29 F, line 33 T
    def test_b2_file_missing(self):
        self.path.unlink()
        self.assertIs(self.run_it("Value by location"), False)

    # B3, line 33 F, line 37 T, line 40 enter loop and loop ends, line 41 F, line 44 T
    def test_b3_asset_not_found(self):
        self.assertEqual(self.run_it("Edit an asset", "3"), "No asset has that id")

    # B4, line 41 T, line 44 F, line 47 T, line 49 enter loop, line 51 F, line 53 F then T, line 56 except taken
    def test_b4_edit_value_not_number(self):
        self.assertIs(self.run_it("Edit an asset", "2", "HP Laptop", "Computers", "free"), False)

    # B5, line 49 loop ends, line 51 T, line 56 except not taken
    def test_b5_edit_saved(self):
        self.assertIs(self.run_it("Edit an asset", "2", "", "", "850", "", ""), True)
        self.assertEqual(self.read_assets(), [VAN, dict(LAPTOP, value=850.0)])

    # B6, line 47 F, line 61 T, line 63 T
    def test_b6_remove_not_sure(self):
        self.assertEqual(self.run_it("Remove an asset", "4", "no"), "The asset was not removed")

    # B7, line 63 F
    def test_b7_removed(self):
        self.assertIs(self.run_it("Remove an asset", "4", "yes"), True)
        self.assertEqual(self.read_assets(), [LAPTOP])

    # B8, line 61 F, line 67 T
    def test_b8_convert(self):
        self.assertEqual(self.run_it("Convert an asset value", "2", "EUR"), 1053.0)

    # B9, line 67 F
    def test_b9_insurance(self):
        self.assertEqual(self.run_it("Calculate insurance cost", "2"), 45.0)

    # B10, line 37 F, line 72 T
    def test_b10_category(self):
        self.assertEqual(self.run_it("View assets by category", "Vehicles"), [VAN])

    # B11, line 72 F, line 75 T
    def test_b11_sort(self):
        self.assertIs(self.run_it("Sort saved assets by id"), True)
        self.assertEqual(self.read_assets(), [LAPTOP, VAN])

    # B12, line 75 F, line 78 T
    def test_b12_status(self):
        self.assertEqual(self.run_it("Standardise a status", "available"), "Available")

    # B13, line 78 F, line 81 T
    def test_b13_duplicates(self):
        copy = dict(VAN, asset_id=5)
        self.write_assets(VAN, LAPTOP, copy)
        self.assertEqual(self.run_it("Find duplicate assets"), [VAN, copy])

    # B14, line 81 F, line 84 T
    def test_b14_available_ids(self):
        self.assertEqual(self.run_it("Find available ids"), [1, 3])

    # B15, line 84 F, line 87 T
    def test_b15_unrecognised(self):
        self.assertEqual(self.run_it("Find unrecognised statuses"), [VAN])

    # B16, line 87 F, line 90 T, line 92 T
    def test_b16_report_none(self):
        self.write_assets({"asset_id": 2})
        self.assertIs(self.run_it("Inventory report"), False)

    # B17, line 92 F
    def test_b17_report(self):
        self.assertEqual(self.run_it("Inventory report"), {"total assets": 2, "electronics": 1, "vehicles": 1})

    # B18, line 90 F, line 96 T, line 98 T
    def test_b18_total_none(self):
        self.write_assets({"asset_id": 2})
        self.assertIs(self.run_it("Total and average value"), False)

    # B19, line 98 F
    def test_b19_total(self):
        self.assertEqual(self.run_it("Total and average value"), {"total": "5,900.00", "average": "2,950.00"})

    # B20, line 96 F, line 102 T, line 104 T
    def test_b20_category_values_none(self):
        self.write_assets({"asset_id": 2})
        self.assertIs(self.run_it("Value by category"), False)

    # B21, line 104 F
    def test_b21_category_values(self):
        self.assertEqual(self.run_it("Value by category"), {"electronics": "total 900.00, average 900.00",
                                                            "vehicles": "total 5,000.00, average 5,000.00"})

    # B22, line 102 F, line 109 T
    def test_b22_location_values(self):
        self.assertEqual(self.run_it("Value by location"), {"office": 900.0, "depot": 5000.0})

    # B23, line 109 F, line 112 T, line 118 except taken
    def test_b23_budget_not_number(self):
        self.assertIs(self.run_it("Replacement budget", "2", "lots"), False)

    # B24, line 118 except not taken
    def test_b24_budget(self):
        self.assertEqual(self.run_it("Replacement budget", "2,4", ""), {
            "replacement_count": 2, "base_cost": 5900.0, "contingency_cost": 0.0, "total_budget": 5900.0})

    # B25, line 112 F
    def test_b25_not_a_feature(self):
        self.assertIs(self.run_it("Backup"), False)


if __name__ == "__main__":
    unittest.main()