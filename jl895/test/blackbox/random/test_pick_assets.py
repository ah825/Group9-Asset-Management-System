# black box testing - random testing
# tool: unittest + random, seeded so the same inputs come up every run
# random asset files, numbers and locations are made, then the result is checked
# against what the user story says is allowed to be picked

import json
import random
import string
import tempfile
import unittest
from pathlib import Path

from src.pick_assets import pick_assets

LOCATIONS = ["Office", "Warehouse", "Store Room"]
STATUSES = ["Available", "In Use", "In Repair", "Retired"]


def messy(rng, text):
    # randomly changes the capitals and adds spaces, it should still match the same
    text = "".join(c.upper() if rng.random() < 0.5 else c.lower() for c in text)
    return "".join(c + " " * rng.choice([0, 0, 0, 1, 2]) for c in " " + text)


def random_assets(rng, most=15):
    # the ids are all different so repeated assets can be spotted
    # a few of the locations arent text, these can only be picked from all locations
    return [{
        "asset_id": asset_id,
        "name": "".join(rng.choices(string.ascii_letters, k=rng.randint(3, 10))),
        "category": rng.choice(["Electronics", "Furniture"]),
        "value": rng.randint(0, 5000),
        "status": messy(rng, rng.choice(STATUSES)),
        "location": messy(rng, rng.choice(LOCATIONS)) if rng.random() < 0.9 else rng.choice([None, 5]),
    } for asset_id in range(1, rng.randint(0, most) + 1)]


def random_junk(rng):
    return rng.choice([5, "Dell Laptop", None, True, [1, 2], 1.5])


def tidy(text):
    return text.replace(" ", "").lower()


# the assets that arent retired and are in the location
def allowed_assets(assets, location=None):
    allowed = [asset for asset in assets if tidy(asset["status"]) != "retired"]
    if location is not None:
        allowed = [asset for asset in allowed
                   if isinstance(asset["location"], str) and tidy(asset["location"]) == tidy(location)]
    return allowed


class TestPickAssetsRandom(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    # writes the assets with some junk records mixed in
    def write_with_junk(self, rng, assets):
        everything = list(assets)
        for _ in range(rng.randint(0, 5)):
            everything.insert(rng.randint(0, len(everything)), random_junk(rng))
        self.path.write_text(json.dumps({"assets": everything}), encoding="utf-8")

    # the right number should be picked, all of them allowed and none repeated
    def check(self, picked, count, allowed):
        self.assertEqual(len(picked), min(count, len(allowed)))
        self.assertEqual(len({asset["asset_id"] for asset in picked}), len(picked))
        for asset in picked:
            self.assertIn(asset, allowed)

    # R1, random files and numbers with no location
    def test_r1_random_all_locations(self):
        rng = random.Random(1)
        for i in range(200):
            with self.subTest(iteration=i):
                assets, count = random_assets(rng), rng.randint(1, 15)
                self.write_with_junk(rng, assets)
                self.check(pick_assets(count, None, self.path), count, allowed_assets(assets))

    # R2, random files and numbers with a random location
    def test_r2_random_one_location(self):
        rng = random.Random(2)
        for i in range(200):
            with self.subTest(iteration=i):
                assets, count = random_assets(rng), rng.randint(1, 6)
                self.write_with_junk(rng, assets)
                location = rng.choice(LOCATIONS)
                picked = pick_assets(count, messy(rng, location), self.path)
                self.check(picked, count, allowed_assets(assets, location))

    # R3, picks from the same file lots of times, every asset should get a turn
    # the picks are seeded here as well so the result is the same every run
    def test_r3_every_asset_gets_picked(self):
        rng = random.Random(3)
        random.seed(3)
        for i in range(20):
            with self.subTest(iteration=i):
                assets = random_assets(rng, 10)
                self.write_with_junk(rng, assets)
                seen = set()
                for _ in range(100):
                    seen.update(asset["asset_id"] for asset in pick_assets(2, None, self.path))
                self.assertEqual(seen, {asset["asset_id"] for asset in allowed_assets(assets)})

    # R4, random invalid arguments should always give False
    def test_r4_random_invalid_arguments(self):
        rng = random.Random(4)
        self.write_with_junk(rng, random_assets(rng))
        for i in range(200):
            with self.subTest(iteration=i):
                args = {"count": rng.randint(1, 10), "location": rng.choice([None, "Office"]),
                        "file_path": self.path}
                wrong = rng.choice(list(args))
                if wrong == "count":
                    args[wrong] = rng.choice([0, -rng.randint(1, 100), rng.uniform(1, 10), "3", None, True, [3]])
                elif wrong == "location":
                    args[wrong] = rng.choice(["", " " * rng.randint(1, 5), rng.randint(-5, 5), 1.5, True, ["a"]])
                else:
                    args[wrong] = rng.choice([rng.randint(-5, 5), 1.5, ["a.json"], {"path": "a"}])
                self.assertIs(pick_assets(**args), False)

    # R5, random broken file contents should always give False
    def test_r5_random_broken_files(self):
        rng = random.Random(5)
        broken_contents = [
            lambda: "{" + "".join(rng.choices(string.ascii_letters + string.punctuation, k=rng.randint(0, 30))),
            lambda: json.dumps(random_assets(rng)),
            lambda: json.dumps({"items": random_assets(rng)}),
            lambda: json.dumps({"assets": rng.choice([5, "assets", None, True, {"a": 1}])}),
            lambda: json.dumps(rng.choice([5, "text", None, 1.5])),
        ]
        for i in range(200):
            with self.subTest(iteration=i):
                self.path.write_text(rng.choice(broken_contents)(), encoding="utf-8")
                self.assertIs(pick_assets(rng.randint(1, 10), None, self.path), False)


if __name__ == "__main__":
    unittest.main()