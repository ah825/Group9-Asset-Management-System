# White-box testing: Branch Testing
# Tool: unittest, coverage.py (branch coverage)
# Smallest set of tests that takes every branch in calculate_insurance_cost at least once.
# Line numbers refer to src/insurance.py. T = True branch, F = False branch.
# Expected result is given by each test's assert. Actual result: all tests passed.

import unittest

from src.insurance import calculate_insurance_cost


def make_asset(value, category="Electronics", status="Available"):
    return {"asset_id": 1, "name": "Laptop", "category": category,
            "value": value, "status": status, "location": "Office"}


class TestCalculateInsuranceCostBranch(unittest.TestCase):

    # B1: line 21 T
    def test_b1_invalid_asset(self):
        self.assertIs(calculate_insurance_cost(make_asset(-5)), False)

    # B2: line 21 F, line 27 T
    def test_b2_retired(self):
        result = calculate_insurance_cost(make_asset(1000, "Electronics", "Retired"))
        self.assertIsNot(result, False)
        self.assertEqual(result, 0.0)

    # B3: line 27 F, line 32 enter loop, line 33 F then T (break), line 40 T, line 44 F
    def test_b3_vehicle_in_repair(self):
        self.assertEqual(calculate_insurance_cost(make_asset(20000, "Vehicles", "In Repair")), 1440.0)

    # B4: line 33 F for every rate, line 32 exit loop without break, line 40 F, line 44 T
    def test_b4_other_category_minimum_charge(self):
        self.assertEqual(calculate_insurance_cost(make_asset(100, "Furniture")), 10.0)


if __name__ == "__main__":
    unittest.main()