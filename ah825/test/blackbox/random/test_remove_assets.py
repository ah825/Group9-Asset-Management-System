# Black-box testing: Random Testing (constrained input space)
# Tool: unittest + random (seeded so results can be repeated)

import json
import random
import string
import tempfile
import unittest
from pathlib import Path

from src.remove_asset import remove_asset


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


def random_file(rng, minimum=1):
    ids = rng.sample(range(1, 1000), rng.randint(minimum, 15))
    return ids, [random_asset(rng, asset_id) for asset_id in ids]


class TestRemoveAssetRandom(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def read_text(self):
        return self.path.read_text(encoding="utf-8")

    # R1: remove a random existing asset -> True, only that asset is gone
    def test_r1_random_existing_ids(self):
        rng = random.Random(1)
        for i in range(200):
            with self.subTest(iteration=i):
                ids, assets = random_file(rng)
                self.path.write_text(json.dumps({"assets": assets}), encoding="utf-8")

                position = rng.randrange(len(assets))
                expected = assets[:position] + assets[position + 1:]

                self.assertIs(remove_asset(ids[position], self.path), True)
                self.assertEqual(json.loads(self.read_text())["assets"], expected)

    # R2: random valid IDs that are not in the file -> False, file unchanged
    def test_r2_random_unknown_ids(self):
        rng = random.Random(2)
        for i in range(200):
            with self.subTest(iteration=i):
                ids, assets = random_file(rng, minimum=0)
                self.path.write_text(json.dumps({"assets": assets}), encoding="utf-8")
                before = self.read_text()

                unknown_id = rng.choice([n for n in range(1, 1100) if n not in ids])
                self.assertIs(remove_asset(unknown_id, self.path), False)
                self.assertEqual(self.read_text(), before)

    # R3: random invalid IDs (zero, negative, bool, float, text, None, list) -> False, file unchanged
    def test_r3_random_invalid_ids(self):
        rng = random.Random(3)
        bad_ids = [
            lambda: 0,
            lambda: -rng.randint(1, 1000),
            lambda: rng.choice([True, False]),
            lambda: float(rng.randint(1, 1000)),
            lambda: str(rng.randint(1, 1000)),
            lambda: None,
            lambda: [rng.randint(1, 1000)],
        ]
        for i in range(200):
            with self.subTest(iteration=i):
                ids, assets = random_file(rng)
                self.path.write_text(json.dumps({"assets": assets}), encoding="utf-8")
                before = self.read_text()

                self.assertIs(remove_asset(rng.choice(bad_ids)(), self.path), False)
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

                self.assertIs(remove_asset(1, self.path), False)
                self.assertEqual(self.read_text(), content)


if __name__ == "__main__":
    unittest.main()