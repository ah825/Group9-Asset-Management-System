# black box testing - random testing
# tool: unittest + random, seeded so the same inputs come up every run
# random answers are typed into the menu with patch, once they run out it keeps pressing enter

import io
import itertools
import json
import random
import string
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from src.compare_assets import compare_assets_menu

FIELDS = ("name", "category", "status", "location", "value")


def random_assets(rng, count):
    # the choices are short so two assets often have some details the same
    # none of the details have two spaces in a row, so the rows in the table can be split up
    return [{
        "asset_id": asset_id,
        "name": rng.choice(["Dell Laptop", "Desk", "Office Chair"]),
        "category": rng.choice(["Electronics", "Furniture"]),
        "status": rng.choice(["Available", "In Use"]),
        "location": rng.choice(["Office", "Store Room"]),
        "value": rng.randint(0, rng.choice([2, 5000])),
    } for asset_id in rng.sample(range(1, 100), count)]


def random_answer(rng):
    # most answers are possible ids so the table gets shown as well as the messages
    if rng.random() < 0.7:
        return str(rng.randint(1, 99))
    return rng.choice([
        str(rng.randint(-2, 2)), "", " ", "abc", "2.5",
        "".join(rng.choices(string.printable, k=rng.randint(1, 6))),
    ])


# types the id in different ways that should all mean the same asset
def typed_id(rng, asset_id):
    return rng.choice([str(asset_id), f"  {asset_id} ", f"00{asset_id}"])


class TestCompareAssetsMenuRandom(unittest.TestCase):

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
            result = compare_assets_menu(self.path)
        return result, output.getvalue()

    # the rows shown under the dashes, split into the detail, both assets and the result
    def shown_rows(self, output):
        lines = output.split("-\n")[1].splitlines()[:5]
        return [[part.strip() for part in line.split("  ") if part.strip()] for line in lines]

    # R1, random answers typed into the menu, it should never crash and always go back with True
    def test_r1_random_answers_never_crash(self):
        rng = random.Random(1)
        for i in range(200):
            with self.subTest(iteration=i):
                self.write_assets(random_assets(rng, rng.randint(0, 99)))
                result, output = self.run_menu([random_answer(rng) for _ in range(rng.randint(0, 20))])
                self.assertIs(result, True)
                # every table should have a difference in value under it
                self.assertEqual(output.count("Detail  "), output.count("Difference in value: "))

    # R2, two random assets from a random file, the table should show all of their details
    def test_r2_random_assets(self):
        rng = random.Random(2)
        for i in range(200):
            with self.subTest(iteration=i):
                assets = random_assets(rng, rng.randint(2, 10))
                self.write_assets(assets)
                first, second = rng.sample(assets, 2)
                result, output = self.run_menu([typed_id(rng, first["asset_id"]), typed_id(rng, second["asset_id"])])
                self.assertIs(result, True)
                self.assertEqual(self.shown_rows(output), [
                    [field.capitalize(), str(first[field]), str(second[field]),
                     "Same" if first[field] == second[field] else "Different"] for field in FIELDS])
                difference = max(first["value"], second["value"]) - min(first["value"], second["value"])
                self.assertIn(f"Difference in value: {difference:,}.00\n", output)

    # R3, random ids where some dont exist, a message is shown for each missing one
    def test_r3_random_missing_ids(self):
        rng = random.Random(3)
        for i in range(200):
            with self.subTest(iteration=i):
                assets = random_assets(rng, rng.randint(0, 10))
                self.write_assets(assets)
                ids = [asset["asset_id"] for asset in assets]
                # ids over 100 are never used in the file
                wanted = [rng.randint(101, 200), rng.choice(ids + [rng.randint(201, 300)])]
                rng.shuffle(wanted)
                result, output = self.run_menu([typed_id(rng, asset_id) for asset_id in wanted])
                self.assertIs(result, True)
                for asset_id in wanted:
                    self.assertEqual(f"No asset found with id {asset_id}\n" in output, asset_id not in ids)
                self.assertNotIn("Difference in value", output)

    # R4, random bad answers should always show a message and never show a table
    def test_r4_random_bad_answers(self):
        rng = random.Random(4)
        assets = random_assets(rng, 8)
        self.write_assets(assets)
        for i in range(200):
            with self.subTest(iteration=i):
                asset_id = rng.choice(assets)["asset_id"]
                if rng.random() < 0.5:
                    answers = [str(asset_id), rng.choice(["0", "-1", "abc", "1.0", f"-{asset_id}", f"{asset_id} 1"])]
                    rng.shuffle(answers)
                    message = "Asset ids must be positive whole numbers"
                else:
                    answers = [typed_id(rng, asset_id), typed_id(rng, asset_id)]
                    message = "Enter two different asset ids"
                result, output = self.run_menu(answers)
                self.assertIs(result, True)
                self.assertIn(message, output)
                self.assertNotIn("Difference in value", output)


if __name__ == "__main__":
    unittest.main()