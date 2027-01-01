# black box testing - random testing
# tool: unittest + random, seeded so the same inputs come up every run
# random asset files and random categories are made, then the result is checked
# against what the user story says should come back

import json
import random
import string
import tempfile
import unittest
from pathlib import Path

from src.highest_lowest_assets import highest_lowest_assets

CATEGORIES = ["Electronics", "Furniture", "Vehicles", "Office Supplies"]


def messy(rng, text):
    # randomly changes the capitals and adds spaces, it should still match the same
    text = "".join(c.upper() if rng.random() < 0.5 else c.lower() for c in text)
    return "".join(c + " " * rng.choice([0, 0, 0, 1, 2]) for c in " " + text)


def random_assets(rng):
    # the limit is sometimes small so there are lots of assets with the same value
    limit = rng.choice([3, 5000])
    return [{
        "asset_id": asset_id,
        "name": "".join(rng.choices(string.ascii_letters, k=rng.randint(3, 10))),
        "category": messy(rng, rng.choice(CATEGORIES)),
        "value": rng.choice([rng.randint(0, limit), round(rng.uniform(0, limit), 2)]),
        "status": "Available",
        "location": "Office",
    } for asset_id in range(1, rng.randint(0, 15) + 1)]


def random_junk(rng):
    # none of these have a valid value so they should all be skipped
    bad_value = rng.choice(["9000", None, True, float("inf"), float("nan"), -rng.randint(1, 100), [5]])
    return rng.choice([5, "Dell Laptop", None, [1, 2], {"category": "Furniture"},
                       {"category": "Electronics", "value": bad_value}])


def tidy(text):
    return text.replace(" ", "").lower()


def expected_result(assets):
    values = [asset["value"] for asset in assets]
    return ([asset for asset in assets if asset["value"] == max(values)],
            [asset for asset in assets if asset["value"] == min(values)])


class TestHighestLowestAssetsRandom(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    # writes the assets with some junk records mixed in, the assets stay in the same order
    def write_with_junk(self, rng, assets):
        everything = list(assets)
        for _ in range(rng.randint(0, 5)):
            everything.insert(rng.randint(0, len(everything)), random_junk(rng))
        self.path.write_text(json.dumps({"assets": everything}), encoding="utf-8")

    # R1, random files with no category, the highest and lowest of all the assets come back
    def test_r1_random_all_assets(self):
        rng = random.Random(1)
        for i in range(200):
            with self.subTest(iteration=i):
                assets = random_assets(rng)
                self.write_with_junk(rng, assets)
                self.assertEqual(highest_lowest_assets(None, self.path), expected_result(assets))

    # R2, random files with a random category, only assets in that category are checked
    def test_r2_random_one_category(self):
        rng = random.Random(2)
        for i in range(200):
            with self.subTest(iteration=i):
                assets = random_assets(rng)
                self.write_with_junk(rng, assets)
                category = rng.choice(CATEGORIES)
                matching = [asset for asset in assets if tidy(asset["category"]) == tidy(category)]
                self.assertEqual(highest_lowest_assets(messy(rng, category), self.path), expected_result(matching))

    # R3, random invalid arguments should always give False
    def test_r3_random_invalid_arguments(self):
        rng = random.Random(3)
        self.path.write_text(json.dumps({"assets": random_assets(rng)}), encoding="utf-8")
        for i in range(200):
            with self.subTest(iteration=i):
                args = {"category": rng.choice([None, "Furniture"]), "file_path": self.path}
                if rng.random() < 0.5:
                    args["category"] = rng.choice(["", " " * rng.randint(1, 5), rng.randint(-5, 5), 1.5, True, ["a"]])
                else:
                    args["file_path"] = rng.choice([rng.randint(-5, 5), 1.5, ["a.json"], {"path": "a"}])
                self.assertIs(highest_lowest_assets(**args), False)

    # R4, random broken file contents should always give False
    def test_r4_random_broken_files(self):
        rng = random.Random(4)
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
                self.assertIs(highest_lowest_assets(None, self.path), False)


if __name__ == "__main__":
    unittest.main()