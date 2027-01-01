# Black-box testing: Random Testing (constrained input space)
# Tool: unittest + random (seeded so results can be repeated)
# The input space is constrained so most random inputs hit interesting behaviour:
# valid assets with random values, categories and statuses (written with random capitals and spaces),
# random retired assets, random invalid assets, and a check that the minimum charge always holds.
# The expected cost is worked out from the rules in the user story.
# Expected result is given by each test's assert. Actual result: all tests passed.

import math
import random
import unittest

from src.insurance import calculate_insurance_cost


# Rules from the user story
RATES = {"Electronics": 0.05, "Vehicles": 0.08, "Property": 0.01}
OTHER_CATEGORIES = ["Furniture", "Tools", "Office Equipment", "Art"]
ACTIVE_STATUSES = ["Available", "In Use", "In Repair", "Broken"]


def messy(rng, text):
    # Same text once spaces and capitals are ignored, but written differently each time
    result = rng.choice(["", " ", "\t"])
    for char in text:
        if char == " ":
            result += rng.choice(["", " ", "  "])
        else:
            result += char.upper() if rng.random() < 0.5 else char.lower()
    return result + rng.choice(["", " "])


def make_asset(value, category, status):
    return {"asset_id": 1, "name": "Laptop", "category": category,
            "value": value, "status": status, "location": "Office"}


def expected_cost(value, category, status):
    cost = value * RATES.get(category, 0.03)
    if status == "In Repair":
        cost = cost * 0.9
    if value > 0 and cost < 10:
        cost = 10.0
    return round(cost, 2)


class TestCalculateInsuranceCostRandom(unittest.TestCase):

    # R1: random active assets -> cost from the user story rules
    def test_r1_random_active_assets(self):
        rng = random.Random(1)
        for i in range(200):
            with self.subTest(iteration=i):
                value = rng.choice([rng.randint(0, 1000), round(rng.uniform(0, 500000), 2)])
                category = rng.choice(list(RATES) + OTHER_CATEGORIES)
                status = rng.choice(ACTIVE_STATUSES)
                asset = make_asset(value, messy(rng, category), messy(rng, status))
                self.assertEqual(calculate_insurance_cost(asset), expected_cost(value, category, status))

    # R2: random retired assets -> 0.0 (and not False)
    def test_r2_random_retired_assets(self):
        rng = random.Random(2)
        for i in range(200):
            with self.subTest(iteration=i):
                asset = make_asset(round(rng.uniform(0, 500000), 2),
                                   rng.choice(list(RATES) + OTHER_CATEGORIES), messy(rng, "Retired"))
                result = calculate_insurance_cost(asset)
                self.assertIsNot(result, False)
                self.assertEqual(result, 0.0)

    # R3: random invalid assets -> False
    def test_r3_random_invalid_assets(self):
        rng = random.Random(3)
        for i in range(200):
            with self.subTest(iteration=i):
                asset = make_asset(rng.randint(1, 5000), rng.choice(list(RATES)), "Available")
                choice = rng.randint(0, 4)
                if choice == 0:
                    asset["value"] = rng.choice([-rng.randint(1, 1000), math.inf, math.nan, "100", None, True])
                elif choice == 1:
                    asset[rng.choice(["name", "category", "status", "location"])] = rng.choice(["", "   ", 5, None])
                elif choice == 2:
                    del asset[rng.choice(list(asset))]
                elif choice == 3:
                    asset["asset_id"] = rng.choice([0, -1, "1", 1.5, True])
                else:
                    asset = rng.choice(["Laptop", 5, None, [asset]])
                self.assertIs(calculate_insurance_cost(asset), False)

    # R4: random active assets worth more than 0 -> never below the minimum charge of 10.00
    def test_r4_random_minimum_charge_holds(self):
        rng = random.Random(4)
        for i in range(200):
            with self.subTest(iteration=i):
                value = round(rng.uniform(0.01, 2000), 2)
                asset = make_asset(value, rng.choice(list(RATES) + OTHER_CATEGORIES), rng.choice(ACTIVE_STATUSES))
                self.assertGreaterEqual(calculate_insurance_cost(asset), 10.0)


if __name__ == "__main__":
    unittest.main()