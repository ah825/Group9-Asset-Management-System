# black box testing - random testing
# tool: unittest + random, seeded so the same inputs come up every run
# random answers are typed into the menu with patch, once they run out it keeps pressing enter

import csv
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

from src.export_assets import export_assets_menu

FIELDS = ["asset_id", "name", "category", "value", "status", "location"]
BAD_NAME = 'File name cannot be blank or contain any of <>:"/\\|?*\n'
BAD_DETAILS = "Details must be from the list and only entered once\n"


def random_assets(rng, count):
    return [{
        "asset_id": rng.randint(1, 9999),
        "name": rng.choice(["Dell Laptop", "Desk, large", '30" Monitor']),
        "category": rng.choice(["Electronics", "Furniture", None]),
        "value": rng.choice([rng.randint(0, 5000), round(rng.uniform(0, 5000), 2)]),
        "status": rng.choice(["Available", "In Use"]),
        "location": rng.choice(["Office", "Café", ""]),
    } for _ in range(count)]


def random_name(rng):
    return "".join(rng.choices(string.ascii_letters + string.digits, k=rng.randint(1, 10)))


# types a detail in different ways that should all mean the same one
def typed_detail(rng, field):
    text = "".join(rng.choice([c.upper(), c.lower()]) for c in field)
    return rng.choice(["", " "]) + rng.choice([text, text.replace("_", " ")]) + rng.choice(["", "  "])


# picks some of the details, gives back the details and how they were typed
def random_details(rng):
    fields = rng.sample(FIELDS, rng.randint(1, 6))
    return rng.choice([(FIELDS, ""), (fields, ",".join(typed_detail(rng, field) for field in fields))])


def random_answer(rng):
    # most answers are useful ones so files get made and replaced as well as the messages being shown
    return rng.choice([
        "report", "report", "list.csv", "name", "name, value", "y", "n", "",
        random_name(rng), rng.choice(FIELDS), "a/b", "name, price", ".csv",
        "".join(rng.choices(string.printable, k=rng.randint(1, 6))),
    ])


def expected_rows(assets, fields):
    return [list(fields)] + [["" if asset[field] is None else str(asset[field]) for field in fields]
                             for asset in assets]


class TestExportAssetsMenuRandom(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.folder = Path(self.temp.name)
        self.path = self.folder / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_assets(self, assets):
        self.path.write_text(json.dumps({"assets": assets}), encoding="utf-8")

    def read_csv(self, csv_path):
        with csv_path.open(newline="", encoding="utf-8-sig") as file:
            return list(csv.reader(file))

    # deletes the csv files so the next random one starts again
    def clear_csv_files(self):
        for csv_path in self.folder.glob("*.csv"):
            csv_path.unlink()

    def run_menu(self, answers):
        output = io.StringIO()
        typed = itertools.chain(answers, itertools.repeat(""))
        with patch("builtins.input", side_effect=lambda prompt="": next(typed)), redirect_stdout(output):
            result = export_assets_menu(self.path)
        return result, output.getvalue()

    # R1, random answers typed into the menu, it should never crash and the assets should never change
    def test_r1_random_answers_never_crash(self):
        rng = random.Random(1)
        for i in range(200):
            with self.subTest(iteration=i):
                self.write_assets(random_assets(rng, rng.randint(0, 5)))
                before = self.path.read_bytes()
                result, output = self.run_menu([random_answer(rng) for _ in range(rng.randint(0, 20))])
                # it only stops with False when a random name cant be used for a file
                self.assertIs(result, "Unable to load assets or save the file" not in output)
                self.assertEqual(output.count("Assets exported: "), output.count("Saved to: "))
                self.assertEqual(self.path.read_bytes(), before)
                self.clear_csv_files()

    # R2, random file names and details, the csv should have the right rows in it
    def test_r2_random_exports(self):
        rng = random.Random(2)
        for i in range(200):
            with self.subTest(iteration=i):
                assets = random_assets(rng, rng.randint(1, 10))
                self.write_assets(assets)
                name, (fields, details) = random_name(rng), random_details(rng)
                result, output = self.run_menu([rng.choice([name, f" {name}.csv "]), details])
                self.assertIs(result, True)
                csv_path = self.folder / f"{name}.csv"
                self.assertIn(f"Assets exported: {len(assets)}\nSaved to: {csv_path}\n", output)
                self.assertEqual(self.read_csv(csv_path), expected_rows(assets, fields))
                self.clear_csv_files()

    # R3, the file already exists, it should only be replaced when the answer is y or yes
    def test_r3_random_replace_answers(self):
        rng = random.Random(3)
        assets = random_assets(rng, 5)
        self.write_assets(assets)
        csv_path = self.folder / "report.csv"
        for i in range(200):
            with self.subTest(iteration=i):
                csv_path.write_text("old report", encoding="utf-8")
                fields, details = random_details(rng)
                answer = rng.choice(["y", "Y", " yes", "YES ", "n", "no", "", "yy", "ye s", "report", random_name(rng)])
                result, output = self.run_menu(["report", details, answer])
                self.assertIs(result, True)
                if answer.strip().lower() in ("y", "yes"):
                    self.assertIn("Assets exported: 5\n", output)
                    self.assertEqual(self.read_csv(csv_path), expected_rows(assets, fields))
                else:
                    self.assertIn("Export cancelled\n", output)
                    self.assertEqual(csv_path.read_text(encoding="utf-8"), "old report")

    # R4, random bad file names and details should always show a message and never make a csv
    def test_r4_random_bad_answers(self):
        rng = random.Random(4)
        self.write_assets(random_assets(rng, 5))
        for i in range(200):
            with self.subTest(iteration=i):
                name, field = random_name(rng), rng.choice(FIELDS)
                if rng.random() < 0.5:
                    answers = [rng.choice([".csv", " .CSV", name + rng.choice('<>:"/\\|?*') + name])]
                    message = BAD_NAME
                else:
                    answers = [name, rng.choice([f"{field}, price", f"{field},", f"{field},{typed_detail(rng, field)}",
                                                 f"x{field}", ",", field + field])]
                    message = BAD_DETAILS
                result, output = self.run_menu(answers)
                self.assertIs(result, True)
                self.assertIn(message, output)
                self.assertEqual(list(self.folder.glob("*.csv")), [])


if __name__ == "__main__":
    unittest.main()