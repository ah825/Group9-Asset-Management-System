# Black-box testing: Random Testing (constrained input space)
# Tool: unittest + random (seeded so results can be repeated)
# The input space is constrained so most random inputs hit interesting behaviour:
# files are built from a random set of used IDs, so the expected free IDs are known
# (every number from 1 to the highest used ID, minus the used ones).

import json
import random
import string
import tempfile
import unittest
from pathlib import Path

from src.available_ids import find_available_ids


def make_asset(asset_id):
    return {"asset_id": asset_id, "name": "Laptop", "category": "Electronics",
            "value": 100.0, "status": "Available", "location": "Office"}


def random_used_ids(rng):
    highest = rng.randint(1, 60)
    return set(rng.sample(range(1, highest + 1), rng.randint(1, highest)))


def expected_free(used_ids):
    return sorted(set(range(1, max(used_ids) + 1)) - used_ids)


def random_broken_record(rng):
    return rng.choice([
        lambda: rng.choice(["junk", 7, None, [1]]),
        lambda: {"name": "Chair"},
        lambda: make_asset(rng.choice([str(rng.randint(1, 99)), float(rng.randint(1, 99)), True, False, None])),
        lambda: make_asset(rng.randint(-50, 0)),
    ])()


class TestFindAvailableIdsRandom(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_assets(self, assets):
        self.path.write_text(json.dumps({"assets": assets}), encoding="utf-8")

    # R1: random used IDs in random order (some repeated) -> the free IDs, file unchanged
    def test_r1_random_used_ids(self):
        rng = random.Random(1)
        for i in range(200):
            with self.subTest(iteration=i):
                used_ids = random_used_ids(rng)
                ids = list(used_ids) + rng.choices(list(used_ids), k=rng.randint(0, 3))
                rng.shuffle(ids)
                self.write_assets([make_asset(asset_id) for asset_id in ids])
                before = self.path.read_text(encoding="utf-8")

                self.assertEqual(find_available_ids(self.path), expected_free(used_ids))
                self.assertEqual(self.path.read_text(encoding="utf-8"), before)

    # R2: random broken records mixed in with valid ones -> broken records are ignored
    def test_r2_random_broken_records_ignored(self):
        rng = random.Random(2)
        for i in range(200):
            with self.subTest(iteration=i):
                used_ids = random_used_ids(rng)
                assets = [make_asset(asset_id) for asset_id in used_ids]
                assets += [random_broken_record(rng) for _ in range(rng.randint(1, 8))]
                rng.shuffle(assets)
                self.write_assets(assets)
                self.assertEqual(find_available_ids(self.path), expected_free(used_ids))

    # R3: random files with only broken records (or none at all) -> []
    def test_r3_random_no_valid_ids(self):
        rng = random.Random(3)
        for i in range(200):
            with self.subTest(iteration=i):
                self.write_assets([random_broken_record(rng) for _ in range(rng.randint(0, 8))])
                self.assertEqual(find_available_ids(self.path), [])

    # R4: random broken file contents -> False
    def test_r4_random_broken_files(self):
        rng = random.Random(4)
        broken_contents = [
            lambda: "{" + "".join(rng.choices(string.ascii_letters + string.digits + " ", k=rng.randint(0, 40))),
            lambda: json.dumps([make_asset(1)]),
            lambda: json.dumps({"items": [make_asset(1)]}),
            lambda: json.dumps({"assets": rng.choice([5, "assets", None, True, {"a": 1}])}),
        ]
        for i in range(200):
            with self.subTest(iteration=i):
                self.path.write_text(rng.choice(broken_contents)(), encoding="utf-8")
                self.assertIs(find_available_ids(self.path), False)

    # R5: random bad paths (wrong type, or a file that does not exist) -> False
    def test_r5_random_bad_paths(self):
        rng = random.Random(5)
        bad_paths = [
            lambda: rng.randint(-100, 100),
            lambda: rng.uniform(-100, 100),
            lambda: rng.choice([True, False]),
            lambda: [str(self.path)],
            lambda: Path(self.temp.name) / ("".join(rng.choices(string.ascii_lowercase, k=rng.randint(1, 10))) + ".json"),
        ]
        for i in range(200):
            with self.subTest(iteration=i):
                self.assertIs(find_available_ids(rng.choice(bad_paths)()), False)


if __name__ == "__main__":
    unittest.main()