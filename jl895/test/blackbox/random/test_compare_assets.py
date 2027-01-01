# black box testing - random testing
# tool: unittest + random, seeded so the same inputs come up every run
# random asset files and random ids are made, then the result is checked
# against what the user story says should come back

import json
import random
import string
import tempfile
import unittest
from pathlib import Path

from src.compare_assets import compare_assets

NAMES = ["Dell Laptop", "Desk", "Office Chair"]
CATEGORIES = ["Electronics", "Furniture"]
STATUSES = ["Available", "In Use"]
LOCATIONS = ["Office", "Store Room"]


def messy(rng, text):
    # randomly changes the capitals and adds spaces, it should still count as the same
    text = "".join(c.upper() if rng.random() < 0.5 else c.lower() for c in text)
    return "".join(c + " " * rng.choice([0, 0, 0, 1, 2]) for c in " " + text)


def random_assets(rng, count):
    # the choices are short so two assets often have some details the same
    return [{
        "asset_id": asset_id,
        "name": messy(rng, rng.choice(NAMES)),
        "category": messy(rng, rng.choice(CATEGORIES)),
        "status": messy(rng, rng.choice(STATUSES)),
        "location": messy(rng, rng.choice(LOCATIONS)),
        "value": rng.choice([rng.randint(0, 3), round(rng.uniform(0, 5000), 2)]),
    } for asset_id in rng.sample(range(1, 100), count)]


def random_junk(rng):
    # none of these have a valid id so they should all be skipped
    bad_id = rng.choice([str(rng.randint(1, 99)), float(rng.randint(1, 99)), True, None, [5]])
    return rng.choice([5, "Dell Laptop", None, [1, 2], {"name": "Desk"}, {"asset_id": bad_id, "name": "Desk"}])


def tidy(detail):
    return detail.replace(" ", "").lower() if isinstance(detail, str) else detail


def expected_rows(first, second):
    return [(field, first.get(field), second.get(field), tidy(first.get(field)) == tidy(second.get(field)))
            for field in ("name", "category", "status", "location", "value")]


class TestCompareAssetsRandom(unittest.TestCase):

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

    # R1, two random assets from a random file, every detail and the difference come back
    def test_r1_random_assets(self):
        rng = random.Random(1)
        for i in range(200):
            with self.subTest(iteration=i):
                assets = random_assets(rng, rng.randint(2, 15))
                self.write_with_junk(rng, assets)
                first, second = rng.sample(assets, 2)
                difference = round(max(first["value"], second["value"]) - min(first["value"], second["value"]), 2)
                self.assertEqual(compare_assets(first["asset_id"], second["asset_id"], self.path),
                                 ([], expected_rows(first, second), difference))

    # R2, a random detail is removed and a random value isnt valid, so there is no difference in value
    def test_r2_random_missing_details_and_bad_values(self):
        rng = random.Random(2)
        for i in range(200):
            with self.subTest(iteration=i):
                assets = random_assets(rng, 2)
                del rng.choice(assets)[rng.choice(["name", "category", "status", "location"])]
                rng.choice(assets)["value"] = rng.choice(["90", None, True, float("inf"), -rng.randint(1, 100), [5]])
                self.write_with_junk(rng, assets)
                first, second = assets
                self.assertEqual(compare_assets(first["asset_id"], second["asset_id"], self.path),
                                 ([], expected_rows(first, second), None))

    # R3, random ids where some dont exist, only the missing ids come back
    def test_r3_random_missing_ids(self):
        rng = random.Random(3)
        for i in range(200):
            with self.subTest(iteration=i):
                assets = random_assets(rng, rng.randint(0, 15))
                self.write_with_junk(rng, assets)
                ids = [asset["asset_id"] for asset in assets]
                # ids over 100 are never used in the file
                wanted = [rng.randint(101, 200), rng.choice(ids + [rng.randint(201, 300)])]
                rng.shuffle(wanted)
                self.assertEqual(compare_assets(wanted[0], wanted[1], self.path),
                                 ([asset_id for asset_id in wanted if asset_id not in ids], [], None))

    # R4, random invalid arguments should always give False
    def test_r4_random_invalid_arguments(self):
        rng = random.Random(4)
        assets = random_assets(rng, 10)
        self.path.write_text(json.dumps({"assets": assets}), encoding="utf-8")
        for i in range(200):
            with self.subTest(iteration=i):
                first, second = rng.sample([asset["asset_id"] for asset in assets], 2)
                args = {"first_id": first, "second_id": second, "file_path": self.path}
                wrong = rng.choice(["first_id", "second_id", "same", "file_path"])
                if wrong == "same":
                    args["second_id"] = first
                elif wrong == "file_path":
                    args["file_path"] = rng.choice([rng.randint(-5, 5), 1.5, ["a.json"], {"path": "a"}])
                else:
                    args[wrong] = rng.choice([0, -rng.randint(1, 100), str(first), float(first), True, None, [first]])
                self.assertIs(compare_assets(**args), False)

    # R5, random broken file contents should always give False
    def test_r5_random_broken_files(self):
        rng = random.Random(5)
        broken_contents = [
            lambda: "{" + "".join(rng.choices(string.ascii_letters + string.punctuation, k=rng.randint(0, 30))),
            lambda: json.dumps(random_assets(rng, 3)),
            lambda: json.dumps({"items": random_assets(rng, 3)}),
            lambda: json.dumps({"assets": rng.choice([5, "assets", None, True, {"a": 1}])}),
            lambda: json.dumps(rng.choice([5, "text", None, 1.5])),
        ]
        for i in range(200):
            with self.subTest(iteration=i):
                self.path.write_text(rng.choice(broken_contents)(), encoding="utf-8")
                self.assertIs(compare_assets(rng.randint(1, 50), rng.randint(51, 99), self.path), False)


if __name__ == "__main__":
    unittest.main()