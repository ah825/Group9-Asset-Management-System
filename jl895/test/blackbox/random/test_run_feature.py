# black box testing - random testing
# tool: unittest + random, seeded so the same inputs come up every run
# random assets are saved and random answers are typed in, then the result is
# checked against what the user story says should happen

import json
import random
import string
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.main import run_feature

ASKS_FOR_ID = ["Edit an asset", "Remove an asset", "Convert an asset value", "Calculate insurance cost"]
NO_QUESTIONS = ["Sort saved assets by id", "Find duplicate assets", "Find available ids",
                "Find unrecognised statuses", "Inventory report", "Total and average value",
                "Value by category", "Value by location"]
STATUSES = ["Available", "In Use", "In Repair", "Retired"]


def random_word(rng):
    return "".join(rng.choices(string.ascii_letters, k=rng.randint(3, 10)))


# writes the same word with random capitals
def random_capitals(rng, word):
    return "".join(rng.choice([letter.lower(), letter.upper()]) for letter in word)


# every asset gets a different id, and the ids arent in order
def random_assets(rng, count):
    return [{
        "asset_id": asset_id,
        "name": random_word(rng),
        "category": random_capitals(rng, rng.choice(["Electronics", "Furniture", "Vehicles"])),
        "value": rng.randint(0, 5000),
        "status": rng.choice(STATUSES + ["Broken", "Lost"]),
        "location": random_capitals(rng, rng.choice(["Office", "Warehouse"])),
    } for asset_id in rng.sample(range(1, 40), count)]


# adds the values up for each category or location
def add_up(assets, field):
    groups = {}
    for asset in assets:
        groups.setdefault(asset[field].lower(), []).append(asset["value"])
    return groups


