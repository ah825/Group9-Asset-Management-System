# black box testing - random testing
# tool: unittest + random, seeded so the same inputs come up every run
# random asset files, file names and details are made, then the csv is read back
# and checked against what the user story says should be in it

import csv
import json
import random
import string
import tempfile
import unittest
from pathlib import Path

from src.export_assets import export_assets

FIELDS = ["asset_id", "name", "category", "value", "status", "location"]


def random_text(rng):
    # printable has commas, quotes and new lines in it, these should all stay in the same column
    return "".join(rng.choices(string.printable + "éñ£", k=rng.randint(0, 12)))


def random_asset(rng):
    asset = {
        "asset_id": rng.randint(1, 9999),
        "name": random_text(rng),
        "category": random_text(rng),
        "value": rng.choice([rng.randint(0, 5000), round(rng.uniform(0, 5000), 2)]),
        "status": rng.choice(["Available", "In Use"]),
        "location": random_text(rng),
    }
    # some of the details are removed or set to None, these should be left blank
    for field in FIELDS:
        chance = rng.random()
        if chance < 0.1:
            del asset[field]
        elif chance < 0.2:
            asset[field] = None
    return asset


def random_junk(rng):
    return rng.choice([5, "Dell Laptop", None, True, [1, 2], 1.5])


def random_name(rng):
    # starts and ends with a letter so the spaces around it can be tested separately
    middle = "".join(rng.choices(string.ascii_letters + string.digits + " -_.,()&'é", k=rng.randint(0, 10)))
    return rng.choice(string.ascii_letters) + middle + rng.choice(string.ascii_letters)


# types the name in different ways that should all make the same file
def typed_name(rng, name):
    return rng.choice(["", "  "]) + name + rng.choice(["", ".csv", ".CSV", " .Csv"]) + rng.choice(["", " "])


# None means every detail, otherwise some of them in a random order
def random_fields(rng):
    return rng.choice([None, rng.sample(FIELDS, rng.randint(1, 6)), tuple(rng.sample(FIELDS, rng.randint(1, 6)))])


def expected_rows(assets, fields):
    fields = list(fields or FIELDS)
    return [fields] + [["" if asset.get(field) is None else str(asset[field]) for field in fields]
                       for asset in assets]


class TestExportAssetsRandom(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.folder = Path(self.temp.name)
        self.path = self.folder / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    # writes the assets with some junk records mixed in
    def write_with_junk(self, rng, assets):
        everything = list(assets)
        for _ in range(rng.randint(0, 5)):
            everything.insert(rng.randint(0, len(everything)), random_junk(rng))
        self.path.write_text(json.dumps({"assets": everything}), encoding="utf-8")

    def read_csv(self, csv_path):
        with csv_path.open(newline="", encoding="utf-8-sig") as file:
            return list(csv.reader(file))

    # the csv files in the folder, they are deleted after so the next random one starts again
    def take_csv_names(self):
        names = [csv_path.name for csv_path in self.folder.glob("*.csv")]
        for name in names:
            (self.folder / name).unlink()
        return names

    # R1, random assets, details and file names, the csv should have the right rows in it
    def test_r1_random_exports(self):
        rng = random.Random(1)
        for i in range(200):
            with self.subTest(iteration=i):
                assets = [random_asset(rng) for _ in range(rng.randint(1, 15))]
                self.write_with_junk(rng, assets)
                name, fields = random_name(rng), random_fields(rng)
                csv_path = self.folder / f"{name}.csv"
                self.assertEqual(export_assets(typed_name(rng, name), fields, rng.choice([True, False]), self.path),
                                 (len(assets), csv_path))
                self.assertEqual(self.read_csv(csv_path), expected_rows(assets, fields))
                self.assertEqual(self.take_csv_names(), [f"{name}.csv"])

    # R2, the file already exists, it should only change when replace is True
    def test_r2_random_existing_files(self):
        rng = random.Random(2)
        for i in range(200):
            with self.subTest(iteration=i):
                assets = [random_asset(rng) for _ in range(rng.randint(1, 5))]
                self.write_with_junk(rng, assets)
                name, fields, replace = random_name(rng), random_fields(rng), rng.choice([True, False])
                csv_path = self.folder / f"{name}.csv"
                old = "old" * rng.randint(1, 500)
                csv_path.write_text(old, encoding="utf-8")
                result = export_assets(typed_name(rng, name), fields, replace, self.path)
                if replace:
                    self.assertEqual(result, (len(assets), csv_path))
                    self.assertEqual(self.read_csv(csv_path), expected_rows(assets, fields))
                else:
                    self.assertIsNone(result)
                    self.assertEqual(csv_path.read_text(encoding="utf-8"), old)
                self.take_csv_names()

    # R3, files with only junk or nothing in them, no csv should be made
    def test_r3_random_nothing_to_export(self):
        rng = random.Random(3)
        for i in range(200):
            with self.subTest(iteration=i):
                self.write_with_junk(rng, [])
                name = random_name(rng)
                self.assertEqual(export_assets(typed_name(rng, name), random_fields(rng), False, self.path),
                                 (0, self.folder / f"{name}.csv"))
                self.assertEqual(self.take_csv_names(), [])

    # R4, random invalid arguments should always give False and not make a csv
    def test_r4_random_invalid_arguments(self):
        rng = random.Random(4)
        self.write_with_junk(rng, [random_asset(rng) for _ in range(5)])
        for i in range(200):
            with self.subTest(iteration=i):
                name = random_name(rng)
                args = {"file_name": name, "fields": random_fields(rng), "file_path": self.path}
                wrong = rng.choice(list(args))
                if wrong == "file_name":
                    place = rng.randint(0, len(name))
                    bad_name = name[:place] + rng.choice('<>:"/\\|?*') + name[place:]
                    args[wrong] = rng.choice([bad_name, bad_name, "", " " * rng.randint(1, 5), ".csv", None, 5])
                elif wrong == "fields":
                    field = rng.choice(FIELDS)
                    args[wrong] = rng.choice([[], (), field, [field, field], [field, "price"], [field.upper()],
                                              [field, None], 5, {field: 1}])
                else:
                    args[wrong] = rng.choice([rng.randint(-5, 5), 1.5, ["a.json"], {"path": "a"}])
                self.assertIs(export_assets(**args), False)
                self.assertEqual(self.take_csv_names(), [])

    # R5, random broken file contents should always give False and not make a csv
    def test_r5_random_broken_files(self):
        rng = random.Random(5)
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
                self.assertIs(export_assets(random_name(rng), random_fields(rng), True, self.path), False)
                self.assertEqual(self.take_csv_names(), [])


if __name__ == "__main__":
    unittest.main()