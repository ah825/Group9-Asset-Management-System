# black box testing - random testing
# tool: unittest + random, seeded so the same inputs come up every run
# random answers are typed into the menu, then what was opened and shown
# is checked against what the user story says should happen

import io
import json
import random
import string
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from src.main import FEATURES, main_menu

TITLE = "\n Asset Management System\n"
BAD_CHOICE = "Choose a number from the menu\n"
UNABLE = "Unable to do that, check your answers and the saved assets\n"
NAMES = list(FEATURES)
OWN_MENUS = [name for name in NAMES if FEATURES[name] is not None]
NO_MENUS = [name for name in NAMES if FEATURES[name] is None]


def random_word(rng):
    return "".join(rng.choices(string.ascii_letters, k=rng.randint(3, 10)))


def random_bad_choice(rng):
    return rng.choice(["", "  ", "1.5", "?", random_word(rng), str(-rng.randint(1, 50)), str(rng.randint(25, 999))])


# the number that has to be typed to open a feature
def number_for(name):
    return str(NAMES.index(name) + 1)


class TestMainMenuRandom(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.path.write_text('{"assets": []}', encoding="utf-8")

    def tearDown(self):
        self.temp.cleanup()

    # types the answers, then exits, and gives back what was shown after each time the menu was printed
    def run_menu(self, answers):
        output = io.StringIO()
        with patch("builtins.input", side_effect=answers + ["0", "y"]) as typed, redirect_stdout(output):
            result = main_menu(self.path)
        # every answer should have been used
        self.assertEqual(typed.call_count, len(answers) + 2)
        self.assertIs(result, True)
        menus = output.getvalue().split(TITLE)[1:]
        shown = [menu.split("0. Exit\n")[1] for menu in menus]
        self.assertEqual(shown.pop(), "Goodbye\n")
        return shown

    # R1, random choices one after another, the features are swapped for fakes that note what was opened
    def test_r1_random_choices(self):
        rng = random.Random(1)
        for i in range(200):
            with self.subTest(iteration=i):
                opened, wanted, answers, expected = [], [], [], []
                fakes = {name: lambda file_path, name=name: opened.append(name) for name in OWN_MENUS}

                def fake_run(name, file_path):
                    opened.append(name)
                    return True

                for _ in range(rng.randint(1, 10)):
                    action = rng.choice(["feature", "feature", "bad", "stay"])
                    if action == "feature":
                        name = rng.choice(NAMES)
                        wanted.append(name)
                        answers.append(number_for(name))
                        if name in OWN_MENUS:
                            expected.append("")
                        else:
                            answers.append("")
                            expected.append(f"\n {name}\nDone\n")
                    elif action == "bad":
                        answers.append(random_bad_choice(rng))
                        expected.append(BAD_CHOICE)
                    else:
                        answers += ["0", rng.choice(["n", "no", "", "maybe", random_word(rng) + "y"])]
                        expected.append("")

                with patch.dict("src.main.FEATURES", fakes), patch("src.main.run_feature", fake_run):
                    self.assertEqual(self.run_menu(answers), expected)
                self.assertEqual(opened, wanted)

    # R2, random results are given back by the feature and each one should be shown the right way
    def test_r2_random_results(self):
        rng = random.Random(2)
        for i in range(200):
            with self.subTest(iteration=i):
                number, word = rng.randint(0, 99999), random_word(rng)
                ids = rng.sample(range(1, 100), rng.randint(1, 8))
                result, expected = rng.choice([
                    (True, "Done\n"),
                    (False, UNABLE),
                    (None, UNABLE),
                    (word, word + "\n"),
                    (number / 4, format(number / 4, ",.2f") + "\n"),
                    ([], "There is nothing to show\n"),
                    ({}, "There is nothing to show\n"),
                    (ids, str(ids)[1:-1] + "\n"),
                    ({word + "_cost": number, "b": 0}, f"{word} cost: {number}\nb: 0\n"),
                ])
                name = rng.choice(NO_MENUS)
                with patch("src.main.run_feature", return_value=result):
                    self.assertEqual(self.run_menu([number_for(name), ""]), [f"\n {name}\n" + expected])

    # R3, random assets are shown in a table with one row each, and details are randomly missing
    def test_r3_random_tables(self):
        rng = random.Random(3)
        for i in range(200):
            with self.subTest(iteration=i):
                assets, rows = [], []
                for asset_id in range(1, rng.randint(2, 10)):
                    asset = {"asset_id": asset_id, "name": random_word(rng), "category": random_word(rng),
                             "status": random_word(rng), "location": random_word(rng), "value": rng.randint(0, 9999)}
                    row = [str(detail) for detail in asset.values()]
                    if rng.choice([True, False]):
                        missing = rng.randint(0, 5)
                        del asset[list(asset)[missing]]
                        row[missing] = "N/A"
                    assets.append(asset)
                    rows.append(row)
                with patch("src.main.run_feature", return_value=assets):
                    shown = self.run_menu([number_for("Find duplicate assets"), ""])[0]
                lines = shown.splitlines()[2:]
                self.assertEqual(lines[0].split(), ["ID", "Name", "Category", "Status", "Location", "Value"])
                self.assertEqual([line.split() for line in lines[2:]], rows)

    # R4, random features fail with random errors, the menu should always come back
    def test_r4_random_failures(self):
        rng = random.Random(4)
        for i in range(200):
            with self.subTest(iteration=i):
                message = random_word(rng)
                error = rng.choice([ValueError, OSError, TypeError, KeyError, RuntimeError, ZeroDivisionError])(message)
                name = rng.choice(NAMES)

                def broken(*args):
                    raise error

                with patch.dict("src.main.FEATURES", {own: broken for own in OWN_MENUS}), \
                        patch("src.main.run_feature", broken):
                    shown = self.run_menu([number_for(name), ""])
                self.assertEqual(len(shown), 1)
                self.assertIn("Something went wrong: ", shown[0])
                self.assertIn(message, shown[0])

    # R5, real features are opened with random assets to check everything works together
    def test_r5_random_real_features(self):
        rng = random.Random(5)
        for i in range(100):
            with self.subTest(iteration=i):
                values = [rng.randint(0, 5000) for _ in range(rng.randint(1, 10))]
                assets = [{"asset_id": asset_id, "name": f"Asset {asset_id}", "category": "Electronics",
                           "value": value, "status": "Available", "location": "Office"}
                          for asset_id, value in enumerate(values, start=1)]
                self.path.write_text(json.dumps({"assets": assets}), encoding="utf-8")
                chosen = rng.randint(1, len(values))
                shown = self.run_menu([number_for("Inventory report"), "",
                                       number_for("Remove an asset"), str(chosen), "y", "",
                                       number_for("Value by location"), ""])
                left = values[:chosen - 1] + values[chosen:]
                self.assertEqual(shown[0], f"\n Inventory report\ntotal assets: {len(values)}\n"
                                           f"electronics: {len(values)}\n")
                self.assertEqual(shown[1], "\n Remove an asset\nDone\n")
                self.assertEqual(shown[2], "\n Value by location\n" +
                                 (f"office: {float(sum(left))}\n" if left else "There is nothing to show\n"))


if __name__ == "__main__":
    unittest.main()