# White-box testing: Concolic Testing
# Tool: unittest
# Start from one concrete input, record its path condition (PC), then negate one
# condition at a time (last first) and pick a new input that satisfies the new PC.
# Symbols: a = asset, v = its value, k = cleaned category, s = cleaned status, c = cost before the minimum check
# Expected result is given by each test's assert. Actual result: all tests passed.

import unittest

from src.insurance import calculate_insurance_cost


def make_asset(value, category="Vehicles", status="In Use"):
    return {"asset_id": 1, "name": "Van", "category": category,
            "value": value, "status": status, "location": "Garage"}


class TestCalculateInsuranceCostConcolic(unittest.TestCase):

    # Run 1 (initial concrete input): v = 20000, k = "vehicles", s = "inuse"
    # PC: valid(a) ∧ s ≠ "retired" ∧ k ≠ "electronics" ∧ k = "vehicles" ∧ s ≠ "inrepair"
    #     ∧ ¬(v > 0 ∧ c < 10) -> 1600.0
    def test_run1_initial_vehicle(self):
        self.assertEqual(calculate_insurance_cost(make_asset(20000)), 1600.0)

    # Run 2: negate ¬(v > 0 ∧ c < 10) -> v = 100, so c = 8.0 -> 10.0
    def test_run2_below_minimum(self):
        self.assertEqual(calculate_insurance_cost(make_asset(100)), 10.0)

    # Run 3: keep c < 10 but make v > 0 False -> v = 0 -> 0.0
    def test_run3_zero_value(self):
        result = calculate_insurance_cost(make_asset(0))
        self.assertIsNot(result, False)
        self.assertEqual(result, 0.0)

    # Run 4: negate s ≠ "inrepair" -> s = "inrepair" -> 20000 x 8% x 90% = 1440.0
    def test_run4_in_repair(self):
        self.assertEqual(calculate_insurance_cost(make_asset(20000, status="In Repair")), 1440.0)

    # Run 5: negate k = "vehicles" -> k ≠ "vehicles" ∧ k = "property" -> 200.0
    def test_run5_property(self):
        self.assertEqual(calculate_insurance_cost(make_asset(20000, "Property")), 200.0)

    # Run 6: negate k = "property" -> no category matches, default rate -> 600.0
    def test_run6_other_category(self):
        self.assertEqual(calculate_insurance_cost(make_asset(20000, "Furniture")), 600.0)

    # Run 7: negate k ≠ "electronics" -> k = "electronics" -> 1000.0
    def test_run7_electronics(self):
        self.assertEqual(calculate_insurance_cost(make_asset(20000, "Electronics")), 1000.0)

    # Run 8: negate s ≠ "retired" -> s = "retired" -> 0.0
    def test_run8_retired(self):
        result = calculate_insurance_cost(make_asset(20000, status="Retired"))
        self.assertIsNot(result, False)
        self.assertEqual(result, 0.0)

    # Run 9: negate valid(a) -> v = -20000 -> False
    def test_run9_invalid(self):
        self.assertIs(calculate_insurance_cost(make_asset(-20000)), False)


if __name__ == "__main__":
    unittest.main()