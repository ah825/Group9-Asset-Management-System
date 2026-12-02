# Black-box testing: Random Testing (constrained input space)
# Tool: unittest + random (seeded so results can be repeated)

import json
import random
import string
import tempfile
import unittest
from pathlib import Path

from src.edit_asset import edit_asset


def random_text(rng):
    return "".join(rng.choices(string.ascii_letters + " ", k=rng.randint(1, 12))).strip() or "x"


def random_asset(rng, asset_id):
    return {
        "asset_id": asset_id,
        "name": random_text(rng),
        "category": random_text(rng),
        "value": round(rng.uniform(0, 5000), 2),
        "status": random_text(rng),
        "location": random_text(rng),
    }


def break_asset(rng, asset):
    broken = dict(asset)
    choice = rng.randint(0, 5)
    if choice == 0:
        broken["value"] = -rng.uniform(1, 1000)
    elif choice == 1:
        broken["name"] = " " * rng.randint(0, 3)
    elif choice == 2:
        broken["asset_id"] = rng.choice([0, -rng.randint(1, 100), "1", None])
    elif choice == 3:
        del broken[rng.choice(list(broken))]
    elif choice == 4:
        broken["value"] = rng.choice([float("inf"), float("nan"), "100"])
    else:
        return rng.choice(["asset", 42, None, [asset]])
    return broken


class TestEditAssetRandom(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def read_text(self):
        return self.path.read_text(encoding="utf-8")

    # R1: random files and random valid edits of an existing asset -> True, only that asset changes
    def test_r1_random_valid_edits(self):
        rng = random.Random(1)
        for i in range(200):
            with self.subTest(iteration=i):
                ids = rng.sample(range(1, 1000), rng.randint(1, 15))
                assets = [random_asset(rng, asset_id) for asset_id in ids]
                self.path.write_text(json.dumps({"assets": assets}), encoding="utf-8")

                position = rng.randrange(len(assets))
                new_asset = random_asset(rng, assets[position]["asset_id"])
                expected = list(assets)
                expected[position] = new_asset

                self.assertIs(edit_asset(new_asset, self.path), True)
                self.assertEqual(json.loads(self.read_text())["assets"], expected)

    # R2: random valid edits of an ID that is not in the file -> False, file unchanged
    def test_r2_random_unknown_ids(self):
        rng = random.Random(2)
        for i in range(200):
            with self.subTest(iteration=i):
                ids = rng.sample(range(1, 1000), rng.randint(0, 15))
                assets = [random_asset(rng, asset_id) for asset_id in ids]
                self.path.write_text(json.dumps({"assets": assets}), encoding="utf-8")
                before = self.read_text()

                unknown_id = rng.choice([n for n in range(1, 1100) if n not in ids])
                self.assertIs(edit_asset(random_asset(rng, unknown_id), self.path), False)
                self.assertEqual(self.read_text(), before)

    # R3: random invalid edited assets -> False, file unchanged
    def test_r3_random_invalid_assets(self):
        rng = random.Random(3)
        for i in range(200):
            with self.subTest(iteration=i):
                ids = rng.sample(range(1, 1000), rng.randint(1, 15))
                assets = [random_asset(rng, asset_id) for asset_id in ids]
                self.path.write_text(json.dumps({"assets": assets}), encoding="utf-8")
                before = self.read_text()

                target = rng.choice(assets)
                bad_asset = break_asset(rng, random_asset(rng, target["asset_id"]))
                self.assertIs(edit_asset(bad_asset, self.path), False)
                self.assertEqual(self.read_text(), before)

    # R4: random broken file contents -> False, file unchanged
    def test_r4_random_broken_files(self):
        rng = random.Random(4)
        broken_contents = [
            lambda: "".join(rng.choices(string.ascii_letters + string.digits + string.punctuation + " ", k=rng.randint(0, 40))),
            lambda: json.dumps([random_asset(rng, 1)]),
            lambda: json.dumps({"items": [random_asset(rng, 1)]}),
            lambda: json.dumps({"assets": rng.choice([5, "assets", None, True])}),
            lambda: json.dumps({"assets": [rng.choice(["junk", 7, None]), random_asset(rng, 1)]}),
            lambda: json.dumps({"assets": [{"name": random_text(rng)}, random_asset(rng, 1)]}),
        ]
        for i in range(200):
            with self.subTest(iteration=i):
                content = rng.choice(broken_contents)()
                self.path.write_text(content, encoding="utf-8")

                self.assertIs(edit_asset(random_asset(rng, 1), self.path), False)
                self.assertEqual(self.read_text(), content)


if __name__ == "__main__":
    unittest.main()