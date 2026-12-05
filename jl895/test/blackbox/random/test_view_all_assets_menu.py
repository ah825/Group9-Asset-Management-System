# black box testing - random testing
# tool: unittest + random, seeded so the same inputs come up every run
# random answers are typed into the menu with patch, once they run out it keeps pressing enter

import io
import itertools
import json
import random
import re
import string
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from src.view_all_assets import view_all_assets_menu

FIELDS = ["asset_id", "name", "category", "value", "status", "location"]
CATEGORIES = ["Electronics", "Furniture", "Vehicles"]
STATUSES = ["Available", "In Use", "Retired"]
LOCATIONS = ["Office", "Warehouse", "Store Room"]


def random_assets(rng, count):
    # the ids are all different so the order in the table can be checked
    return [{
        "asset_id": asset_id,
        "name": "".join(rng.choices(string.ascii_letters, k=rng.randint(3, 10))),
        "category": rng.choice(CATEGORIES),
        "value": round(rng.uniform(0, 5000), 2),
        "status": rng.choice(STATUSES),
        "location": rng.choice(LOCATIONS),
    } for asset_id in rng.sample(range(1, 100), count)]


def random_answer(rng):
    return rng.choice([
        str(rng.randint(0, 7)), str(rng.randint(1, 3)), "", " ", "abc", "-1", "nan", "1e3",
        str(round(rng.uniform(0, 5000), 2)),
        "".join(rng.choices(string.printable, k=rng.randint(1, 6))),
    ])


def sort_value(asset, field):
    if isinstance(asset[field], str):
        return asset[field].lower()
    return asset[field]


class TestViewAllAssetsMenuRandom(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_assets(self, assets):
        self.path.write_text(json.dumps({"assets": assets}), encoding="utf-8")

    def run_menu(self, answers):
        output = io.StringIO()
        typed = itertools.chain(answers, itertools.repeat(""))
        with patch("builtins.input", side_effect=lambda prompt="": next(typed)), redirect_stdout(output):
            result = view_all_assets_menu(self.path)
        return result, output.getvalue()

    # the asset ids in the last table, in the order they were shown
    def last_ids(self, output):
        table = output.split("Sorted by:")[-1].split("Total assets:")[0]
        return [int(number) for number in re.findall(r"^(\d+) ", table, re.MULTILINE)]

    # R1, random answers typed into the menu, it should never crash and always go back with True
    def test_r1_random_answers_never_crash(self):
        rng = random.Random(1)
        for i in range(200):
            with self.subTest(iteration=i):
                assets = random_assets(rng, rng.randint(0, 10))
                self.write_assets(assets)

                result, output = self.run_menu([random_answer(rng) for _ in range(rng.randint(0, 15))])
                self.assertIs(result, True)
                for count in re.findall(r"Total assets: (\d+)", output):
                    self.assertLessEqual(int(count), len(assets))

    # R2, random field and direction, the table should be in the right order
    def test_r2_random_sort_shows_right_order(self):
        rng = random.Random(2)
        for i in range(200):
            with self.subTest(iteration=i):
                assets = random_assets(rng, rng.randint(1, 10))
                self.write_assets(assets)

                field = rng.choice(FIELDS)
                direction = rng.choice(["1", "2"])
                expected = sorted(assets, key=lambda asset: sort_value(asset, field), reverse=direction == "2")

                result, output = self.run_menu(["1", str(FIELDS.index(field) + 1), direction])
                self.assertIs(result, True)
                self.assertEqual(self.last_ids(output), [asset["asset_id"] for asset in expected])

    # R3, random category, the assets and total value shown should match the file
    def test_r3_random_category_shows_right_total(self):
        rng = random.Random(3)
        for i in range(200):
            with self.subTest(iteration=i):
                assets = random_assets(rng, rng.randint(1, 10))
                self.write_assets(assets)

                options = sorted({asset["category"] for asset in assets})
                pick = rng.randint(1, len(options))
                expected = [asset for asset in assets if asset["category"] == options[pick - 1]]

                result, output = self.run_menu(["2", str(pick)])
                self.assertIs(result, True)
                self.assertEqual(self.last_ids(output), sorted(asset["asset_id"] for asset in expected))

                total = float(re.findall(r"Total value: ([\d,.]+)", output)[-1].replace(",", ""))
                self.assertAlmostEqual(total, sum(asset["value"] for asset in expected), places=2)

    # R4, random bad answers should always show a message and not change the table
    def test_r4_random_bad_answers(self):
        rng = random.Random(4)
        assets = random_assets(rng, 8)
        self.write_assets(assets)
        for i in range(200):
            with self.subTest(iteration=i):
                bad = rng.choice([str(rng.randint(7, 100)), str(-rng.randint(1, 100)), "0", "1.0",
                                  "".join(rng.choices(string.ascii_letters, k=rng.randint(1, 6)))])
                answers = rng.choice([[bad], ["1", bad], ["1", str(rng.randint(1, 6)), bad], ["2", bad]])

                result, output = self.run_menu(answers)
                self.assertIs(result, True)
                self.assertIn("Invalid option", output)
                self.assertEqual(output.count("Category: all\nSorted by: asset id (ascending)"), 2)
                self.assertEqual(self.last_ids(output), sorted(asset["asset_id"] for asset in assets))


if __name__ == "__main__":
    unittest.main()