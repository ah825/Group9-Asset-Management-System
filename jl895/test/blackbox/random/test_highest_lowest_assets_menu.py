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

from src.highest_lowest_assets import highest_lowest_assets_menu

CATEGORIES = ["Electronics", "Furniture", "Vehicles"]


def random_assets(rng, count):
    # the ids are all different so the rows in the tables can be checked
    # the limit is sometimes small so there are lots of assets with the same value
    limit = rng.choice([3, 5000])
    return [{
        "asset_id": asset_id,
        "name": rng.choice(["Dell Laptop", "Desk", "Office Chair", "Van"]),
        "category": rng.choice(CATEGORIES),
        "value": rng.randint(0, limit),
        "status": rng.choice(["Available", "In Use", "Retired"]),
        "location": rng.choice(["Office", "Warehouse", "Store Room"]),
    } for asset_id in rng.sample(range(1, 100), count)]


def random_answer(rng):
    return rng.choice([
        str(rng.randint(0, 4)), "1", "2", "", " ", "abc", "-1", "2.5",
        rng.choice(CATEGORIES).lower(),
        "".join(rng.choices(string.printable, k=rng.randint(1, 6))),
    ])


def expected_ids(assets):
    values = [asset["value"] for asset in assets]
    return ([asset["asset_id"] for asset in assets if asset["value"] == max(values)],
            [asset["asset_id"] for asset in assets if asset["value"] == min(values)])


class TestHighestLowestAssetsMenuRandom(unittest.TestCase):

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
            result = highest_lowest_assets_menu(self.path)
        return result, output.getvalue()

    # the asset ids in the highest table and the lowest table, in the order they were shown
    def shown_ids(self, output):
        highest, lowest = output.split("Highest value\n")[1].split("Lowest value\n")
        return tuple([int(number) for number in re.findall(r"^(\d+) ", table, re.MULTILINE)]
                     for table in (highest, lowest))

    # R1, random answers typed into the menu, it should never crash and always go back with True
    def test_r1_random_answers_never_crash(self):
        rng = random.Random(1)
        for i in range(200):
            with self.subTest(iteration=i):
                self.write_assets(random_assets(rng, rng.randint(0, 10)))
                result, output = self.run_menu([random_answer(rng) for _ in range(rng.randint(0, 15))])
                self.assertIs(result, True)
                # the two tables should always be shown together
                self.assertEqual(output.count("Highest value\n"), output.count("Lowest value\n"))

    # R2, random files with all assets checked, the tables should show the highest and lowest
    def test_r2_random_all_assets(self):
        rng = random.Random(2)
        for i in range(200):
            with self.subTest(iteration=i):
                assets = random_assets(rng, rng.randint(0, 10))
                self.write_assets(assets)
                result, output = self.run_menu(["1"])
                self.assertIs(result, True)
                if assets:
                    self.assertEqual(self.shown_ids(output), expected_ids(assets))
                else:
                    self.assertIn("No assets with a valid value found\n", output)

    # R3, random files with a random category, the tables should only use assets in that category
    def test_r3_random_one_category(self):
        rng = random.Random(3)
        for i in range(200):
            with self.subTest(iteration=i):
                assets = random_assets(rng, rng.randint(0, 10))
                self.write_assets(assets)
                category = rng.choice(CATEGORIES)
                matching = [asset for asset in assets if asset["category"] == category]
                typed = rng.choice([category, category.lower(), category.upper(), f"  {category} "])
                result, output = self.run_menu(["2", typed])
                self.assertIs(result, True)
                if matching:
                    self.assertEqual(self.shown_ids(output), expected_ids(matching))
                else:
                    self.assertIn(f"No assets with a valid value found in '{typed.strip()}'", output)

    # R4, random bad answers should always show a message and never show a table
    def test_r4_random_bad_answers(self):
        rng = random.Random(4)
        self.write_assets(random_assets(rng, 8))
        for i in range(200):
            with self.subTest(iteration=i):
                if rng.random() < 0.5:
                    answers = [rng.choice([str(rng.randint(3, 100)), "0", "-1", "abc", "1.0"])]
                    message = "Invalid option"
                else:
                    answers = ["2", " " * rng.randint(0, 3)]
                    message = "Category cannot be blank"
                result, output = self.run_menu(answers)
                self.assertIs(result, True)
                self.assertIn(message, output)
                self.assertNotIn("Highest value\n", output)


if __name__ == "__main__":
    unittest.main()