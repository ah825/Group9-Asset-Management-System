# Black-box testing: Category Partition (spec: calculate_insurance_cost.txt)
# Tool: unittest
# Expected result is given by each test's assert. Actual result: all tests passed.

import unittest

from src.insurance import calculate_insurance_cost


def make_asset(value, category="Electronics", status="Available"):
    return {"asset_id": 1, "name": "Laptop", "category": category,
            "value": value, "status": status, "location": "Office"}


class TestCalculateInsuranceCostCategoryPartition(unittest.TestCase):

    # TC1, Category: Electronics, Status: Available, Value: Normal
    def test_electronics(self):
        self.assertEqual(calculate_insurance_cost(make_asset(1000)), 50.0)

    # TC2, Category: Vehicles, Status: In Use
    def test_vehicles(self):
        self.assertEqual(calculate_insurance_cost(make_asset(20000, "Vehicles", "In Use")), 1600.0)

    # TC3, Category: Property
    def test_property(self):
        self.assertEqual(calculate_insurance_cost(make_asset(250000, "Property")), 2500.0)

    # TC4, Category: Any other category (default 3%)
    def test_other_category(self):
        self.assertEqual(calculate_insurance_cost(make_asset(1000, "Furniture")), 30.0)

    # TC5, Status: In Repair (10% off)
    def test_in_repair(self):
        self.assertEqual(calculate_insurance_cost(make_asset(1000, "Electronics", "In Repair")), 45.0)

    # TC6, Status: Retired (not insured)
    # assertIsNot is needed because False == 0.0 in Python
    def test_retired(self):
        result = calculate_insurance_cost(make_asset(1000, "Electronics", "Retired"))
        self.assertIsNot(result, False)
        self.assertEqual(result, 0.0)

    # TC7, Category: Different spaces or capitals [single]
    def test_category_spaces_and_capitals(self):
        self.assertEqual(calculate_insurance_cost(make_asset(1000, " VEHICLES ")), 80.0)

    # TC8, Status: Different spaces or capitals [single]
    def test_status_spaces_and_capitals(self):
        self.assertEqual(calculate_insurance_cost(make_asset(1000, "Electronics", " IN  repair")), 45.0)

    # TC9, Status: Status that is not a standard one [single] (charged like an active asset)
    def test_non_standard_status(self):
        self.assertEqual(calculate_insurance_cost(make_asset(1000, "Electronics", "Broken")), 50.0)

    # TC10, Value: Zero (no minimum charge)
    # assertIsNot is needed because False == 0.0 in Python
    def test_zero_value(self):
        result = calculate_insurance_cost(make_asset(0))
        self.assertIsNot(result, False)
        self.assertEqual(result, 0.0)

    # TC11, Value: Cost below the minimum charge (50 x 5% = 2.50 -> 10.00)
    def test_below_minimum(self):
        self.assertEqual(calculate_insurance_cost(make_asset(50)), 10.0)

    # TC12, Value: Cost exactly the minimum charge (200 x 5% = 10.00)
    def test_exactly_minimum(self):
        self.assertEqual(calculate_insurance_cost(make_asset(200)), 10.0)

    # TC13, Value: Cost just above the minimum charge (201 x 5% = 10.05)
    def test_just_above_minimum(self):
        self.assertEqual(calculate_insurance_cost(make_asset(201)), 10.05)

    # TC14, Value: Very large value [single]
    def test_very_large_value(self):
        self.assertEqual(calculate_insurance_cost(make_asset(1000000, "Vehicles")), 80000.0)

    # TC15, Asset Input: Not a dictionary [error]
    def test_not_dict(self):
        self.assertIs(calculate_insurance_cost("Laptop"), False)

    # TC16, Asset Input: Missing a field [error]
    def test_missing_field(self):
        asset = make_asset(1000)
        del asset["status"]
        self.assertIs(calculate_insurance_cost(asset), False)

    # TC17, Asset Input: Invalid value (negative) [error]
    def test_negative_value(self):
        self.assertIs(calculate_insurance_cost(make_asset(-1)), False)

    # TC18, Asset Input: Invalid value (text) [error]
    def test_text_value(self):
        self.assertIs(calculate_insurance_cost(make_asset("1000")), False)

    # TC19, Asset Input: Blank text field [error]
    def test_blank_category(self):
        self.assertIs(calculate_insurance_cost(make_asset(1000, "   ")), False)


if __name__ == "__main__":
    unittest.main()