class TestRunFeatureRandom(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_assets(self, assets):
        self.path.write_text(json.dumps({"assets": assets}), encoding="utf-8")

    def read_assets(self):
        return json.loads(self.path.read_text(encoding="utf-8"))["assets"]

    def run_it(self, name, *answers):
        with patch("builtins.input", side_effect=list(answers)) as typed:
            result = run_feature(name, self.path)
        # every answer should have been used
        self.assertEqual(typed.call_count, len(answers))
        return result

    # R1, random details are changed on a random asset and the rest are kept
    def test_r1_random_edits(self):
        rng = random.Random(1)
        for i in range(100):
            with self.subTest(iteration=i):
                assets = random_assets(rng, rng.randint(1, 10))
                self.write_assets(assets)
                asset = rng.choice(assets)
                new = {"name": random_word(rng), "category": random_word(rng), "value": rng.randint(0, 9000),
                       "status": rng.choice(STATUSES), "location": random_word(rng)}
                answers = [str(asset["asset_id"])]
                for field in new:
                    if rng.choice([True, False]):
                        asset[field] = new[field]
                        answers.append(str(new[field]))
                    else:
                        answers.append("")
                self.assertIs(self.run_it("Edit an asset", *answers), True)
                self.assertEqual(self.read_assets(), assets)

    # R2, a random asset should only be removed when the answer is yes
    def test_r2_random_removes(self):
        rng = random.Random(2)
        for i in range(100):
            with self.subTest(iteration=i):
                assets = random_assets(rng, rng.randint(1, 10))
                self.write_assets(assets)
                asset = rng.choice(assets)
                sure = rng.choice([True, False])
                answer = random_capitals(rng, rng.choice(["y", "yes"] if sure else ["n", "no", "maybe", ""]))
                result = self.run_it("Remove an asset", str(asset["asset_id"]), answer)
                if sure:
                    assets.remove(asset)
                    self.assertIs(result, True)
                else:
                    self.assertEqual(result, "The asset was not removed")
                self.assertEqual(self.read_assets(), assets)

    # R3, the features that give back a list or sort the file
    def test_r3_random_lists(self):
        rng = random.Random(3)
        for i in range(100):
            with self.subTest(iteration=i):
                assets = random_assets(rng, rng.randint(1, 10))
                # sometimes one of the assets is a copy with a new id
                copied = rng.choice([True, False])
                if copied:
                    original = rng.choice(assets)
                    assets.append(dict(original, asset_id=50, name=random_capitals(rng, original["name"])))
                self.write_assets(assets)

                # counts up through the ids to find the order, a different way to how the code does it
                ordered = [asset for number in range(1, 51) for asset in assets if asset["asset_id"] == number]
                used = [asset["asset_id"] for asset in assets]
                category = rng.choice(["Electronics", "Furniture", "Vehicles", "Property"])

                self.assertEqual(self.run_it("View assets by category", random_capitals(rng, category)),
                                 [asset for asset in assets if asset["category"].lower() == category.lower()])
                self.assertEqual(self.run_it("Find unrecognised statuses"),
                                 [asset for asset in assets if asset["status"] in ("Broken", "Lost")])
                self.assertEqual(self.run_it("Find available ids"),
                                 [number for number in range(1, max(used)) if number not in used])
                self.assertEqual(self.run_it("Find duplicate assets"),
                                 [original, assets[-1]] if copied else [])
                self.assertIs(self.run_it("Sort saved assets by id"), True)
                self.assertEqual(self.read_assets(), ordered)

    # R4, the reports that add things up
    def test_r4_random_reports(self):
        rng = random.Random(4)
        for i in range(100):
            with self.subTest(iteration=i):
                assets = random_assets(rng, rng.randint(1, 10))
                self.write_assets(assets)
                values = [asset["value"] for asset in assets]
                categories = add_up(assets, "category")

                counts = {category: len(group) for category, group in categories.items()}
                self.assertEqual(self.run_it("Inventory report"), {"total assets": len(assets), **counts})
                self.assertEqual(self.run_it("Total and average value"),
                                 {"total": format(sum(values), ",.2f"),
                                  "average": format(sum(values) / len(values), ",.2f")})
                self.assertEqual(self.run_it("Value by category"),
                                 {category: "total " + format(sum(group), ",.2f") +
                                  ", average " + format(round(sum(group) / len(group), 2), ",.2f")
                                  for category, group in categories.items()})
                self.assertEqual(self.run_it("Value by location"),
                                 {location: sum(group) for location, group in add_up(assets, "location").items()})

    # R5, random currencies, budgets and statuses
    def test_r5_random_answers(self):
        rng = random.Random(5)
        for i in range(100):
            with self.subTest(iteration=i):
                assets = random_assets(rng, rng.randint(1, 10))
                self.write_assets(assets)

                asset = rng.choice(assets)
                currency, rate = rng.choice([("USD", 1.27), ("EUR", 1.17), ("JPY", 190)])
                converted = self.run_it("Convert an asset value", str(asset["asset_id"]),
                                        random_capitals(rng, currency))
                self.assertAlmostEqual(converted, asset["value"] * rate, places=2)

                chosen = rng.sample(assets, rng.randint(1, len(assets)))
                percentage = rng.randint(0, 100)
                base = sum(asset["value"] for asset in chosen)
                budget = self.run_it("Replacement budget", ", ".join(str(asset["asset_id"]) for asset in chosen),
                                     str(percentage))
                self.assertEqual(budget["replacement_count"], len(chosen))
                self.assertAlmostEqual(budget["base_cost"], base, places=2)
                self.assertAlmostEqual(budget["total_budget"], base + base * percentage / 100, places=2)

                status = rng.choice(STATUSES)
                self.assertEqual(self.run_it("Standardise a status", random_capitals(rng, status)), status)

    # R6, ids that no asset has should give a message and change nothing
    def test_r6_random_wrong_ids(self):
        rng = random.Random(6)
        for i in range(100):
            with self.subTest(iteration=i):
                assets = random_assets(rng, rng.randint(0, 10))
                self.write_assets(assets)
                wrong = rng.choice([str(rng.randint(40, 999)), "0", "-1", "", "1.0", random_word(rng)])
                self.assertEqual(self.run_it(rng.choice(ASKS_FOR_ID), wrong), "No asset has that id")
                self.assertEqual(self.read_assets(), assets)

    # R7, random broken files and made up feature names should always give False without asking anything
    def test_r7_random_broken_files_and_names(self):
        rng = random.Random(7)
        for i in range(100):
            with self.subTest(iteration=i):
                if rng.choice([True, False]):
                    self.path.write_text(rng.choice(["{not json", "[]", "{}", '{"assets": 5}', "", "null"]),
                                         encoding="utf-8")
                    name = rng.choice(ASKS_FOR_ID + NO_QUESTIONS)
                else:
                    self.write_assets(random_assets(rng, 3))
                    name = random_word(rng)
                self.assertIs(self.run_it(name), False)


if __name__ == "__main__":
    unittest.main()