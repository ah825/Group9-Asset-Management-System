# White-box testing: Statement Testing
# Tool: unittest, coverage.py (statement coverage)
# Smallest set of tests that runs every statement in calculate_insurance_cost at least once.
# Line numbers refer to src/insurance.py. Lines 1-10, 13 and 18 run when the module is imported.
# Expected result is given by each test's assert. Actual result: all tests passed.

import unittest

from src.insurance import calculate_insurance_cost


def make_asset(value, category="Electronics", status="Available"):
    return {"asset_id": 1, "name": "Laptop", "category": category,
            "value": value, "status": status, "location": "Office"}


class TestCalculateInsuranceCostStatement(unittest.TestCase):

    # S1: covers lines 20-22 (invalid asset)
    def test_s1_invalid_asset(self):
        self.assertIs(calculate_insurance_cost(make_asset(None)), False)

    # S2: covers lines 15, 24, 27-28 (retired asset)
    def test_s2_retired(self):
        result = calculate_insurance_cost(make_asset(1000, "Electronics", "Retired"))
        self.assertIsNot(result, False)
        self.assertEqual(result, 0.0)

    # S3: covers lines 31-35, 37, 40-41, 44-45, 47 (in repair, cost 4.50 raised to the minimum)
    def test_s3_in_repair_minimum_charge(self):
        self.assertEqual(calculate_insurance_cost(make_asset(100, "Electronics", "In Repair")), 10.0)


if __name__ == "__main__":
    unittest.main()