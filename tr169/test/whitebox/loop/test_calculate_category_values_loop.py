import unittest
from src.category_values import calculate_category_values


class TestCalculateCategoryValuesLoop(unittest.TestCase):

    #TC1, neither loop executes for an empty inventory
    def test_zero_iterations(self):
        self.assertEqual(calculate_category_values([]), {})

    #TC2, both loops execute once
    def test_single_iteration(self):
        assets = [
            {"category": "Electronics", "value": 100}
        ]

        expected = {
            "electronics": {"total": 100.0, "average": 100.0}
        }

        self.assertEqual(calculate_category_values(assets), expected)

    #TC3, two asset iterations but only one category iteration
    def test_two_assets_same_category(self):
        assets = [
            {"category": "Electronics", "value": 100},
            {"category": "Electronics", "value": 0}
        ]

        expected = {
            "electronics": {"total": 100.0, "average": 50.0}
        }

        self.assertEqual(calculate_category_values(assets), expected)


    #TC4, both loops execute twice
    def test_two_distinct_categories(self):
        assets = [
            {"category": "Electronics", "value": 100},
            {"category": "Furniture", "value": 200}
        ]

        expected = {
            "electronics": {"total": 100.0, "average": 100.0},
            "furniture": {"total": 200.0, "average": 200.0}
        }

        self.assertEqual(calculate_category_values(assets), expected)

    #TC5, many asset iterations one category iteration.
    def test_many_assets_same_category(self):
        assets = [
            {"category": "Electronics", "value": 100}
            for _ in range(100)
        ]

        expected = {
            "electronics": {"total": 10000.0, "average": 100.0}
        }

        self.assertEqual(calculate_category_values(assets), expected)

    #TC6, both loops execute 100 times
    def test_many_distinct_categories(self):
        assets = [
            {"category": f"Category{i}", "value": 100}
            for i in range(100)
        ]

        expected = {
            f"category{i}": {"total": 100.0, "average": 100.0}
            for i in range(100)
        }

        self.assertEqual(calculate_category_values(assets), expected)

    #TC7, first loop terminates during initial iteration
    def test_early_termination_first_asset(self):
        assets = [
            {"category": "Electronics", "value": -100},
            {"category": "Furniture", "value": 200}
        ]

        self.assertIsNone(calculate_category_values(assets))

    #TC8, first loop terminates after processing valid assets
    def test_early_termination_later_asset(self):
        assets = [
            {"category": "Electronics", "value": 100},
            {"category": "Furniture", "value": 200},
            {"category": "Electronics", "value": -50},
            {"category": "Equipment", "value": 300}
        ]

        self.assertIsNone(calculate_category_values(assets))