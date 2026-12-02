import unittest
from src.values import calculate_asset_values

class TestCalculateAssetValuesLoop(unittest.TestCase):

    #TC1, zero loop iterations
    def test_zero_iterations(self):
        self.assertEqual(calculate_asset_values([]), (0.0, 0.0))

    #TC2, one loop iteration
    def test_one_iteration(self):
        assets = [{"value": 100}]
        self.assertEqual(calculate_asset_values(assets), (100, 100))

    #TC3, two loop iterations
    def test_two_iterations(self):
        assets = [{"value": 100}, {"value": 200}]
        self.assertEqual(calculate_asset_values(assets), (300, 150))

    #TC4, multiple loop iterations
    def test_multiple_iterations(self):
        assets = [{"value": 100} for _ in range(10)]
        self.assertEqual(calculate_asset_values(assets), (1000, 100))

    #TC5, early termination on first iteration
    def test_early_termination_first(self):
        assets = [{"value": -100}, {"value": 200}]
        self.assertIsNone(calculate_asset_values(assets))

    #TC6, early termination on second iteration
    def test_early_termination_second(self):
        assets = [{"value": 100}, {"value": -200}]
        self.assertIsNone(calculate_asset_values(assets))