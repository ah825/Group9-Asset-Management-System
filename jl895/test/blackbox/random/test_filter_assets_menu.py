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

from src.filter_assets import filter_assets_menu

CATEGORIES = ["Electronics", "Furniture", "Vehicles"]
STATUSES = ["Available", "In Use", "Retired"]
LOCATIONS = ["Office", "Warehouse", "Store Room"]


def random_asset(rng, asset_id):
    return {
        "asset_id": asset_id,
        "name": "".join(rng.choices(string.ascii_letters, k=rng.randint(3, 10))),
        "category": rng.choice(CATEGORIES),
        "value": round(rng.uniform(0, 5000), 2),
        "status": rng.choice(STATUSES),
        "location": rng.choice(LOCATIONS),
    }


def random_answer(rng):
    return rng.choice([
        str(rng.randint(0, 7)), "", " ", "abc", "-1", "inf", "nan", "1e3",
        str(round(rng.uniform(0, 5000), 2)), str(rng.randint(-100, 100)),
        "".join(rng.choices(string.printable, k=rng.randint(1, 6))),
    ])


class TestFilterAssetsMenuRandom(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def run_menu(self, answers):
        output = io.StringIO()
        typed = itertools.chain(answers, itertools.repeat(""))
        with patch("builtins.input", side_effect=lambda prompt="": next(typed)), redirect_stdout(output):
            result = filter_assets_menu(self.path)
        return result, output.getvalue()

    # R1, random answers typed into the menu, it should never crash and always go back with True
    def test_r1_random_answers_never_crash(self):
        rng = random.Random(1)
        for i in range(200):
            with self.subTest(iteration=i):
                assets = [random_asset(rng, n + 1) for n in range(rng.randint(0, 10))]
                self.path.write_text(json.dumps({"assets": assets}), encoding="utf-8")

                result, output = self.run_menu([random_answer(rng) for _ in range(rng.randint(0, 15))])
                self.assertIs(result, True)
                for count in re.findall(r"Matching assets: (\d+)", output):
                    self.assertLessEqual(int(count), len(assets))

    # R2, pick a random category, status or location, the count shown should match the file
    def test_r2_random_pick_shows_right_count(self):
        rng = random.Random(2)
        fields = {"1": ("category", CATEGORIES), "2": ("status", STATUSES), "3": ("location", LOCATIONS)}
        for i in range(200):
            with self.subTest(iteration=i):
                assets = [random_asset(rng, n + 1) for n in range(rng.randint(1, 10))]
                self.path.write_text(json.dumps({"assets": assets}), encoding="utf-8")

                option = rng.choice(["1", "2", "3"])
                key = fields[option][0]
                options = sorted({asset[key] for asset in assets}, key=str.lower)
                pick = rng.randint(1, len(options))
                expected = sum(1 for asset in assets if asset[key] == options[pick - 1])

                result, output = self.run_menu([option, str(pick)])
                self.assertIn(f"Matching assets: {expected}", output)

    # R3, random value ranges, the count shown should match the file
    def test_r3_random_value_range_shows_right_count(self):
        rng = random.Random(3)
        for i in range(200):
            with self.subTest(iteration=i):
                assets = [random_asset(rng, n + 1) for n in range(rng.randint(0, 10))]
                self.path.write_text(json.dumps({"assets": assets}), encoding="utf-8")

                low = round(rng.uniform(0, 2500), 2)
                high = round(rng.uniform(2500, 5000), 2)
                expected = sum(1 for asset in assets if low <= asset["value"] <= high)

                result, output = self.run_menu(["4", str(low), str(high)])
                self.assertIn(f"Matching assets: {expected}", output)

    # R4, random bad value ranges should always show a message and not filter anything
    def test_r4_random_bad_value_ranges(self):
        rng = random.Random(4)
        self.path.write_text(json.dumps({"assets": [random_asset(rng, 1)]}), encoding="utf-8")
        for i in range(200):
            with self.subTest(iteration=i):
                kind = rng.choice(["text", "negative", "not finite", "min more than max"])
                if kind == "text":
                    low, high = "".join(rng.choices(string.ascii_letters, k=rng.randint(1, 5))), ""
                elif kind == "negative":
                    low, high = str(-rng.randint(1, 1000)), ""
                elif kind == "not finite":
                    low, high = "", rng.choice(["inf", "-inf", "nan", "Infinity"])
                else:
                    high = rng.randint(0, 1000)
                    low, high = str(high + rng.randint(1, 1000)), str(high)

                result, output = self.run_menu(["4", low, high])
                self.assertIs(result, True)
                self.assertNotIn("Matching assets", output)
                self.assertTrue("Values must be non-negative numbers" in output
                                or "Minimum value cannot be more than maximum value" in output)


if __name__ == "__main__":
    unittest.main()