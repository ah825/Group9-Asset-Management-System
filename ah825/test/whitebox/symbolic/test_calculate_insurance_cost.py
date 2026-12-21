# White-box testing: Symbolic Execution
# Tool: unittest
# One test per path in the symbolic tree. Each comment gives the path condition (PC).
# Symbols: a = asset, v = its value, k = cleaned category, s = cleaned status, r = rate,
# c = cost before the minimum check, low = (v > 0 ∧ c < 10)
# The loop always runs over the same 3 rates, so it is unrolled fully (k picks one of 4 rates).
#
# Symbolic tree:
# valid(a)?
# ├── F: return False                                       (P1)
# └── T: s = "retired"?
#     ├── T: return 0.0                                     (P2)
#     └── F: k = "electronics" (r = 0.05) / "vehicles" (r = 0.08) / "property" (r = 0.01) / other (r = 0.03)
#            └── for each r: s = "inrepair"?  (c = v x r, or v x r x 0.9 in repair)
#                ├── F: low? ── F: round(c, 2)  /  T: 10.0
#                └── T: low? ── F: round(c, 2)  /  T: 10.0
# 4 rates x 2 statuses x 2 minimum outcomes = 16 paths (P3 - P18)
# Expected result is given by each test's assert. Actual result: all tests passed.

import unittest

from src.insurance import calculate_insurance_cost


def make_asset(value, category, status="Available"):
    return {"asset_id": 1, "name": "Item", "category": category,
            "value": value, "status": status, "location": "Office"}


class TestCalculateInsuranceCostSymbolic(unittest.TestCase):

    # P1: ¬valid(a) -> False
    def test_p1_invalid(self):
        self.assertIs(calculate_insurance_cost(make_asset(-1, "Electronics")), False)

    # P2: valid(a) ∧ s = "retired" -> 0.0
    def test_p2_retired(self):
        result = calculate_insurance_cost(make_asset(1000, "Electronics", "Retired"))
        self.assertIsNot(result, False)
        self.assertEqual(result, 0.0)

    # P3: k = "electronics" ∧ s ≠ "inrepair" ∧ ¬low -> v x 0.05
    def test_p3_electronics(self):
        self.assertEqual(calculate_insurance_cost(make_asset(1000, "Electronics")), 50.0)

    # P4: k = "electronics" ∧ s ≠ "inrepair" ∧ low -> 10.0
    def test_p4_electronics_minimum(self):
        self.assertEqual(calculate_insurance_cost(make_asset(100, "Electronics")), 10.0)

    # P5: k = "electronics" ∧ s = "inrepair" ∧ ¬low -> v x 0.05 x 0.9
    def test_p5_electronics_repair(self):
        self.assertEqual(calculate_insurance_cost(make_asset(1000, "Electronics", "In Repair")), 45.0)

    # P6: k = "electronics" ∧ s = "inrepair" ∧ low -> 10.0
    def test_p6_electronics_repair_minimum(self):
        self.assertEqual(calculate_insurance_cost(make_asset(100, "Electronics", "In Repair")), 10.0)

    # P7: k ≠ "electronics" ∧ k = "vehicles" ∧ s ≠ "inrepair" ∧ ¬low -> v x 0.08
    def test_p7_vehicles(self):
        self.assertEqual(calculate_insurance_cost(make_asset(1000, "Vehicles")), 80.0)

    # P8: k = "vehicles" ∧ s ≠ "inrepair" ∧ low -> 10.0
    def test_p8_vehicles_minimum(self):
        self.assertEqual(calculate_insurance_cost(make_asset(100, "Vehicles")), 10.0)

    # P9: k = "vehicles" ∧ s = "inrepair" ∧ ¬low -> v x 0.08 x 0.9
    def test_p9_vehicles_repair(self):
        self.assertEqual(calculate_insurance_cost(make_asset(1000, "Vehicles", "In Repair")), 72.0)

    # P10: k = "vehicles" ∧ s = "inrepair" ∧ low -> 10.0
    def test_p10_vehicles_repair_minimum(self):
        self.assertEqual(calculate_insurance_cost(make_asset(100, "Vehicles", "In Repair")), 10.0)

    # P11: k ∉ {electronics, vehicles} ∧ k = "property" ∧ s ≠ "inrepair" ∧ ¬low -> v x 0.01
    def test_p11_property(self):
        self.assertEqual(calculate_insurance_cost(make_asset(10000, "Property")), 100.0)

    # P12: k = "property" ∧ s ≠ "inrepair" ∧ low -> 10.0
    def test_p12_property_minimum(self):
        self.assertEqual(calculate_insurance_cost(make_asset(500, "Property")), 10.0)

    # P13: k = "property" ∧ s = "inrepair" ∧ ¬low -> v x 0.01 x 0.9
    def test_p13_property_repair(self):
        self.assertEqual(calculate_insurance_cost(make_asset(10000, "Property", "In Repair")), 90.0)

    # P14: k = "property" ∧ s = "inrepair" ∧ low -> 10.0
    def test_p14_property_repair_minimum(self):
        self.assertEqual(calculate_insurance_cost(make_asset(500, "Property", "In Repair")), 10.0)

    # P15: k matches no rate (default 0.03) ∧ s ≠ "inrepair" ∧ ¬low -> v x 0.03
    def test_p15_other(self):
        self.assertEqual(calculate_insurance_cost(make_asset(1000, "Furniture")), 30.0)

    # P16: k matches no rate ∧ s ≠ "inrepair" ∧ low -> 10.0
    def test_p16_other_minimum(self):
        self.assertEqual(calculate_insurance_cost(make_asset(100, "Furniture")), 10.0)

    # P17: k matches no rate ∧ s = "inrepair" ∧ ¬low -> v x 0.03 x 0.9
    def test_p17_other_repair(self):
        self.assertEqual(calculate_insurance_cost(make_asset(1000, "Furniture", "In Repair")), 27.0)

    # P18: k matches no rate ∧ s = "inrepair" ∧ low -> 10.0
    def test_p18_other_repair_minimum(self):
        self.assertEqual(calculate_insurance_cost(make_asset(100, "Furniture", "In Repair")), 10.0)


if __name__ == "__main__":
    unittest.main()