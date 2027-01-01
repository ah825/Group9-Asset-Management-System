# white box testing - loop testing
# tool: unittest, input() is faked with patch
# main_menu has 5 loops, n = 10 and m = 5, loops 2 to 5 are all inside loop 1:
#   loop 1, "while True" the menu itself, it has no top limit so it is tested with 1, 2, m and n passes
#   loop 2, "for number, name in enumerate(names)" prints the features, it always does 24 passes
#   loop 3, "for key, value in result.items()" prints names with values
#   loop 4, "for asset in result" prints a row for each asset
#   loop 5, "for number in result" joins the ids together
# loops 3, 4 and 5 are tested with 1, 2, m and n passes, with 0 they arent reached as the result is empty
# only one of loops 3, 4 and 5 can be reached in the same pass of loop 1

import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from src.main import main_menu

N = 10
M = 5

TITLE = "\n Asset Management System\n"
NOTHING = "There is nothing to show\n"


class TestMainMenuLoop(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_assets(2)

    def tearDown(self):
        self.temp.cleanup()

    # writes the given number of assets, each one has its own location and the ids start at first_id
    def write_assets(self, count, status="Available", first_id=1):
        assets = [{"asset_id": first_id + i, "name": f"Asset {i + 1}", "category": "Electronics",
                   "value": (i + 1) * 100, "status": status, "location": f"room {i + 1}"} for i in range(count)]
        self.path.write_text(json.dumps({"assets": assets}), encoding="utf-8")

    # types the answers in and exits, then gives back the features listed and what was shown for each menu
    def run_menu(self, *answers):
        answers = list(answers) + ["0", "y"]
        output = io.StringIO()
        with patch("builtins.input", side_effect=answers) as typed, redirect_stdout(output):
            result = main_menu(self.path)
        self.assertIs(result, True)
        self.assertEqual(typed.call_count, len(answers))
        menus = [menu.split("0. Exit\n") for menu in output.getvalue().split(TITLE)[1:]]
        return [menu[0].splitlines() for menu in menus], [menu[1] for menu in menus]

    # opens one feature and gives back the lines shown under its title
    def open_feature(self, number):
        listed, shown = self.run_menu(number, "")
        self.assertEqual(len(shown), 2)
        return shown[0].splitlines()[2:]

    # loop 1, the menu

    # L1, 1 pass (exit straight away)
    def test_l1_menu_one_pass(self):
        listed, shown = self.run_menu()
        self.assertEqual(shown, ["Goodbye\n"])

    # L2, 2 passes
    def test_l2_menu_two_passes(self):
        listed, shown = self.run_menu("25")
        self.assertEqual(shown, ["Choose a number from the menu\n", "Goodbye\n"])

    # L3, m passes
    def test_l3_menu_m_passes(self):
        listed, shown = self.run_menu(*(["9", ""] * (M - 1)))
        self.assertEqual(shown, ["\n Sort saved assets by id\nDone\n"] * (M - 1) + ["Goodbye\n"])

    # L4, n passes
    def test_l4_menu_n_passes(self):
        listed, shown = self.run_menu(*(["0", "n"] * (N - 1)))
        self.assertEqual(shown, [""] * (N - 1) + ["Goodbye\n"])

    # loop 2, printing the features

    # L5, not reached because the file cant be set up, loop 1 isnt reached either
    def test_l5_features_not_reached(self):
        output = io.StringIO()
        with patch("builtins.input", side_effect=[]), redirect_stdout(output):
            result = main_menu(self.temp.name)
        self.assertIs(result, False)
        self.assertNotIn(TITLE, output.getvalue())
        self.assertNotIn("1. Add an asset", output.getvalue())

    # L6, 24 passes, the numbers go from 1 to 24 in order
    def test_l6_features_every_pass(self):
        listed, shown = self.run_menu()
        self.assertEqual([line.split(". ")[0] for line in listed[0]], [str(i) for i in range(1, 25)])
        self.assertEqual(listed[0][0], "1. Add an asset")
        self.assertEqual(listed[0][-1], "24. Replacement budget")

    # L7, 24 passes again each time the menu comes back
    def test_l7_features_same_every_menu(self):
        listed, shown = self.run_menu("25", "25")
        self.assertEqual(len(listed), 3)
        self.assertEqual(len(listed[0]), 24)
        self.assertEqual(listed[1], listed[0])
        self.assertEqual(listed[2], listed[0])

    # loop 3, printing names with values

    # opens value by location with the given number of locations and checks there is a line for each one
    def check_locations(self, count):
        self.write_assets(count)
        self.assertEqual(self.open_feature("21"), [f"room {i}: {i * 100}.0" for i in range(1, count + 1)])

    # L8, not reached, there are no assets
    def test_l8_values_not_reached(self):
        self.write_assets(0)
        self.assertEqual(self.open_feature("21"), [NOTHING.strip()])

    # L9, 1 pass
    def test_l9_values_one_pass(self):
        self.check_locations(1)

    # L10, 2 passes
    def test_l10_values_two_passes(self):
        self.check_locations(2)

    # L11, m passes
    def test_l11_values_m_passes(self):
        self.check_locations(M)

    # L12, n passes
    def test_l12_values_n_passes(self):
        self.check_locations(N)

    # loop 4, printing a row for each asset

    # opens find unrecognised statuses and checks there is a row for each asset under the header and the line
    def check_rows(self, count):
        self.write_assets(count, status="Lost")
        lines = self.open_feature("16")
        self.assertEqual(lines[0].split(), ["ID", "Name", "Category", "Status", "Location", "Value"])
        self.assertEqual(lines[1], "-" * 93)
        self.assertEqual([line.split() for line in lines[2:]],
                         [[str(i), "Asset", str(i), "Electronics", "Lost", "room", str(i), str(i * 100)]
                          for i in range(1, count + 1)])

    # L13, not reached, every status is fine
    def test_l13_rows_not_reached(self):
        self.write_assets(N)
        self.assertEqual(self.open_feature("16"), [NOTHING.strip()])

    # L14, 1 pass
    def test_l14_rows_one_pass(self):
        self.check_rows(1)

    # L15, 2 passes
    def test_l15_rows_two_passes(self):
        self.check_rows(2)

    # L16, m passes
    def test_l16_rows_m_passes(self):
        self.check_rows(M)

    # L17, n passes
    def test_l17_rows_n_passes(self):
        self.check_rows(N)

    # loop 5, joining the ids together

    # saves one asset with an id 1 higher than the count, so every id below it is available
    def check_ids(self, count):
        self.write_assets(1, first_id=count + 1)
        self.assertEqual(self.open_feature("15"), [", ".join(str(i) for i in range(1, count + 1))])

    # L18, not reached, there are no gaps in the ids
    def test_l18_ids_not_reached(self):
        self.write_assets(N)
        self.assertEqual(self.open_feature("15"), [NOTHING.strip()])

    # L19, 1 pass
    def test_l19_ids_one_pass(self):
        self.check_ids(1)

    # L20, 2 passes
    def test_l20_ids_two_passes(self):
        self.check_ids(2)

    # L21, m passes
    def test_l21_ids_m_passes(self):
        self.check_ids(M)

    # L22, n passes
    def test_l22_ids_n_passes(self):
        self.check_ids(N)

    # all the loops together

    # L23, loop 1 runs m times, loop 3 runs 2 times, loop 4 runs 2 times and loop 5 runs 3 times
    def test_l23_all_loops(self):
        self.write_assets(2, status="Lost", first_id=4)
        listed, shown = self.run_menu("21", "", "16", "", "15", "", "abc")
        self.assertEqual(len(shown), M)
        self.assertEqual([len(features) for features in listed], [24] * M)
        self.assertEqual(shown[0], "\n Value by location\nroom 1: 100.0\nroom 2: 200.0\n")
        self.assertEqual(len(shown[1].splitlines()), 6)
        self.assertEqual(shown[2], "\n Find available ids\n1, 2, 3\n")
        self.assertEqual(shown[3:], ["Choose a number from the menu\n", "Goodbye\n"])


if __name__ == "__main__":
    unittest.main()