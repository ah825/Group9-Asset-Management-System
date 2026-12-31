# black box testing - random testing
# tool: unittest + random, seeded so the same inputs come up every run
# random answers are typed into the menu with patch, once they run out it keeps pressing enter

import io
import itertools
import json
import random
import re
import string
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from src.pick_assets import pick_assets_menu

LOCATIONS = ["Office", "Warehouse", "Store Room"]


def random_assets(rng, count):
    # the ids are all different so the rows in the table can be checked
    return [{
        "asset_id": asset_id,
        "name": rng.choice(["Dell Laptop", "Desk", "Office Chair", "Van"]),
        "category": rng.choice(["Electronics", "Furniture"]),
        "value": rng.randint(0, 5000),
        "status": rng.choice(["Available", "In Use", "In Repair", "Retired"]),
        "location": rng.choice(LOCATIONS),
    } for asset_id in rng.sample(range(1, 100), count)]


def random_answer(rng):
    # numbers and locations come up the most so assets get picked as well as the messages being shown
    chance = rng.random()
    if chance < 0.45:
        return str(rng.randint(1, 12))
    if chance < 0.85:
        return rng.choice([rng.choice(LOCATIONS), rng.choice(LOCATIONS).lower()])
    return rng.choice(["", "0", "-1", "2.5", "abc", "".join(rng.choices(string.printable, k=rng.randint(1, 6)))])


# types a location in different ways that should all mean the same one
def typed_location(rng, location):
    return rng.choice([location, location.lower(), location.upper(), f"  {location} ", location.replace(" ", "")])


# the ids of the assets that arent retired and are in the location
def allowed_ids(assets, location=None):
    return {asset["asset_id"] for asset in assets
            if asset["status"] != "Retired" and location in (None, asset["location"])}


class TestPickAssetsMenuRandom(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_assets(self, assets):
        self.path.write_text(json.dumps({"assets": assets}), encoding="utf-8")

    def run_menu(self, answers):
        output = io.StringIO()
        typed = itertools.chain(answers, itertools.repeat(""))
        with patch("builtins.input", side_effect=lambda prompt="": next(typed)), redirect_stdout(output):
            result = pick_assets_menu(self.path)
        return result, output.getvalue()

    # gives back the ids in every table that was shown
    # the number above each table should be how many rows it has and none should be repeated
    def shown_ids(self, output):
        tables = []
        for table in output.split("Assets to check: ")[1:]:
            ids = [int(number) for number in re.findall(r"^(\d+) ", table, re.MULTILINE)]
            self.assertEqual(int(table.split("\n")[0]), len(ids))
            self.assertEqual(len(set(ids)), len(ids))
            tables.append(set(ids))
        return tables

    # R1, random answers typed into the menu, it should never crash and never show a retired asset
    def test_r1_random_answers_never_crash(self):
        rng = random.Random(1)
        for i in range(200):
            with self.subTest(iteration=i):
                assets = random_assets(rng, rng.randint(0, 12))
                self.write_assets(assets)
                result, output = self.run_menu([random_answer(rng) for _ in range(rng.randint(0, 15))])
                self.assertIs(result, True)
                for ids in self.shown_ids(output):
                    self.assertLessEqual(ids, allowed_ids(assets))

    # R2, random numbers and locations, the table should have the right assets in it
    def test_r2_random_picks(self):
        rng = random.Random(2)
        for i in range(200):
            with self.subTest(iteration=i):
                assets, count = random_assets(rng, rng.randint(0, 12)), rng.randint(1, 8)
                self.write_assets(assets)
                location = rng.choice([None] + LOCATIONS)
                typed = "" if location is None else typed_location(rng, location)
                allowed = allowed_ids(assets, location)
                result, output = self.run_menu([str(count), typed])
                self.assertIs(result, True)
                if allowed:
                    ids = self.shown_ids(output)[0]
                    self.assertEqual(len(ids), min(count, len(allowed)))
                    self.assertLessEqual(ids, allowed)
                else:
                    self.assertIn("No assets to pick from", output)
                    self.assertEqual(self.shown_ids(output), [])
                # the message about fewer assets should only be shown when there arent enough
                message = f"You asked for {count} but only {len(allowed)} could be picked\n"
                self.assertEqual(message in output, 0 < len(allowed) < count)

    # R3, lots of picks without leaving the menu, each one should be separate from the others
    def test_r3_random_repeated_picks(self):
        rng = random.Random(3)
        for i in range(200):
            with self.subTest(iteration=i):
                # there is always one asset in each location so every pick has a table
                assets = random_assets(rng, 12)
                for asset, location in zip(assets, LOCATIONS):
                    asset.update(status="Available", location=location)
                self.write_assets(assets)
                picks = [(rng.randint(1, 8), rng.choice(LOCATIONS)) for _ in range(rng.randint(2, 6))]
                answers = [answer for count, location in picks
                           for answer in (str(count), typed_location(rng, location))]
                result, output = self.run_menu(answers)
                self.assertIs(result, True)
                tables = self.shown_ids(output)
                self.assertEqual(len(tables), len(picks))
                for (count, location), ids in zip(picks, tables):
                    allowed = allowed_ids(assets, location)
                    self.assertEqual(len(ids), min(count, len(allowed)))
                    self.assertLessEqual(ids, allowed)

    # R4, random bad numbers should always show a message and never show a table
    def test_r4_random_bad_numbers(self):
        rng = random.Random(4)
        self.write_assets(random_assets(rng, 12))
        for i in range(200):
            with self.subTest(iteration=i):
                number = rng.randint(1, 100)
                answer = rng.choice(["0", f"-{number}", f"{number}.0", f"{number}.5", f"{number}a", f"{number} 5",
                                     "".join(rng.choices(string.ascii_letters, k=rng.randint(1, 8)))])
                result, output = self.run_menu([answer])
                self.assertIs(result, True)
                self.assertEqual(output.count("Enter a whole number of at least 1\n"), 1)
                self.assertEqual(self.shown_ids(output), [])


if __name__ == "__main__":
    unittest.main()