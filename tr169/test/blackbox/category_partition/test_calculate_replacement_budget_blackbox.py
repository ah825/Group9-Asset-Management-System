import unittest
from copy import deepcopy
from src.replacement_budget import calculate_replacement_budget


class TestCalculateReplacementBudgetBlackbox(unittest.TestCase):

    def setUp(self):
        self.assets = [
            {"asset_id": 1, "value": 100},
            {"asset_id": 2, "value": 200},
            {"asset_id": 3, "value": 500}
        ]

    #helper to verify budget calculations and inventory preservation
    def check_budget(self, assets, ids, percentage,
                     count, base, contingency, total):

        original_assets = deepcopy(assets)
        original_ids = deepcopy(ids)

        expected = {
            "replacement_count": count,
            "base_cost": base,
            "contingency_cost": contingency,
            "total_budget": total
        }

        self.assertEqual(
            calculate_replacement_budget(assets, ids, percentage),
            expected
        )

        self.assertEqual(assets, original_assets)
        self.assertEqual(ids, original_ids)

    #TC1, inventory is not list
    def test_invalid_inventory_type(self):
        self.assertIsNone(
            calculate_replacement_budget(None, [1], 10)
        )

    #TC2, selected IDs are not list
    def test_invalid_selection_type(self):
        self.assertIsNone(
            calculate_replacement_budget(self.assets, 1, 10)
        )

    #TC3, invalid contingency type
    def test_invalid_contingency_type(self):
        self.assertIsNone(
            calculate_replacement_budget(self.assets, [1], "10")
        )

    #TC4, negative contingency percentage
    def test_negative_contingency(self):
        self.assertIsNone(
            calculate_replacement_budget(self.assets, [1], -1)
        )

    #TC5, contingency exceeds max percent
    def test_excessive_contingency(self):
        self.assertIsNone(
            calculate_replacement_budget(self.assets, [1], 101)
        )

    #TC6, non-finite contingency percent
    def test_non_finite_contingency(self):
        self.assertIsNone(
            calculate_replacement_budget(
                self.assets, [1], float("inf")
            )
        )

    #TC7, empty asset selection
    def test_empty_selection(self):
        self.check_budget(
            self.assets, [], 10, 0, 0.0, 0.0, 0.0
        )

    #TC8, invalid selected ID type
    def test_invalid_selected_id_type(self):
        self.assertIsNone(
            calculate_replacement_budget(self.assets, ["1"], 10)
        )

    #TC9, zero selected ID
    def test_zero_selected_id(self):
        self.assertIsNone(
            calculate_replacement_budget(self.assets, [0], 10)
        )

    #TC10, negative selected ID
    def test_negative_selected_id(self):
        self.assertIsNone(
            calculate_replacement_budget(self.assets, [-1], 10)
        )

    #TC11, duplicate selected IDs
    def test_duplicate_selected_ids(self):
        self.assertIsNone(
            calculate_replacement_budget(self.assets, [1, 1], 10)
        )

    #TC12, empty inventory and empty selection
    def test_empty_inventory(self):
        self.check_budget(
            [], [], 10, 0, 0.0, 0.0, 0.0
        )

    #TC13, asset is not dict
    def test_invalid_asset_type(self):
        self.assertIsNone(
            calculate_replacement_budget([None], [1], 10)
        )

    #TC14, missing asset ID
    def test_missing_asset_id(self):
        self.assertIsNone(
            calculate_replacement_budget(
                [{"value": 100}], [1], 10
            )
        )

    #TC15, missing asset value
    def test_missing_asset_value(self):
        self.assertIsNone(
            calculate_replacement_budget(
                [{"asset_id": 1}], [1], 10
            )
        )

    #TC16, invalid inventory ID type
    def test_invalid_inventory_id_type(self):
        self.assertIsNone(
            calculate_replacement_budget(
                [{"asset_id": "1", "value": 100}], [1], 10
            )
        )

    #TC17, zero inventory ID
    def test_zero_inventory_id(self):
        self.assertIsNone(
            calculate_replacement_budget(
                [{"asset_id": 0, "value": 100}], [1], 10
            )
        )

    #TC18, negative inventory ID
    def test_negative_inventory_id(self):
        self.assertIsNone(
            calculate_replacement_budget(
                [{"asset_id": -1, "value": 100}], [1], 10
            )
        )

    #TC19, duplicate inventory IDs
    def test_duplicate_inventory_ids(self):
        assets = [
            {"asset_id": 1, "value": 100},
            {"asset_id": 1, "value": 200}
        ]

        self.assertIsNone(
            calculate_replacement_budget(assets, [1], 10)
        )

    #TC20, invalid asset value type
    def test_invalid_value_type(self):
        self.assertIsNone(
            calculate_replacement_budget(
                [{"asset_id": 1, "value": "100"}], [1], 10
            )
        )

    #TC21, boolean asset value
    def test_boolean_value(self):
        self.assertIsNone(
            calculate_replacement_budget(
                [{"asset_id": 1, "value": True}], [1], 10
            )
        )

    #TC22, negative asset value
    def test_negative_value(self):
        self.assertIsNone(
            calculate_replacement_budget(
                [{"asset_id": 1, "value": -100}], [1], 10
            )
        )

    #TC23, infinite asset value
    def test_infinite_value(self):
        self.assertIsNone(
            calculate_replacement_budget(
                [{"asset_id": 1, "value": float("inf")}],
                [1], 10
            )
        )

    #TC24, NaN asset value
    def test_nan_value(self):
        self.assertIsNone(
            calculate_replacement_budget(
                [{"asset_id": 1, "value": float("nan")}],
                [1], 10
            )
        )

    #TC25, integer too large for floating-point conversion
    def test_integer_overflow(self):
        self.assertIsNone(
            calculate_replacement_budget(
                [{"asset_id": 1, "value": 10 ** 400}],
                [1], 10
            )
        )

    #TC26, selected ID does not exist
    def test_nonexistent_selected_id(self):
        self.assertIsNone(
            calculate_replacement_budget(self.assets, [99], 10)
        )

    #TC27, finite asset value produces non-finite budget
    def test_non_finite_budget(self):
        self.assertIsNone(
            calculate_replacement_budget(
                [{"asset_id": 1, "value": 1e308}],
                [1], 100
            )
        )

    #TC28, single integer asset zero contingency
    def test_single_integer_zero_contingency(self):
        self.check_budget(
            self.assets, [1], 0, 1, 100.0, 0.0, 100.0
        )

    #TC29, single float asset zero contingency
    def test_single_float_zero_contingency(self):
        assets = [{"asset_id": 1, "value": 100.25}]

        self.check_budget(
            assets, [1], 0, 1, 100.25, 0.0, 100.25
        )

    #TC30, single zero-value asset, zero contingency
    def test_single_zero_zero_contingency(self):
        assets = [{"asset_id": 1, "value": 0}]

        self.check_budget(
            assets, [1], 0, 1, 0.0, 0.0, 0.0
        )

    #TC31, multiple integer assets, zero contingency
    def test_multiple_integer_zero_contingency(self):
        self.check_budget(
            self.assets, [1, 2], 0, 2, 300.0, 0.0, 300.0
        )

    #TC32, multiple float assets, zero contingency
    def test_multiple_float_zero_contingency(self):
        assets = [
            {"asset_id": 1, "value": 100.25},
            {"asset_id": 2, "value": 200.50}
        ]

        self.check_budget(
            assets, [1, 2], 0, 2, 300.75, 0.0, 300.75
        )

    #TC33, multiple zero-value assets, zero contingency
    def test_multiple_zero_zero_contingency(self):
        assets = [
            {"asset_id": 1, "value": 0},
            {"asset_id": 2, "value": 0}
        ]

        self.check_budget(
            assets, [1, 2], 0, 2, 0.0, 0.0, 0.0
        )

    #TC34, single integer asset, positive contingency
    def test_single_integer_positive_contingency(self):
        self.check_budget(
            self.assets, [1], 10, 1, 100.0, 10.0, 110.0
        )

    #TC35, single float asset, positive contingency
    def test_single_float_positive_contingency(self):
        assets = [{"asset_id": 1, "value": 100.26}]

        self.check_budget(
            assets, [1], 10, 1, 100.26, 10.03, 110.29
        )

    #TC36, single zero-value asset, positive contingency
    def test_single_zero_positive_contingency(self):
        assets = [{"asset_id": 1, "value": 0}]

        self.check_budget(
            assets, [1], 10, 1, 0.0, 0.0, 0.0
        )

    #TC37, multiple integer assets, positive contingency
    def test_multiple_integer_positive_contingency(self):
        self.check_budget(
            self.assets, [1, 2], 10, 2, 300.0, 30.0, 330.0
        )

    #TC38, multiple float assets, fractional contingency
    def test_multiple_float_positive_contingency(self):
        assets = [
            {"asset_id": 1, "value": 100.25},
            {"asset_id": 2, "value": 200.50}
        ]

        self.check_budget(
            assets, [1, 2], 12.5, 2, 300.75, 37.59, 338.34
        )

    #TC39, multiple zero-value assets, positive contingency
    def test_multiple_zero_positive_contingency(self):
        assets = [
            {"asset_id": 1, "value": 0},
            {"asset_id": 2, "value": 0}
        ]

        self.check_budget(
            assets, [1, 2], 10, 2, 0.0, 0.0, 0.0
        )

    #TC40, single integer asset, maximum contingency
    def test_single_integer_maximum_contingency(self):
        self.check_budget(
            self.assets, [1], 100, 1, 100.0, 100.0, 200.0
        )

    #TC41, single float asset, maximum contingency
    def test_single_float_maximum_contingency(self):
        assets = [{"asset_id": 1, "value": 100.25}]

        self.check_budget(
            assets, [1], 100, 1, 100.25, 100.25, 200.50
        )

    #TC42, single zero-value asset, maximum contingency
    def test_single_zero_maximum_contingency(self):
        assets = [{"asset_id": 1, "value": 0}]

        self.check_budget(
            assets, [1], 100, 1, 0.0, 0.0, 0.0
        )

    #TC43, multiple integer assets, maximum contingency
    def test_multiple_integer_maximum_contingency(self):
        self.check_budget(
            self.assets, [1, 2], 100, 2, 300.0, 300.0, 600.0
        )

    #TC44, multiple float assets, maximum contingency
    def test_multiple_float_maximum_contingency(self):
        assets = [
            {"asset_id": 1, "value": 100.25},
            {"asset_id": 2, "value": 200.50}
        ]

        self.check_budget(
            assets, [1, 2], 100, 2, 300.75, 300.75, 601.50
        )

    #TC45, multiple zero-value assets, maximum contingency
    def test_multiple_zero_maximum_contingency(self):
        assets = [
            {"asset_id": 1, "value": 0},
            {"asset_id": 2, "value": 0}
        ]

        self.check_budget(
            assets, [1, 2], 100, 2, 0.0, 0.0, 0.0
        )