# Black-box testing: Random Testing (constrained input space)
# Tool: unittest + random (seeded so results can be repeated)
# The input space is constrained so most random inputs hit interesting behaviour:
# files mix standard statuses (written with random capitals and spaces) with random unknown words,
# so which assets should be returned is known without re-implementing the function.
# Expected result is given by each test's assert. Actual result: all tests passed.

import json
import random
import string
import tempfile
import unittest
from pathlib import Path

from src.unrecognised_statuses import find_unrecognised_statuses


STANDARD = ["Available", "In Use", "In Repair", "Retired"]
STANDARD_CLEANED = ["available", "inuse", "inrepair", "retired"]


def messy(rng, text):
    # Same status once spaces and capitals are ignored, but written differently each time
    result = rng.choice(["", " ", "\t"])
    for char in text:
        if char == " ":
            result += rng.choice(["", " ", "  "])
        else:
            result += char.upper() if rng.random() < 0.5 else char.lower()
    return result + rng.choice(["", " ", "\n"])


def unknown_word(rng):
    word = "".join(rng.choices(string.ascii_letters + " ", k=rng.randint(1, 12)))
    if "".join(word.split()).lower() in STANDARD_CLEANED or not word.strip():
        word = "x" + word
    return word


def make_asset(asset_id, status):
    return {"asset_id": asset_id, "name": "Laptop", "category": "Electronics",
            "value": 100.0, "status": status, "location": "Office"}


class TestFindUnrecognisedStatusesRandom(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_assets(self, assets):
        self.path.write_text(json.dumps({"assets": assets}), encoding="utf-8")

    # R1: random mix of standard and unknown statuses -> exactly the unknown ones, in order, file unchanged
    def test_r1_random_mixed_statuses(self):
        rng = random.Random(1)
        for i in range(200):
            with self.subTest(iteration=i):
                assets, expected = [], []
                for asset_id in range(1, rng.randint(1, 15) + 1):
                    if rng.random() < 0.5:
                        assets.append(make_asset(asset_id, messy(rng, rng.choice(STANDARD))))
                    else:
                        asset = make_asset(asset_id, unknown_word(rng))
                        assets.append(asset)
                        expected.append(asset)
                self.write_assets(assets)
                before = self.path.read_text(encoding="utf-8")
                self.assertEqual(find_unrecognised_statuses(self.path), expected)
                self.assertEqual(self.path.read_text(encoding="utf-8"), before)

    # R2: random files with only standard statuses -> []
    def test_r2_random_all_standard(self):
        rng = random.Random(2)
        for i in range(200):
            with self.subTest(iteration=i):
                self.write_assets([make_asset(n, messy(rng, rng.choice(STANDARD))) for n in range(rng.randint(0, 15))])
                self.assertEqual(find_unrecognised_statuses(self.path), [])

    # R3: random broken records mixed around one unknown status -> only that asset is returned
    def test_r3_random_broken_records_skipped(self):
        rng = random.Random(3)
        broken_records = [
            lambda: rng.choice(["junk", 7, None, ["busy"]]),
            lambda: {"asset_id": 99, "name": "Chair"},
            lambda: make_asset(99, rng.choice([5, None, True, ["busy"], {"status": "busy"}])),
        ]
        for i in range(200):
            with self.subTest(iteration=i):
                target = make_asset(1, unknown_word(rng))
                assets = [rng.choice(broken_records)() for _ in range(rng.randint(1, 8))]
                assets.insert(rng.randint(0, len(assets)), target)
                self.write_assets(assets)
                self.assertEqual(find_unrecognised_statuses(self.path), [target])

    # R4: random broken file contents -> False
    def test_r4_random_broken_files(self):
        rng = random.Random(4)
        asset = make_asset(1, "busy")
        broken_contents = [
            lambda: "{" + "".join(rng.choices(string.ascii_letters + string.digits + " ", k=rng.randint(0, 40))),
            lambda: json.dumps([asset]),
            lambda: json.dumps({"items": [asset]}),
            lambda: json.dumps({"assets": rng.choice([5, "assets", None, True, {"a": 1}])}),
        ]
        for i in range(200):
            with self.subTest(iteration=i):
                self.path.write_text(rng.choice(broken_contents)(), encoding="utf-8")
                self.assertIs(find_unrecognised_statuses(self.path), False)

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
                self.assertIs(find_unrecognised_statuses(rng.choice(bad_paths)()), False)


if __name__ == "__main__":
    unittest.main()