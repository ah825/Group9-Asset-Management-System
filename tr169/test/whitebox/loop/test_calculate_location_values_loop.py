import unittest
from src.location_values import calculate_location_values


class TestCalculateLocationValuesLoop(unittest.TestCase):

    #TC1, neither loop executes for an empty inventory
    def test_zero_iterations(self):
        self.assertEqual(calculate_location_values([]), {})

    #TC2, both loops execute once
    def test_single_iteration(self):
        assets = [
            {"location": "Office A", "value": 100}
        ]

        expected = {
            "office a": 100.0
        }

        self.assertEqual(calculate_location_values(assets), expected)

    #TC3, two asset iterations but only one location iteration
    def test_two_assets_same_location(self):
        assets = [
            {"location": "Office A", "value": 100},
            {"location": "Office A", "value": 0}
        ]

        expected = {
            "office a": 100.0
        }

        self.assertEqual(calculate_location_values(assets), expected)


    #TC4, both loops execute twice
    def test_two_distinct_locations(self):
        assets = [
            {"location": "Office A", "value": 100},
            {"location": "Office B", "value": 200}
        ]

        expected = {
            "office a": 100.0,
            "office b": 200.0
        }

        self.assertEqual(calculate_location_values(assets), expected)

    #TC5, many asset iterations one location iteration.
    def test_many_assets_same_location(self):
        assets = [
            {"location": "Office A", "value": 100}
            for _ in range(100)
        ]

        expected = {
            "office a": 10000.0
        }

        self.assertEqual(calculate_location_values(assets), expected)

    #TC6, both loops execute 100 times
    def test_many_distinct_locations(self):
        assets = [
            {"location": f"Location{i}", "value": 100}
            for i in range(100)
        ]

        expected = {
            f"location{i}": 100.0
            for i in range(100)
        }

        self.assertEqual(calculate_location_values(assets), expected)

    #TC7, first loop terminates during initial iteration
    def test_early_termination_first_asset(self):
        assets = [
            {"location": "Office A", "value": -100},
            {"location": "Office B", "value": 200}
        ]

        self.assertIsNone(calculate_location_values(assets))

    #TC8, first loop terminates after processing valid assets
    def test_early_termination_later_asset(self):
        assets = [
            {"location": "Office A", "value": 100},
            {"location": "Office B", "value": 200},
            {"location": "Office A", "value": -50},
            {"location": "Warehouse", "value": 300}
        ]

        self.assertIsNone(calculate_location_values(assets))