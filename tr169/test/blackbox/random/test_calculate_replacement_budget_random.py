import random
import unittest
from decimal import Decimal
from copy import deepcopy
from src.replacement_budget import calculate_replacement_budget


class TestCalculateReplacementBudgetRandom(unittest.TestCase):

    def test_random_valid_inventories(self):
        rng = random.Random(0)

        #generate 100 inventories with random asset values, selections and contingency percentages.
        for i in range(100):
            assets = [
                {
                    "asset_id": asset_id,
                    "value": rng.randint(0, 1000000) / 100
                }
                for asset_id in range(1, rng.randint(2, 51))
            ]

            available_ids = [
                asset["asset_id"] for asset in assets
            ]

            selected_ids = rng.sample(
                available_ids,
                rng.randint(0, len(available_ids))
            )

            percentage = rng.randint(0, 100)

            original_assets = deepcopy(assets)
            original_ids = deepcopy(selected_ids)

            #calculate expected budget
            base = sum(
                (
                    Decimal(str(asset["value"]))
                    for asset in assets
                    if asset["asset_id"] in selected_ids
                ),
                Decimal("0")
            )

            contingency = base * Decimal(percentage) / 100
            total = base + contingency

            with self.subTest(inventory=i):
                result = calculate_replacement_budget(
                    assets, selected_ids, percentage
                )

                self.assertIsNotNone(result)

                self.assertEqual(
                    result["replacement_count"],
                    len(selected_ids)
                )

                self.assertEqual(
                    result["base_cost"],
                    float(round(base, 2))
                )

                self.assertAlmostEqual(
                    result["contingency_cost"],
                    float(round(contingency, 2)),
                    delta=0.010000001
                )

                self.assertAlmostEqual(
                    result["total_budget"],
                    float(round(total, 2)),
                    delta=0.010000001
                )

                self.assertEqual(assets, original_assets)
                self.assertEqual(selected_ids, original_ids)

    def test_random_invalid_inventories(self):
        rng = random.Random(0)

        #generate 100 inventories containing random invalid inputs
        for i in range(100):
            assets = [
                {
                    "asset_id": asset_id,
                    "value": rng.randint(0, 10000)
                }
                for asset_id in range(1, rng.randint(2, 21))
            ]

            selected_ids = [1]
            percentage = rng.randint(0, 100)

            index = rng.randrange(len(assets))
            asset_id = assets[index]["asset_id"]

            invalid_type = rng.randrange(19)

            if invalid_type == 0:
                assets = None

            elif invalid_type == 1:
                selected_ids = "1"

            elif invalid_type == 2:
                percentage = "10"

            elif invalid_type == 3:
                percentage = -1

            elif invalid_type == 4:
                percentage = 101

            elif invalid_type == 5:
                selected_ids = [0]

            elif invalid_type == 6:
                selected_ids = ["1"]

            elif invalid_type == 7:
                selected_ids = [1, 1]

            elif invalid_type == 8:
                selected_ids = [999]

            elif invalid_type == 9:
                assets[index] = None

            elif invalid_type == 10:
                assets[index] = {"value": 100}

            elif invalid_type == 11:
                assets[index] = {"asset_id": asset_id}

            elif invalid_type == 12:
                assets[index]["asset_id"] = -1

            elif invalid_type == 13:
                assets.append(assets[index].copy())

            elif invalid_type == 14:
                assets[index]["value"] = "100"

            elif invalid_type == 15:
                assets[index]["value"] = -100

            elif invalid_type == 16:
                assets[index]["value"] = float("inf")

            elif invalid_type == 17:
                assets[index]["value"] = float("nan")

            elif invalid_type == 18:
                assets[index]["value"] = True

            with self.subTest(inventory=i):
                self.assertIsNone(
                    calculate_replacement_budget(
                        assets, selected_ids, percentage
                    )
                )