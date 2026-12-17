import random
import unittest
from decimal import Decimal
from src.category_values import calculate_category_values


class TestCalculateCategoryValuesRandom(unittest.TestCase):

    def test_random_valid_inventories(self):
        rng = random.Random(0)

        categories = [
            "Electronics",
            "Furniture",
            "Equipment",
            "Vehicles",
            "Tools"
        ]

        #generate 100 valid inventories with varying sizes, categories, capitalisation and asset values
        for i in range(100):
            assets = []

            for _ in range(rng.randint(1, 50)):
                category = rng.choice(categories)

                category = rng.choice([
                    category,
                    category.upper(),
                    category.lower(),
                    f" {category} "
                ])

                assets.append({
                    "category": category,
                    "value": rng.randint(0, 1000000) / 100
                })

            #calculate expected results independently using category filtering and decimal arithmetic
            expected = {}

            for category in categories:
                matching_values = [
                    Decimal(str(asset["value"]))
                    for asset in assets
                    if asset["category"].strip().lower()
                    == category.lower()
                ]

                if matching_values:
                    total = sum(matching_values)

                    expected[category.lower()] = {
                        "total": float(round(total, 2)),
                        "average": float(
                            round(total / len(matching_values), 2)
                        )
                    }

            with self.subTest(inventory=i):
                result = calculate_category_values(assets)

                self.assertEqual(result.keys(), expected.keys())

                for category in expected:
                    self.assertAlmostEqual(
                        result[category]["total"],
                        expected[category]["total"],
                        places=2
                    )

                    # Allow one penny difference at floating-point rounding boundaries
                    self.assertAlmostEqual(
                        result[category]["average"],
                        expected[category]["average"],
                        delta=0.010000001
                    )

    def test_random_invalid_inventories(self):
        rng = random.Random(0)

        #generate 100 inventories containing invalid asset data.
        for i in range(100):
            assets = [
                {
                    "category": "Electronics",
                    "value": rng.randint(0, 10000)
                }
                for _ in range(rng.randint(1, 20))
            ]

            index = rng.randrange(len(assets))

            invalid_asset = rng.choice([
                {"category": "", "value": 100},
                {"category": "   ", "value": 100},
                {"category": None, "value": 100},
                {"category": "Electronics", "value": -100},
                {"category": "Electronics", "value": True},
                {"category": "Electronics", "value": "100"},
                {"category": "Electronics", "value": float("inf")},
                {"category": "Electronics", "value": float("nan")},
                {"category": "Electronics"},
                {"value": 100},
                None
            ])

            assets[index] = invalid_asset

            with self.subTest(inventory=i):
                self.assertIsNone(
                    calculate_category_values(assets)
                )