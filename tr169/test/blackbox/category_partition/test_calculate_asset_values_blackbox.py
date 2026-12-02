import unittest
from src.values import calculate_asset_values


class TestCalculateAssetValuesBlackbox(unittest.TestCase):

    #TC1, invalid input type
    def test_invalid_input_type(self):
        self.assertIsNone(calculate_asset_values("invalid"))

    #TC2, empty list
    def test_empty_list(self):
        self.assertEqual(calculate_asset_values([]), (0.0, 0.0))

    #TC3, not a dict
    def test_not_a_dictionary(self):
        self.assertIsNone(calculate_asset_values([100]))

    #TC4, missing value
    def test_missing_value_field(self):
        self.assertIsNone(
            calculate_asset_values([{"name": "Laptop"}])
        )

    #TC5, invalid value type
    def test_invalid_value_type(self):
        self.assertIsNone(
            calculate_asset_values([{"value": "100"}])
        )

    #TC6, negative value
    def test_negative_value(self):
        self.assertIsNone(
            calculate_asset_values([{"value": -100}])
        )

    #TC7, infinite value
    def test_infinite_value(self):
        self.assertIsNone(
            calculate_asset_values([{"value": float("inf")}])
        )

    #TC8, nan value
    def test_nan_value(self):
        self.assertIsNone(
            calculate_asset_values([{"value": float("nan")}])
        )

    #TC9, single valid int
    def test_single_positive_integer(self):
        assets = [{"value": 100}]
        self.assertEqual(
            calculate_asset_values(assets), (100.0, 100.0)
        )

    #TC10, single zero int
    def test_single_zero_integer(self):
        assets = [{"value": 0}]
        self.assertEqual(
            calculate_asset_values(assets), (0.0, 0.0)
        )

    #TC11, single positive float
    def test_single_positive_float(self):
        assets = [{"value": 150.50}]
        self.assertEqual(
            calculate_asset_values(assets), (150.50, 150.50)
        )

    #TC12, single zero float
    def test_single_zero_float(self):
        assets = [{"value": 0.0}]
        self.assertEqual(
            calculate_asset_values(assets), (0.0, 0.0)
        )

    #TC13, multiple valid ints
    def test_multiple_positive_integers(self):
        assets = [
            {"value": 100},
            {"value": 200},
            {"value": 300}
        ]
        self.assertEqual(
            calculate_asset_values(assets), (600.0, 200.0)
        )

    #TC14, multiple zero ints
    def test_multiple_zero_integers(self):
        assets = [{"value": 0}, {"value": 0}]
        self.assertEqual(
            calculate_asset_values(assets), (0.0, 0.0)
        )

    #TC15, multiple valid floats
    def test_multiple_positive_floats(self):
        assets = [{"value": 100.25}, {"value": 200.50}]
        self.assertEqual(
            calculate_asset_values(assets), (300.75, 150.375)
        )

    #TC16, multiple zero floats
    def test_multiple_zero_floats(self):
        assets = [{"value": 0.0}, {"value": 0.0}]
        self.assertEqual(
            calculate_asset_values(assets), (0.0, 0.0)
        )