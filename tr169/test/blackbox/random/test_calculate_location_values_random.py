import random
import unittest
from decimal import Decimal
from src.location_values import calculate_location_values


class TestCalculateLocationValuesRandom(unittest.TestCase):

    def test_random_valid_inventories(self):
        rng = random.Random(0)

        locations = [
            "Office A",
            "Office B",
            "Server Room",
            "Warehouse",
            "Reception"
        ]

        #generate 100 inventories with locations, asset values, capitalisation and whitespace.
        for i in range(100):
            assets = []

            for _ in range(rng.randint(1, 50)):
                location = rng.choice(locations)

                location = rng.choice([
                    location,
                    location.upper(),
                    location.lower(),
                    f" {location} "
                ])

                assets.append({
                    "location": location,
                    "value": rng.randint(0, 1000000) / 100
                })

            #independently calculate expected location totals
            expected = {}

            for location in locations:
                matching_values = [
                    Decimal(str(asset["value"]))
                    for asset in assets
                    if asset["location"].strip().lower()
                    == location.lower()
                ]

                if matching_values:
                    expected[location.lower()] = float(
                        round(sum(matching_values), 2)
                    )

            with self.subTest(inventory=i):
                self.assertEqual(
                    calculate_location_values(assets),
                    expected
                )

    def test_random_invalid_inventories(self):
        rng = random.Random(0)

        #generate 100 inventories containing invalid asset data at randomly selected positions
        for i in range(100):
            assets = [
                {
                    "location": "Office A",
                    "value": rng.randint(0, 10000)
                }
                for _ in range(rng.randint(1, 20))
            ]

            index = rng.randrange(len(assets))

            invalid_asset = rng.choice([
                {"location": "", "value": 100},
                {"location": "   ", "value": 100},
                {"location": None, "value": 100},
                {"location": "Office A", "value": -100},
                {"location": "Office A", "value": True},
                {"location": "Office A", "value": "100"},
                {"location": "Office A", "value": float("inf")},
                {"location": "Office A", "value": float("nan")},
                {"location": "Office A"},
                {"value": 100},
                None
            ])

            assets[index] = invalid_asset

            with self.subTest(inventory=i):
                self.assertIsNone(
                    calculate_location_values(assets)
                )