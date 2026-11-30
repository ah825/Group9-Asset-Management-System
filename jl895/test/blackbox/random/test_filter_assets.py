# black box testing - random testing
# tool: unittest + random, seeded so the same inputs come up every run
# random asset files and random filters are made, then the result is checked
# against what the user story says should come back

import json
import math
import random
import string
import tempfile
import unittest
from pathlib import Path

from src.filter_assets import filter_assets

CATEGORIES = ["Electronics", "Furniture", "Vehicles", "Office Supplies"]
STATUSES = ["Available", "In Use", "Under Repair", "Retired"]
LOCATIONS = ["Office", "Warehouse", "Main Building", "Store Room"]


def messy(rng, text):
    # randomly changes the capitals and adds spaces, it should still count as the same text
    text = "".join(c.upper() if rng.random() < 0.5 else c.lower() for c in text)
    return " " * rng.randint(0, 2) + text.replace(" ", " " * rng.randint(1, 3)) + " " * rng.randint(0, 2)


def tidy(text):
    return " ".join(text.split()).lower()


def random_asset(rng, asset_id):
    return {
        "asset_id": asset_id,
        "name": "".join(rng.choices(string.ascii_letters, k=rng.randint(3, 10))),
        "category": messy(rng, rng.choice(CATEGORIES)),
        "value": round(rng.uniform(0, 5000), 2),
        "status": messy(rng, rng.choice(STATUSES)),
        "location": messy(rng, rng.choice(LOCATIONS)),
    }


def expected_assets(assets, category, status, location, min_value, max_value):
    # works out which assets should match, straight from the user story
    matches = []
    for asset in assets:
        if category is not None and tidy(asset["category"]) != tidy(category):
            continue
        if status is not None and tidy(asset["status"]) != tidy(status):
            continue
        if location is not None and tidy(asset["location"]) != tidy(location):
            continue
        if min_value is not None and asset["value"] < min_value:
            continue
        if max_value is not None and asset["value"] > max_value:
            continue
        matches.append(asset)
    return matches


class TestFilterAssetsRandom(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # R1, random files with random valid filters, result should be exactly the matching assets in order
    def test_r1_random_valid_filters(self):
        rng = random.Random(1)
        for i in range(200):
            with self.subTest(iteration=i):
                assets = [random_asset(rng, n + 1) for n in range(rng.randint(0, 20))]
                self.write_json({"assets": assets})

                category = messy(rng, rng.choice(CATEGORIES)) if rng.random() < 0.5 else None
                status = messy(rng, rng.choice(STATUSES)) if rng.random() < 0.5 else None
                location = messy(rng, rng.choice(LOCATIONS)) if rng.random() < 0.5 else None
                min_value = round(rng.uniform(0, 2500), 2) if rng.random() < 0.5 else None
                max_value = round(rng.uniform(2500, 5000), 2) if rng.random() < 0.5 else None

                result = filter_assets(category, status, location, min_value, max_value, self.path)
                self.assertEqual(result, expected_assets(assets, category, status, location, min_value, max_value))

    # R2, random invalid filters should always give False
    def test_r2_random_invalid_filters(self):
        rng = random.Random(2)
        self.write_json({"assets": [random_asset(rng, n + 1) for n in range(5)]})
        bad_text = lambda: rng.choice(["", " " * rng.randint(1, 5), rng.randint(-100, 100), [], 1.5, {"a": 1}])
        bad_number = lambda: rng.choice([-rng.uniform(0.01, 1000), float("inf"), float("nan"),
                                         str(rng.randint(0, 100)), True, False, [5]])
        for i in range(200):
            with self.subTest(iteration=i):
                args = {}
                broken = rng.choice(["category", "status", "location", "min_value", "max_value", "range", "file_path"])
                if broken in ("category", "status", "location"):
                    args[broken] = bad_text()
                elif broken in ("min_value", "max_value"):
                    args[broken] = bad_number()
                elif broken == "range":
                    low = rng.uniform(0, 1000)
                    args["min_value"], args["max_value"] = low + rng.uniform(0.01, 1000), low
                else:
                    args["file_path"] = rng.choice([rng.randint(-5, 5), 1.5, ["a.json"], {"path": "a"}])
                if "file_path" not in args:
                    args["file_path"] = self.path
                self.assertIs(filter_assets(**args), False)

    # R3, random broken file contents should always give False
    def test_r3_random_broken_files(self):
        rng = random.Random(3)
        broken_contents = [
            lambda: "{" + "".join(rng.choices(string.ascii_letters + string.punctuation, k=rng.randint(0, 30))),
            lambda: json.dumps([random_asset(rng, 1)]),
            lambda: json.dumps({"items": [random_asset(rng, 1)]}),
            lambda: json.dumps({"assets": rng.choice([5, "assets", None, True, {"a": 1}])}),
            lambda: json.dumps(rng.choice([5, "text", None, 1.5])),
        ]
        for i in range(200):
            with self.subTest(iteration=i):
                self.path.write_text(rng.choice(broken_contents)(), encoding="utf-8")
                self.assertIs(filter_assets(file_path=self.path), False)

    # R4, random junk records mixed in with real ones, only the real matching assets come back
    def test_r4_random_junk_records(self):
        rng = random.Random(4)
        junk = [lambda: rng.randint(-50, 50), lambda: "asset", lambda: None, lambda: [1, 2],
                lambda: {"category": rng.randint(0, 9)}, lambda: {"value": "100"},
                lambda: {"category": "Electronics", "value": rng.choice([-5, float("inf"), "100", None])}]
        for i in range(200):
            with self.subTest(iteration=i):
                good = [random_asset(rng, n + 1) for n in range(rng.randint(0, 10))]
                everything = list(good)
                for _ in range(rng.randint(1, 5)):
                    everything.insert(rng.randint(0, len(everything)), rng.choice(junk)())
                self.path.write_text(json.dumps({"assets": everything}), encoding="utf-8")

                min_value = round(rng.uniform(0, 5000), 2)
                result = filter_assets(min_value=min_value, file_path=self.path)
                self.assertEqual(result, expected_assets(good, None, None, None, min_value, None))
                self.assertTrue(all(isinstance(asset, dict) and math.isfinite(asset["value"]) for asset in result))


if __name__ == "__main__":
    unittest.main()