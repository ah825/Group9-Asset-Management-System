import unittest
from src.replacement_budget import calculate_replacement_budget


class TestCalculateReplacementBudgetConcolic(unittest.TestCase):

    def setUp(self):
        self.assets = [
            {"asset_id": 1, "value": 100},
            {"asset_id": 2, "value": 200}
        ]

    #initial concrete execution
    def test_initial_valid_path(self):
        result = calculate_replacement_budget(
            self.assets, [1, 2], 10
        )
        self.assertEqual(result["total_budget"], 330.0)

    #negate inventory type constraint
    def test_invalid_inventory(self):
        self.assertIsNone(
            calculate_replacement_budget(None, [1, 2], 10)
        )

    #negate selection type constraint
    def test_invalid_selection(self):
        self.assertIsNone(
            calculate_replacement_budget(self.assets, "1", 10)
        )

    #negate contingency type constraint
    def test_invalid_contingency_type(self):
        self.assertIsNone(
            calculate_replacement_budget(self.assets, [1, 2], "10")
        )

    #negate lower contingency boundary
    def test_negative_contingency(self):
        self.assertIsNone(
            calculate_replacement_budget(self.assets, [1, 2], -1)
        )

    #negate upper contingency boundary
    def test_excessive_contingency(self):
        self.assertIsNone(
            calculate_replacement_budget(self.assets, [1, 2], 101)
        )

    #negate selected ID type constraint
    def test_invalid_selected_id(self):
        self.assertIsNone(
            calculate_replacement_budget(self.assets, [1, "2"], 10)
        )

    #negate positive ID constraint
    def test_non_positive_id(self):
        self.assertIsNone(
            calculate_replacement_budget(self.assets, [1, 0], 10)
        )

    #negate unique selection constraint
    def test_duplicate_selection(self):
        self.assertIsNone(
            calculate_replacement_budget(self.assets, [1, 1], 10)
        )

    #negate inventory record constraint
    def test_invalid_inventory_record(self):
        self.assets[1] = None

        self.assertIsNone(
            calculate_replacement_budget(self.assets, [1, 2], 10)
        )

    #negate required field constraint
    def test_missing_value(self):
        del self.assets[1]["value"]

        self.assertIsNone(
            calculate_replacement_budget(self.assets, [1, 2], 10)
        )

    #negate unique inventory ID constraint
    def test_duplicate_inventory_id(self):
        self.assets[1]["asset_id"] = 1

        self.assertIsNone(
            calculate_replacement_budget(self.assets, [1, 2], 10)
        )

    #negate non-negative value constraint
    def test_negative_value(self):
        self.assets[1]["value"] = -200

        self.assertIsNone(
            calculate_replacement_budget(self.assets, [1, 2], 10)
        )

    #negate finite value constraint
    def test_infinite_value(self):
        self.assets[1]["value"] = float("inf")

        self.assertIsNone(
            calculate_replacement_budget(self.assets, [1, 2], 10)
        )

    #negate asset availability constraint
    def test_missing_selected_asset(self):
        self.assertIsNone(
            calculate_replacement_budget(self.assets, [1, 99], 10)
        )

    #explore empty selection path
    def test_empty_selection(self):
        result = calculate_replacement_budget(
            self.assets, [], 10
        )
        self.assertEqual(result["total_budget"], 0.0)

    #explore lower valid contingency boundary
    def test_zero_contingency(self):
        result = calculate_replacement_budget(
            self.assets, [1, 2], 0
        )
        self.assertEqual(result["total_budget"], 300.0)

    #explore upper valid contingency boundary
    def test_maximum_contingency(self):
        result = calculate_replacement_budget(
            self.assets, [1, 2], 100
        )
        self.assertEqual(result["total_budget"], 600.0)