# black box testing - random testing
# tool: unittest + random, seeded so the same inputs come up every run
# random asset files and random searches are made, then the result is checked
# against what the user story says should come back

import json
import random
import string
import tempfile
import unittest
from pathlib import Path

from src.search_assets import search_assets

WORDS = ["Dell", "Laptop", "Desk", "Chair", "Monitor", "Office", "Printer", "Van", "Phone", "Lamp"]


def messy(rng, text):
    # randomly changes the capitals and adds spaces, it should still match the same
    text = "".join(c.upper() if rng.random() < 0.5 else c.lower() for c in text)
    text = text.replace(" ", " " * rng.randint(1, 3))
    return " " * rng.randint(0, 2) + text + " " * rng.randint(0, 2)


def random_asset(rng):
    return {
        "asset_id": rng.randint(1, 30),
        "name": messy(rng, " ".join(rng.choices(WORDS, k=rng.randint(1, 3)))),
        "category": "Electronics",
        "value": round(rng.uniform(0, 5000), 2),
        "status": "Available",
        "location": "Office",
    }


def tidy(text):
    return " ".join(text.split()).lower()


class TestSearchAssetsRandom(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # R1, random name searches with junk records mixed in, only the names that contain the search come back
    def test_r1_random_name_searches(self):
        rng = random.Random(1)
        for i in range(200):
            with self.subTest(iteration=i):
                assets = [random_asset(rng) for _ in range(rng.randint(0, 15))]
                junk = [rng.choice([5, "Dell Laptop", None, {"asset_id": 1}, {"name": 5}]) for _ in range(rng.randint(0, 4))]
                everything = assets + junk
                rng.shuffle(everything)
                self.write_json({"assets": everything})

                if assets and rng.random() < 0.7:
                    # part of a real name, so there is at least one match
                    name = tidy(rng.choice(assets)["name"])
                    start = rng.randint(0, len(name) - 1)
                    query = messy(rng, name[start:rng.randint(start + 1, len(name))])
                else:
                    query = "".join(rng.choices(string.ascii_letters, k=rng.randint(1, 6)))
                if query.strip() == "":
                    query = "a"

                expected = [asset for asset in everything if asset in assets and tidy(query) in tidy(asset["name"])]
                self.assertEqual(search_assets(query, "name", self.path), expected)

    # R2, random id searches with junk ids mixed in, only whole number ids that match come back
    def test_r2_random_id_searches(self):
        rng = random.Random(2)
        for i in range(200):
            with self.subTest(iteration=i):
                assets = [random_asset(rng) for _ in range(rng.randint(0, 15))]
                for asset in assets:
                    if rng.random() < 0.2:
                        asset["asset_id"] = rng.choice([str(asset["asset_id"]), float(asset["asset_id"]), True, None])
                self.write_json({"assets": assets})

                wanted = rng.randint(1, 30)
                query = " " * rng.randint(0, 2) + str(wanted) + " " * rng.randint(0, 2)
                expected = [asset for asset in assets if type(asset["asset_id"]) is int and asset["asset_id"] == wanted]
                self.assertEqual(search_assets(query, "asset_id", self.path), expected)

    # R3, random invalid arguments should always give False
    def test_r3_random_invalid_arguments(self):
        rng = random.Random(3)
        self.write_json({"assets": [random_asset(rng) for _ in range(5)]})
        for i in range(200):
            with self.subTest(iteration=i):
                args = {"query": "dell", "search_by": "name", "file_path": self.path}
                broken = rng.choice(["search_by", "query", "id", "file_path"])
                if broken == "search_by":
                    args["search_by"] = rng.choice(["category", "", "Name", " name", rng.randint(-5, 5), None, ["name"]])
                elif broken == "query":
                    args["query"] = rng.choice(["", " " * rng.randint(1, 5), rng.randint(-5, 5), None, 1.5, ["dell"]])
                elif broken == "id":
                    args["search_by"] = "asset_id"
                    args["query"] = rng.choice(["0", str(-rng.randint(1, 50)), str(rng.uniform(1, 50)),
                                                "".join(rng.choices(string.ascii_letters, k=rng.randint(1, 5)))])
                else:
                    args["file_path"] = rng.choice([rng.randint(-5, 5), 1.5, ["a.json"], {"path": "a"}])
                self.assertIs(search_assets(**args), False)

    # R4, random broken file contents should always give False
    def test_r4_random_broken_files(self):
        rng = random.Random(4)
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
                self.assertIs(search_assets("dell", "name", self.path), False)


if __name__ == "__main__":
    unittest.main()