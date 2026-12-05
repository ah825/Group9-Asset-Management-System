# Black-box testing: Random Testing (constrained input space)
# Tool: unittest + random (seeded so results can be repeated)
# The input space is constrained so most random inputs hit interesting behaviour:
# files are built from known groups of matching assets written with random capitals and spaces,
# so the expected duplicates are known without re-implementing the function.

import json
import random
import string
import tempfile
import unittest
from pathlib import Path

from src.find_duplicates import find_duplicate_assets


CATEGORIES = ["Electronics", "Furniture", "Vehicles", "Property"]
LOCATIONS = ["Office", "Lab", "Warehouse", "Home Office"]


def messy(rng, text):
    # Same text once spaces and capitals are ignored, but written differently each time
    result = rng.choice(["", " ", "  ", "\t"])
    for char in text:
        if char == " ":
            result += rng.choice(["", " ", "   ", "\t"])
        else:
            result += char.upper() if rng.random() < 0.5 else char.lower()
    return result + rng.choice(["", " ", "\n"])


def make_asset(asset_id, name, category, location):
    return {"asset_id": asset_id, "name": name, "category": category,
            "value": 100.0, "status": "Available", "location": location}


def random_groups(rng, copies_low, copies_high):
    # Each group has a different name ("Asset 0", "Asset 1", ...), so groups never match each other
    entries = []
    next_id = 1
    for group in range(rng.randint(1, 8)):
        name, category, location = f"Asset {group}", rng.choice(CATEGORIES), rng.choice(LOCATIONS)
        for _ in range(rng.randint(copies_low, copies_high)):
            asset = make_asset(next_id, messy(rng, name), messy(rng, category), messy(rng, location))
            entries.append((group, asset))
            next_id += 1
    rng.shuffle(entries)
    return entries


class TestFindDuplicateAssetsRandom(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    # R1: random groups of 1-4 matching assets in random order -> every group of 2+ returned, file unchanged
    def test_r1_random_duplicate_groups(self):
        rng = random.Random(1)
        for i in range(200):
            with self.subTest(iteration=i):
                entries = random_groups(rng, 1, 4)
                self.path.write_text(json.dumps({"assets": [asset for _, asset in entries]}), encoding="utf-8")
                before = self.path.read_text(encoding="utf-8")

                # Expected: groups in the order their first asset appears, only groups with 2 or more
                order, groups = [], {}
                for group, asset in entries:
                    if group not in groups:
                        groups[group] = []
                        order.append(group)
                    groups[group].append(asset)
                expected = [groups[group] for group in order if len(groups[group]) > 1]

                self.assertEqual(find_duplicate_assets(self.path), expected)
                self.assertEqual(self.path.read_text(encoding="utf-8"), before)

    # R2: random files where every asset is different -> []
    def test_r2_random_no_duplicates(self):
        rng = random.Random(2)
        for i in range(200):
            with self.subTest(iteration=i):
                entries = random_groups(rng, 1, 1)
                self.path.write_text(json.dumps({"assets": [asset for _, asset in entries]}), encoding="utf-8")
                self.assertEqual(find_duplicate_assets(self.path), [])

    # R3: random broken records mixed around one duplicate pair -> only the pair is returned
    def test_r3_random_broken_records_skipped(self):
        rng = random.Random(3)
        broken_records = [
            lambda: rng.choice(["junk", 7, None, ["Desk"]]),
            lambda: {"asset_id": 99, "name": "Desk", "category": "Furniture"},
            lambda: make_asset(99, rng.choice([5, None, ["Desk"]]), "Furniture", "Office"),
            lambda: make_asset(99, "Desk", "Furniture", rng.choice(["", "   ", "\t"])),
        ]
        for i in range(200):
            with self.subTest(iteration=i):
                first = make_asset(1, "Dell Laptop", "Electronics", "Office")
                second = make_asset(2, messy(rng, "Dell Laptop"), messy(rng, "Electronics"), messy(rng, "Office"))
                assets = [rng.choice(broken_records)() for _ in range(rng.randint(1, 6))]
                assets.insert(rng.randint(0, len(assets)), first)
                assets.insert(rng.randint(assets.index(first) + 1, len(assets)), second)
                self.path.write_text(json.dumps({"assets": assets}), encoding="utf-8")
                self.assertEqual(find_duplicate_assets(self.path), [[first, second]])

    # R4: random broken file contents -> False
    def test_r4_random_broken_files(self):
        rng = random.Random(4)
        asset = make_asset(1, "Desk", "Furniture", "Office")
        broken_contents = [
            lambda: "{" + "".join(rng.choices(string.ascii_letters + string.digits + " ", k=rng.randint(0, 40))),
            lambda: json.dumps([asset, asset]),
            lambda: json.dumps({"items": [asset, asset]}),
            lambda: json.dumps({"assets": rng.choice([5, "assets", None, True, {"a": 1}])}),
        ]
        for i in range(200):
            with self.subTest(iteration=i):
                self.path.write_text(rng.choice(broken_contents)(), encoding="utf-8")
                self.assertIs(find_duplicate_assets(self.path), False)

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
                self.assertIs(find_duplicate_assets(rng.choice(bad_paths)()), False)


if __name__ == "__main__":
    unittest.main()