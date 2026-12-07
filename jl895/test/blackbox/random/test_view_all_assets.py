# black box testing - random testing
# tool: unittest + random, seeded so the same inputs come up every run
# random asset files and random sort options are made, then the result is checked
# against what the user story says should come back

import json
import random
import string
import tempfile
import unittest
from pathlib import Path

from src.view_all_assets import view_all_assets

NUMBER_FIELDS = ["asset_id", "value"]
TEXT_FIELDS = ["name", "category", "status", "location"]
CATEGORIES = ["Electronics", "Furniture", "Vehicles", "Office Supplies"]
STATUSES = ["Available", "In Use", "Under Repair", "Retired"]
LOCATIONS = ["Office", "Warehouse", "Main Building", "Store Room"]


def messy(rng, text):
    # randomly changes the capitals and adds spaces at the ends, it should still sort the same
    text = "".join(c.upper() if rng.random() < 0.5 else c.lower() for c in text)
    return " " * rng.randint(0, 2) + text + " " * rng.randint(0, 2)


def random_asset(rng):
    return {
        "asset_id": rng.randint(1, 50),
        "name": "".join(rng.choices(string.ascii_letters, k=rng.randint(3, 10))),
        "category": messy(rng, rng.choice(CATEGORIES)),
        "value": round(rng.uniform(0, 5000), 2),
        "status": messy(rng, rng.choice(STATUSES)),
        "location": messy(rng, rng.choice(LOCATIONS)),
    }


def sort_value(asset, field):
    if field in NUMBER_FIELDS:
        return asset[field]
    return asset[field].strip().lower()


class TestViewAllAssetsRandom(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    def check_order(self, assets, field, descending):
        for first, second in zip(assets, assets[1:]):
            if descending:
                self.assertGreaterEqual(sort_value(first, field), sort_value(second, field))
            else:
                self.assertLessEqual(sort_value(first, field), sort_value(second, field))

    # R1, random files with random sort options, every asset should come back in the right order
    def test_r1_random_valid_sorts(self):
        rng = random.Random(1)
        for i in range(200):
            with self.subTest(iteration=i):
                assets = [random_asset(rng) for _ in range(rng.randint(0, 20))]
                self.write_json({"assets": assets})
                field = rng.choice(NUMBER_FIELDS + TEXT_FIELDS)
                descending = rng.choice([True, False])

                result = view_all_assets(field, descending, self.path)
                self.assertCountEqual(result, assets)
                self.check_order(result, field, descending)

    # R2, random invalid arguments should always give False
    def test_r2_random_invalid_arguments(self):
        rng = random.Random(2)
        self.write_json({"assets": [random_asset(rng) for _ in range(5)]})
        for i in range(200):
            with self.subTest(iteration=i):
                args = {"file_path": self.path}
                broken = rng.choice(["sort_by", "descending", "file_path"])
                if broken == "sort_by":
                    # the ! means it can never be a real field
                    word = "".join(rng.choices(string.ascii_lowercase, k=rng.randint(0, 8))) + "!"
                    args["sort_by"] = rng.choice([word, "", " value ", "NAME", rng.randint(-5, 5), None, ["name"]])
                elif broken == "descending":
                    args["descending"] = rng.choice([rng.randint(-5, 5), "True", "", None, 1.5, []])
                else:
                    args["file_path"] = rng.choice([rng.randint(-5, 5), 1.5, ["a.json"], {"path": "a"}])
                self.assertIs(view_all_assets(**args), False)

    # R3, random broken file contents should always give False
    def test_r3_random_broken_files(self):
        rng = random.Random(3)
        broken_contents = [
            lambda: "{" + "".join(rng.choices(string.ascii_letters + string.punctuation, k=rng.randint(0, 30))),
            lambda: json.dumps([random_asset(rng)]),
            lambda: json.dumps({"items": [random_asset(rng)]}),
            lambda: json.dumps({"assets": rng.choice([5, "assets", None, True, {"a": 1}])}),
            lambda: json.dumps(rng.choice([5, "text", None, 1.5])),
        ]
        for i in range(200):
            with self.subTest(iteration=i):
                self.path.write_text(rng.choice(broken_contents)(), encoding="utf-8")
                self.assertIs(view_all_assets(file_path=self.path), False)

    # R4, random junk mixed in, junk is skipped and assets with a bad value go at the end
    def test_r4_random_junk_records(self):
        rng = random.Random(4)
        for i in range(200):
            with self.subTest(iteration=i):
                field = rng.choice(NUMBER_FIELDS + TEXT_FIELDS)
                descending = rng.choice([True, False])
                good = [random_asset(rng) for _ in range(rng.randint(0, 10))]
                bad = [random_asset(rng) for _ in range(rng.randint(0, 5))]
                for asset in bad:
                    if field in NUMBER_FIELDS:
                        asset[field] = rng.choice(["100", None, True, float("inf"), [5]])
                    else:
                        asset[field] = rng.choice(["", "   ", None, 5, True, ["a"]])
                    if rng.random() < 0.3:
                        del asset[field]
                junk = [rng.choice([5, "asset", None, [1, 2], 1.5]) for _ in range(rng.randint(0, 5))]

                everything = good + bad + junk
                rng.shuffle(everything)
                self.write_json({"assets": everything})

                result = view_all_assets(field, descending, self.path)
                self.assertCountEqual(result[:len(good)], good)
                self.check_order(result[:len(good)], field, descending)
                # the bad ones stay in the order they are in the file
                self.assertEqual(result[len(good):], [asset for asset in everything if asset in bad])


if __name__ == "__main__":
    unittest.main()