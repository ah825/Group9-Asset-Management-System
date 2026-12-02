import random
import unittest
from src.values import calculate_asset_values


class TestCalculateAssetValuesRandom(unittest.TestCase):

    #RTC1
    def test_random_valid_assets(self):
        rng = random.Random(0)

        for _ in range(100):
            count = rng.randint(1, 50)
            values = [
                rng.randint(0, 100000) / 100
                for _ in range(count)
            ]

            assets = [{"value": value} for value in values]
            total, average = calculate_asset_values(assets)
            self.assertAlmostEqual(total, sum(values))
            self.assertAlmostEqual(average, sum(values) / count)

    #RTC2
    def test_random_negative_values(self):
        rng = random.Random(0)

        for _ in range(50):
            value = rng.uniform(-10000, -1)
            assets = [{"value": value}]

            self.assertIsNone(calculate_asset_values(assets))