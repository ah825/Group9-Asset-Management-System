# White-box testing: Loop Testing (simple loop with break)
# Tool: unittest
# Tests "for category, category_rate in CATEGORY_RATES" (line 32). The list has n = 3 rates.
# The loop stops at the matching category, so the number of passes is set by which one matches:
# Electronics = 1 pass, Vehicles = 2, Property = 3.
# 0 passes uses an empty list (CATEGORY_RATES patched), so the default rate is used.
# m < n and n - 1 are both 2 passes here, because n is only 3.
# n + 1 passes cannot happen: the loop can only run over the 3 rates in the list,
# L5 shows that after n passes with no match the loop ends and the default rate is used.
# Expected result is given by each test's assert. Actual result: all tests passed.

import unittest
from unittest.mock import patch

from src.insurance import calculate_insurance_cost


def make_asset(value, category="Electronics", status="Available"):
    return {"asset_id": 1, "name": "Laptop", "category": category,
            "value": value, "status": status, "location": "Office"}


class TestCalculateInsuranceCostLoop(unittest.TestCase):

    # L1: Skip the loop entirely (0 passes) -> default 3% rate
    def test_l1_zero_passes(self):
        with patch("src.insurance.CATEGORY_RATES", []):
            self.assertEqual(calculate_insurance_cost(make_asset(1000)), 30.0)

    # L2: One pass through the loop (matches Electronics)
    def test_l2_one_pass(self):
        self.assertEqual(calculate_insurance_cost(make_asset(1000, "electronics")), 50.0)

    # L3: Two passes, also m < n and n - 1 (matches Vehicles, asset in repair)
    def test_l3_two_passes(self):
        self.assertEqual(calculate_insurance_cost(make_asset(1000, "vehicles", "In Repair")), 72.0)

    # L4: n passes (3 passes, matches Property, cost 5.00 raised to the minimum charge)
    def test_l4_n_passes(self):
        self.assertEqual(calculate_insurance_cost(make_asset(500, "property")), 10.0)

    # L5: n passes with no match -> loop ends, default 3% rate
    def test_l5_n_passes_no_match(self):
        self.assertEqual(calculate_insurance_cost(make_asset(1000, "Furniture")), 30.0)

    # L6: loop never reached, asset is invalid (returns before line 32)
    def test_l6_not_reached_invalid(self):
        self.assertIs(calculate_insurance_cost(make_asset("1000")), False)

    # L7: loop never reached, asset is retired (returns before line 32)
    def test_l7_not_reached_retired(self):
        result = calculate_insurance_cost(make_asset(1000, "Electronics", "Retired"))
        self.assertIsNot(result, False)
        self.assertEqual(result, 0.0)


if __name__ == "__main__":
    unittest.main()