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

from src.search_assets import search_assets_menu

WORDS = ["Dell", "Laptop", "Desk", "Chair", "Monitor", "Office", "Printer", "Van", "Phone", "Lamp"]


def random_assets(rng, count):
    # the ids are all different so the rows in the table can be checked
    return [{
        "asset_id": asset_id,
        "name": " ".join(rng.choices(WORDS, k=rng.randint(1, 3))),
        "category": rng.choice(["Electronics", "Furniture", "Vehicles"]),
        "value": round(rng.uniform(0, 5000), 2),
        "status": rng.choice(["Available", "In Use", "Retired"]),
        "location": rng.choice(["Office", "Warehouse", "Store Room"]),
    } for asset_id in rng.sample(range(1, 100), count)]


def random_answer(rng):
    return rng.choice([
        str(rng.randint(0, 4)), "1", "2", "", " ", "abc", "-1", "0", "2.5",
        rng.choice(WORDS).lower(), str(rng.randint(1, 99)),
        "".join(rng.choices(string.printable, k=rng.randint(1, 6))),
    ])


class TestSearchAssetsMenuRandom(unittest.TestCase):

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
            result = search_assets_menu(self.path)
        return result, output.getvalue()

    # the asset ids in the last table, in the order they were shown
    def last_ids(self, output):
        table = output.split("ID    Name")[-1].split("Assets found:")[0]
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
                for count in re.findall(r"Assets found: (\d+)", output):
                    self.assertLessEqual(int(count), len(assets))

    # R2, random name search, the table should show every asset whose name has the search in it
    def test_r2_random_name_search(self):
        rng = random.Random(2)
        for i in range(200):
            with self.subTest(iteration=i):
                assets = random_assets(rng, rng.randint(1, 10))
                self.write_assets(assets)

                word = rng.choice(WORDS)
                query = word[:rng.randint(1, len(word))].lower()
                expected = [asset["asset_id"] for asset in assets if query in asset["name"].lower()]

                result, output = self.run_menu(["1", query])
                self.assertIs(result, True)
                if expected:
                    self.assertEqual(self.last_ids(output), expected)
                    self.assertIn(f"Assets found: {len(expected)}", output)
                else:
                    self.assertIn(f"No assets found for name '{query}'", output)

    # R3, random id search, the table should show that one asset or say it wasnt found
    def test_r3_random_id_search(self):
        rng = random.Random(3)
        for i in range(200):
            with self.subTest(iteration=i):
                assets = random_assets(rng, rng.randint(1, 10))
                self.write_assets(assets)

                wanted = rng.randint(1, 99)
                ids = [asset["asset_id"] for asset in assets]

                result, output = self.run_menu(["2", str(wanted)])
                self.assertIs(result, True)
                if wanted in ids:
                    self.assertEqual(self.last_ids(output), [wanted])
                    self.assertIn("Assets found: 1", output)
                else:
                    self.assertIn(f"No assets found for asset id '{wanted}'", output)

    # R4, random bad answers should always show a message and never show a table
    def test_r4_random_bad_answers(self):
        rng = random.Random(4)
        self.write_assets(random_assets(rng, 8))
        for i in range(200):
            with self.subTest(iteration=i):
                kind = rng.choice(["choice", "blank", "id"])
                if kind == "choice":
                    answers = [rng.choice([str(rng.randint(3, 100)), "0", "-1", "abc", "1.0"])]
                    message = "Invalid option"
                elif kind == "blank":
                    answers = [rng.choice(["1", "2"]), " " * rng.randint(0, 3)]
                    message = "Search cannot be blank"
                else:
                    answers = ["2", rng.choice(["0", str(-rng.randint(1, 100)), str(rng.uniform(1, 99)),
                                                "".join(rng.choices(string.ascii_letters, k=rng.randint(1, 6)))])]
                    message = "Asset id must be a positive whole number"

                result, output = self.run_menu(answers)
                self.assertIs(result, True)
                self.assertIn(message, output)
                self.assertNotIn("Assets found", output)


if __name__ == "__main__":
    unittest.main()