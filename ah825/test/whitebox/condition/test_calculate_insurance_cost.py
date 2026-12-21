# White-box testing: Condition Testing
# Tool: unittest
# Each condition in calculate_insurance_cost is made True and False at least once.
# C1: not valid                                  (line 21)
# C2: status == 'retired'                        (line 27)
# C3: for loop has another rate                  (line 32)
# C4: clean(category) == clean(asset category)   (line 33)
# C5: status == 'inrepair'                       (line 40)
# C6: asset['value'] > 0                         (line 44)
# C7: cost < MINIMUM_CHARGE                      (line 44)
# Expected result is given by each test's assert. Actual result: all tests passed.

import unittest

from src.insurance import calculate_insurance_cost


def make_asset(value, category="Electronics", status="Available"):
    return {"asset_id": 1, "name": "Laptop", "category": category,
            "value": value, "status": status, "location": "Office"}


class TestCalculateInsuranceCostCondition(unittest.TestCase):

    # C1 -> True (not a dictionary)
    def test_c1_not_dict_true(self):
        self.assertIs(calculate_insurance_cost(None), False)

    # C1 -> True (negative value)
    def test_c1_negative_true(self):
        self.assertIs(calculate_insurance_cost(make_asset(-1)), False)

    # C1 -> False, C2 -> False, C4 -> True on the first rate, C5 -> False, C6 -> True, C7 -> False
    def test_c1_c2_c5_c7_false(self):
        self.assertEqual(calculate_insurance_cost(make_asset(1000)), 50.0)

    # C2 -> True (retired)
    def test_c2_retired_true(self):
        result = calculate_insurance_cost(make_asset(1000, "Electronics", "Retired"))
        self.assertIsNot(result, False)
        self.assertEqual(result, 0.0)

    # C4 -> False, False, then True (third rate matches)
    def test_c4_false_then_true(self):
        self.assertEqual(calculate_insurance_cost(make_asset(10000, "Property")), 100.0)

    # C4 -> always False, C3 -> False (loop runs out of rates, default rate used)
    def test_c3_false_default_rate(self):
        self.assertEqual(calculate_insurance_cost(make_asset(1000, "Furniture")), 30.0)

    # C5 -> True (in repair)
    def test_c5_in_repair_true(self):
        self.assertEqual(calculate_insurance_cost(make_asset(1000, "Vehicles", "In Repair")), 72.0)

    # C6 -> False (value is zero)
    def test_c6_zero_value_false(self):
        result = calculate_insurance_cost(make_asset(0))
        self.assertIsNot(result, False)
        self.assertEqual(result, 0.0)

    # C6 -> True, C7 -> True (cost 2.50 is below the minimum)
    def test_c7_below_minimum_true(self):
        self.assertEqual(calculate_insurance_cost(make_asset(50)), 10.0)


if __name__ == "__main__":
    unittest.main()