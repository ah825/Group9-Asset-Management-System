import unittest
from copy import deepcopy
from src.category_values import calculate_category_values


class TestCalculateCategoryValuesBlackbox(unittest.TestCase):

    def check_values(self, categories, values, expected):

        assets = [
            {"category": category, "value": value}
            for category, value in zip(categories, values)
        ]

        original = deepcopy(assets)

        self.assertEqual(
            calculate_category_values(assets),
            expected
        )

        self.assertEqual(assets, original)



    #TC1, invalid inventory input
    def test_invalid_input_type(self):
        self.assertIsNone(calculate_category_values("invalid"))

    #TC2, empty inventory
    def test_empty_inventory(self):
        self.assertEqual(calculate_category_values([]), {})

    #TC3, asset is not dictionary
    def test_not_a_dictionary(self):
        self.assertIsNone(calculate_category_values([100]))

    #TC4, missing category field
    def test_missing_category(self):
        self.assertIsNone(
            calculate_category_values([{"value": 100}])
        )

    #TC5, missing value field
    def test_missing_value(self):
        self.assertIsNone(
            calculate_category_values([{"category": "Electronics"}])
        )

    #TC6, invalid category type
    def test_invalid_category_type(self):
        self.check_values([100], [100], None)

    #TC7, empty category
    def test_empty_category(self):
        self.check_values([""], [100], None)

    #TC8, whitespace only category
    def test_whitespace_category(self):
        self.check_values(["   "], [100], None)

    #TC9, negative asset value
    def test_negative_value(self):
        self.check_values(["Electronics"], [-100], None)

    #TC10, invalid value type
    def test_invalid_value_type(self):
        self.check_values(["Electronics"], ["100"], None)

    #TC11, boolean values cant be accepted as integers.
    def test_boolean_value(self):
        self.check_values(["Electronics"], [True], None)

    #TC12, infinite values cant affect financial calculations.
    def test_infinite_value(self):
        self.check_values(["Electronics"], [float("inf")], None)

    #TC13, undefined numerical values.
    def test_nan_value(self):
        self.check_values(["Electronics"], [float("nan")], None)

    #TC14, single asset with positive integer value
    def test_single_integer_asset(self):
        self.check_values(
            ["Electronics"],
            [100],
            {
                "electronics": {"total": 100.0, "average": 100.0}
            }
        )

    #TC15 single asset with positive float value
    def test_single_float_asset(self):
        self.check_values(
            ["Electronics"],
            [100.55],
            {
                "electronics": {"total": 100.55, "average": 100.55}
            }
        )

    #TC16, single asset with zero value
    def test_single_zero_asset(self):
        self.check_values(
            ["Electronics"],
            [0],
            {
                "electronics": {"total": 0.0, "average": 0.0}
            }
        )

    #TC17, multiple integer values within one category
    def test_integer_same_category(self):
        self.check_values(
            ["Electronics", "Electronics"],
            [100, 200],
            {
                "electronics": {"total": 300.0, "average": 150.0}
            }
        )

    #TC18, integer values across distinct categories
    def test_integer_distinct_categories(self):
        self.check_values(
            ["Electronics", "Furniture"],
            [100, 200],
            {
                "electronics": {"total": 100.0, "average": 100.0},
                "furniture": {"total": 200.0, "average": 200.0}
            }
        )

    #TC19, repeated categories must accumulate independently.
    def test_integer_repeated_categories(self):
        self.check_values(
            ["Electronics", "Furniture", "Electronics"],
            [100, 200, 300],
            {
                "electronics": {"total": 400.0, "average": 200.0},
                "furniture": {"total": 200.0, "average": 200.0}
            }
        )

    #TC20, category capitalisation must not affect grouping.
    def test_integer_mixed_capitalisation(self):
        self.check_values(
            ["Electronics", "ELECTRONICS", "electronics"],
            [100, 200, 300],
            {
                "electronics": {"total": 600.0, "average": 200.0}
            }
        )

    #TC21, surrounding whitespace cant affect grouping.
    def test_integer_category_whitespace(self):
        self.check_values(
            [" Electronics", "Electronics "],
            [100, 200],
            {
                "electronics": {"total": 300.0, "average": 150.0}
            }
        )

    #TC22, float values within one category
    def test_float_same_category(self):
        self.check_values(
            ["Electronics", "Electronics"],
            [100.25, 200.75],
            {
                "electronics": {"total": 301.0, "average": 150.5}
            }
        )

    #TC23, float values across distinct categories
    def test_float_distinct_categories(self):
        self.check_values(
            ["Electronics", "Furniture"],
            [100.25, 200.75],
            {
                "electronics": {"total": 100.25, "average": 100.25},
                "furniture": {"total": 200.75, "average": 200.75}
            }
        )

    #TC24, verify independent calculations and decimal rounding.
    def test_float_repeated_categories(self):
        self.check_values(
            ["Electronics", "Furniture", "Electronics", "Electronics"],
            [100.11, 200.75, 300.22, 100.33],
            {
                "electronics": {"total": 500.66, "average": 166.89},
                "furniture": {"total": 200.75, "average": 200.75}
            }
        )

    #TC25, float values with mixed category capitalisation
    def test_float_mixed_capitalisation(self):
        self.check_values(
            ["Electronics", "electronics"],
            [100.25, 200.75],
            {
                "electronics": {"total": 301.0, "average": 150.5}
            }
        )

    #TC26, float values with surrounding category whitespace
    def test_float_category_whitespace(self):
        self.check_values(
            [" Electronics", "Electronics "],
            [100.25, 200.75],
            {
                "electronics": {"total": 301.0, "average": 150.5}
            }
        )

    #TC27, multiple zero-value assets within one category
    def test_zero_same_category(self):
        self.check_values(
            ["Electronics", "Electronics"],
            [0, 0],
            {
                "electronics": {"total": 0.0, "average": 0.0}
            }
        )

    #TC28, zero-value assets across distinct categories
    def test_zero_distinct_categories(self):
        self.check_values(
            ["Electronics", "Furniture"],
            [0, 0],
            {
                "electronics": {"total": 0.0, "average": 0.0},
                "furniture": {"total": 0.0, "average": 0.0}
            }
        )

    #TC29, zero-value assets across repeated categories
    def test_zero_repeated_categories(self):
        self.check_values(
            ["Electronics", "Furniture", "Electronics"],
            [0, 0, 0],
            {
                "electronics": {"total": 0.0, "average": 0.0},
                "furniture": {"total": 0.0, "average": 0.0}
            }
        )

    #TC30, zero values with mixed category capitalisation
    def test_zero_mixed_capitalisation(self):
        self.check_values(
            ["Electronics", "electronics"],
            [0, 0],
            {
                "electronics": {"total": 0.0, "average": 0.0}
            }
        )

    #TC31, zero values with surrounding category whitespace
    def test_zero_category_whitespace(self):
        self.check_values(
            [" Electronics", "Electronics "],
            [0, 0],
            {
                "electronics": {"total": 0.0, "average": 0.0}
            }
        )