import unittest
from copy import deepcopy
from src.location_values import calculate_location_values


class TestCalculateLocationValuesBlackbox(unittest.TestCase):

    def check_values(self, locations, values, expected):

        assets = [
            {"location": location, "value": value}
            for location, value in zip(locations, values)
        ]

        original = deepcopy(assets)

        self.assertEqual(
            calculate_location_values(assets),
            expected
        )

        self.assertEqual(assets, original)



    #TC1, invalid inventory input
    def test_invalid_input_type(self):
        self.assertIsNone(calculate_location_values("invalid"))

    #TC2, empty inventory
    def test_empty_inventory(self):
        self.assertEqual(calculate_location_values([]), {})

    #TC3, asset is not dictionary
    def test_not_a_dictionary(self):
        self.assertIsNone(calculate_location_values([100]))

    #TC4, missing location field
    def test_missing_location(self):
        self.assertIsNone(
            calculate_location_values([{"value": 100}])
        )

    #TC5, missing value field
    def test_missing_value(self):
        self.assertIsNone(
            calculate_location_values([{"location": "Office A"}])
        )

    #TC6, invalid location type
    def test_invalid_location_type(self):
        self.check_values([100], [100], None)

    #TC7, empty location
    def test_empty_location(self):
        self.check_values([""], [100], None)

    #TC8, whitespace only location
    def test_whitespace_location(self):
        self.check_values(["   "], [100], None)

    #TC9, negative asset value
    def test_negative_value(self):
        self.check_values(["Office A"], [-100], None)

    #TC10, invalid value type
    def test_invalid_value_type(self):
        self.check_values(["Office A"], ["100"], None)

    #TC11, boolean values cant be accepted as integers.
    def test_boolean_value(self):
        self.check_values(["Office A"], [True], None)

    #TC12, infinite values cant affect financial calculations.
    def test_infinite_value(self):
        self.check_values(["Office A"], [float("inf")], None)

    #TC13, undefined numerical values.
    def test_nan_value(self):
        self.check_values(["Office A"], [float("nan")], None)

    #TC14, single asset with positive integer value
    def test_single_integer_asset(self):
        self.check_values(
            ["Office A"],
            [100],
            {
                "office a": 100.0
            }
        )

    #TC15 single asset with positive float value
    def test_single_float_asset(self):
        self.check_values(
            ["Office A"],
            [100.55],
            {
                "office a": 100.55
            }
        )

    #TC16, single asset with zero value
    def test_single_zero_asset(self):
        self.check_values(
            ["Office A"],
            [0],
            {
                "office a": 0.0
            }
        )

    #TC17, multiple integer values within one location
    def test_integer_same_location(self):
        self.check_values(
            ["Office A", "Office A"],
            [100, 200],
            {
                "office a": 300.0
            }
        )

    #TC18, integer values across distinct locations
    def test_integer_distinct_locations(self):
        self.check_values(
            ["Office A", "Office B"],
            [100, 200],
            {
                "office a": 100.0,
                "office b": 200.0
            }
        )

    #TC19, repeated locations must accumulate independently.
    def test_integer_repeated_locations(self):
        self.check_values(
            ["Office A", "Office B", "Office A"],
            [100, 200, 300],
            {
                "office a": 400.0,
                "office b": 200.0
            }
        )

    #TC20, location capitalisation must not affect grouping.
    def test_integer_mixed_capitalisation(self):
        self.check_values(
            ["Office A", "OFFICE A", "office a"],
            [100, 200, 300],
            {
                "office a": 600.0
            }
        )

    #TC21, surrounding whitespace cant affect grouping.
    def test_integer_location_whitespace(self):
        self.check_values(
            [" Office A", "Office A "],
            [100, 200],
            {
                "office a": 300.0
            }
        )

    #TC22, float values within one location
    def test_float_same_location(self):
        self.check_values(
            ["Office A", "Office A"],
            [100.25, 200.75],
            {
                "office a": 301.0
            }
        )

    #TC23, float values across distinct locations
    def test_float_distinct_locations(self):
        self.check_values(
            ["Office A", "Office B"],
            [100.25, 200.75],
            {
                "office a": 100.25,
                "office b": 200.75
            }
        )

    #TC24, verify independent location totals and decimal rounding
    def test_float_repeated_locations(self):
        self.check_values(
            ["Office A", "Office B", "Office A", "Office A"],
            [100.111, 200.75, 300.222, 100.333],
            {
                "office a": 500.67,
                "office b": 200.75
            }
        )

    #TC25, float values with mixed location capitalisation
    def test_float_mixed_capitalisation(self):
        self.check_values(
            ["Office A", "office a"],
            [100.25, 200.75],
            {
                "office a": 301.0
            }
        )

    #TC26, float values with surrounding location whitespace
    def test_float_location_whitespace(self):
        self.check_values(
            [" Office A", "Office A "],
            [100.25, 200.75],
            {
                "office a": 301.0
            }
        )

    #TC27, multiple zero-value assets within one location
    def test_zero_same_location(self):
        self.check_values(
            ["Office A", "Office A"],
            [0, 0],
            {
                "office a": 0.0
            }
        )

    #TC28, zero-value assets across distinct locations
    def test_zero_distinct_locations(self):
        self.check_values(
            ["Office A", "Office B"],
            [0, 0],
            {
                "office a": 0.0,
                "office b": 0.0
            }
        )

    #TC29, zero-value assets across repeated locations
    def test_zero_repeated_locations(self):
        self.check_values(
            ["Office A", "Office B", "Office A"],
            [0, 0, 0],
            {
                "office a": 0.0,
                "office b": 0.0
            }
        )

    #TC30, zero values with mixed location capitalisation
    def test_zero_mixed_capitalisation(self):
        self.check_values(
            ["Office A", "office a"],
            [0, 0],
            {
                "office a": 0.0
            }
        )

    #TC31, zero values with surrounding location whitespace
    def test_zero_location_whitespace(self):
        self.check_values(
            [" Office A", "Office A "],
            [0, 0],
            {
                "office a": 0.0
            }
        )