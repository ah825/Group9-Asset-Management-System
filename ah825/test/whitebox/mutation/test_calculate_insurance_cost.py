# White-box testing: Mutation Testing
# Tool: unittest (tests), Pynguin MUTATION_ANALYSIS (Lab 9 command, results in evidence/calculate_insurance_cost)
# Each test kills one mutant: a small change to insurance.py, named in the comment above the test.
# Operators (Lecture 9): ROR = relational operator replacement, COR = conditional operator replacement,
# AOR = arithmetic operator replacement, SVR = scalar value replacement.
# Expected result: every test passes on the real code and fails on its mutant. Actual result: all passed.
# Equivalent mutants (cannot be killed):
#   "break" -> "continue" (line 35): the categories are all different, so once one matches
#   no later one can match, and the rate stays the same.
#   ROR "cost < MINIMUM_CHARGE" -> "cost <= MINIMUM_CHARGE" (line 44): when the cost is exactly 10.00
#   it is set to 10.00, so the result is the same.

import unittest

from src.insurance import calculate_insurance_cost


def make_asset(value, category="Electronics", status="Available"):
    return {"asset_id": 1, "name": "Laptop", "category": category,
            "value": value, "status": status, "location": "Office"}


class TestCalculateInsuranceCostMutation(unittest.TestCase):

    # M1: kills SVR on the Electronics rate (0.05 -> any other number) on line 4
    def test_m1_electronics_rate(self):
        self.assertEqual(calculate_insurance_cost(make_asset(1000)), 50.0)

    # M2: kills SVR on the Vehicles rate (0.08 -> any other number) on line 4
    def test_m2_vehicles_rate(self):
        self.assertEqual(calculate_insurance_cost(make_asset(1000, "Vehicles")), 80.0)

    # M3: kills SVR on the Property rate (0.01 -> any other number) on line 4
    def test_m3_property_rate(self):
        self.assertEqual(calculate_insurance_cost(make_asset(10000, "Property")), 100.0)

    # M4: kills SVR on DEFAULT_RATE (0.03 -> any other number) on line 6
    def test_m4_default_rate(self):
        self.assertEqual(calculate_insurance_cost(make_asset(1000, "Furniture")), 30.0)

    # M5: kills SVR on REPAIR_DISCOUNT (0.10 -> any other number) on line 8
    def test_m5_repair_discount(self):
        self.assertEqual(calculate_insurance_cost(make_asset(1000, "Electronics", "In Repair")), 45.0)

    # M6: kills SVR on MINIMUM_CHARGE (10.0 -> any other number) on line 10
    def test_m6_minimum_charge(self):
        self.assertEqual(calculate_insurance_cost(make_asset(50)), 10.0)

    # M7: kills removing ".lower()" in clean (line 15)
    def test_m7_capitals_ignored(self):
        self.assertEqual(calculate_insurance_cost(make_asset(1000, "ELECTRONICS")), 50.0)

    # M8: kills "''.join(text.split())" -> "text" in clean (line 15)
    def test_m8_spaces_ignored(self):
        self.assertEqual(calculate_insurance_cost(make_asset(1000, " Vehicles ")), 80.0)

    # M9: kills "if not valid" -> "if valid" on line 21 (valid assets would be rejected)
    def test_m9_valid_asset_accepted(self):
        self.assertEqual(calculate_insurance_cost(make_asset(500, "Vehicles")), 40.0)

    # M10: kills "return False" -> "return None" on line 22
    def test_m10_invalid_returns_false(self):
        self.assertIs(calculate_insurance_cost({"asset_id": 1}), False)

    # M11: kills ROR "status == 'retired'" -> "status != 'retired'" on line 27
    def test_m11_active_asset_charged(self):
        self.assertEqual(calculate_insurance_cost(make_asset(2000)), 100.0)

    # M12: kills "return 0.0" -> "return False" (or any other value) on line 28
    def test_m12_retired_returns_zero(self):
        result = calculate_insurance_cost(make_asset(1000, "Electronics", "Retired"))
        self.assertIsNot(result, False)
        self.assertEqual(result, 0.0)

    # M13: kills ROR "==" -> "!=" in the category match on line 33 (the wrong rate would be used)
    def test_m13_matching_category_rate(self):
        self.assertEqual(calculate_insurance_cost(make_asset(20000, "Property")), 200.0)

    # M14: kills deleting "rate = category_rate" on line 34 (the default rate would always be used)
    def test_m14_category_rate_used(self):
        self.assertEqual(calculate_insurance_cost(make_asset(2000, "Vehicles")), 160.0)

    # M15: kills AOR "value * rate" -> "value / rate" on line 37
    def test_m15_value_times_rate(self):
        self.assertEqual(calculate_insurance_cost(make_asset(3000)), 150.0)

    # M16: kills ROR "status == 'inrepair'" -> "status != 'inrepair'" on line 40
    def test_m16_no_discount_when_not_in_repair(self):
        self.assertEqual(calculate_insurance_cost(make_asset(4000, "Electronics", "In Use")), 200.0)

    # M17: kills AOR "1 - REPAIR_DISCOUNT" -> "1 + REPAIR_DISCOUNT" on line 41
    def test_m17_discount_lowers_cost(self):
        self.assertEqual(calculate_insurance_cost(make_asset(5000, "Vehicles", "In Repair")), 360.0)

    # M18: kills COR "and" -> "or" on line 44 (every asset worth something would cost 10.00)
    def test_m18_cost_above_minimum_kept(self):
        self.assertEqual(calculate_insurance_cost(make_asset(1000, "Furniture")), 30.0)

    # M19: kills ROR "value > 0" -> "value >= 0" on line 44 (a zero value would cost 10.00)
    def test_m19_zero_value_not_charged(self):
        result = calculate_insurance_cost(make_asset(0))
        self.assertIsNot(result, False)
        self.assertEqual(result, 0.0)

    # M20: kills deleting "cost = MINIMUM_CHARGE" on line 45 (cheap assets would cost under 10.00)
    def test_m20_minimum_applied(self):
        self.assertEqual(calculate_insurance_cost(make_asset(100, "Property")), 10.0)

    # M21: kills SVR "round(cost, 2)" -> "round(cost, 1)" on line 47
    def test_m21_two_decimal_places(self):
        self.assertEqual(calculate_insurance_cost(make_asset(201)), 10.05)

    # M22: kills removing "round(...)" on line 47 (333.33 x 0.05 = 16.6665 before rounding)
    def test_m22_rounded(self):
        self.assertEqual(calculate_insurance_cost(make_asset(333.33)), 16.67)


if __name__ == "__main__":
    unittest.main()