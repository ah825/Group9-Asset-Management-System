import unittest
import random
from collections import Counter
from src.inventory_report import generate_inventory_report


class TestGenerateInventoryReportRandom(unittest.TestCase):

    #TC1, generate random valid inventories with varying size
    def test_random_valid_inventory(self):
        rng = random.Random(0)
        categories = [
            "Electronics",
            "Furniture",
            "Equipment",
            "Vehicles",
            "Tools"
        ]

        for _ in range(100):
            count = rng.randint(1, 50)
            selected = [
                rng.choice(categories) for _ in range(count)
            ]

            assets = [
                {"category": category} for category in selected
            ]

            expected_counts = dict(
                Counter(category.lower() for category in selected)
            )

            self.assertEqual(
                generate_inventory_report(assets),
                (count, expected_counts)
            )


    #TC2, generate inventories containing invalid categories.
    def test_random_invalid_categories(self):
        rng = random.Random(0)

        invalid_categories = [None, 100, 2.5, True, "", "   "]

        for _ in range(50):
            assets = [
                {"category": rng.choice(invalid_categories)}
            ]

            self.assertIsNone(generate_inventory_report(assets))