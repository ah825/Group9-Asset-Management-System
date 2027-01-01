# white box testing - loop testing
# tool: unittest
# export_assets_menu has 4 loops, the other 3 are all inside loop 1:
#   loop 1, "while True" the menu itself, it has no top limit so it is tested with 1, 2, m and n passes (m = 5, n = 10)
#   loop 2, "for character in file_name" checks the file name, it stops early at a character that isnt allowed
#   loop 3, "for field in answer.split" tidies the details typed in, it isnt reached when enter is pressed for all
#   loop 4, "for field in fields" checks the same details, it stops early at one that isnt in the list
# there are only 6 details so loop 3 and loop 4 are tested with 1, 2, 3, 5, 6 and 7 passes

import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from src.export_assets import export_assets_menu

FIELDS = ["asset_id", "name", "category", "value", "status", "location"]
N = 10
M = 5

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}

BAD_NAME = "File name cannot be blank or contain any of"
BAD_DETAILS = "Details must be from the list and only entered once"


class TestExportAssetsMenuLoop(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.folder = Path(self.temp.name)
        self.path = self.folder / "assets.json"
        self.path.write_text(json.dumps({"assets": [LAPTOP]}), encoding="utf-8")

    def tearDown(self):
        self.temp.cleanup()

    # returns the result, what was printed and how many times the file name was asked for
    def run_menu(self, *answers):
        output = io.StringIO()
        with patch("builtins.input", side_effect=list(answers)) as typed, redirect_stdout(output):
            result = export_assets_menu(self.path)
        passes = sum("name for the CSV file" in call.args[0] for call in typed.call_args_list)
        return result, output.getvalue(), passes

    # types the first few details then checks they are the headings in the csv
    def check_details(self, count):
        result, output, passes = self.run_menu("report", ", ".join(FIELDS[:count]), "")
        self.assertIs(result, True)
        self.assertIn("Assets exported: 1", output)
        headings = (self.folder / "report.csv").read_text(encoding="utf-8-sig").splitlines()[0]
        self.assertEqual(headings, ",".join(FIELDS[:count]))

    # loop 1, the menu

    # L1, 1 pass (go back straight away)
    def test_l1_menu_one_pass(self):
        result, output, passes = self.run_menu("")
        self.assertIs(result, True)
        self.assertEqual(passes, 1)

    # L2, 2 passes
    def test_l2_menu_two_passes(self):
        result, output, passes = self.run_menu("report", "", "")
        self.assertIs(result, True)
        self.assertEqual(passes, 2)
        self.assertEqual(output.count("Assets exported: 1"), 1)

    # L3, m passes, each one replaces the file from the pass before
    def test_l3_menu_m_passes(self):
        result, output, passes = self.run_menu("report", "", *(["report", "", "y"] * (M - 2)), "")
        self.assertIs(result, True)
        self.assertEqual(passes, M)
        self.assertEqual(output.count("Assets exported: 1"), M - 1)

    # L4, n passes
    def test_l4_menu_n_passes(self):
        result, output, passes = self.run_menu(*(["what?"] * (N - 1)), "")
        self.assertIs(result, True)
        self.assertEqual(passes, N)
        self.assertEqual(output.count(BAD_NAME), N - 1)

    # L5, the loop is left on a pass that is not the first when the file cant be loaded
    def test_l5_menu_left_with_false(self):
        answers = iter(["first", "", "second", ""])
        output = io.StringIO()

        # the assets are deleted after the first export so the second one fails
        def type_answer(prompt=""):
            if "Assets exported" in output.getvalue():
                self.path.unlink(missing_ok=True)
            return next(answers)

        with patch("builtins.input", side_effect=type_answer), redirect_stdout(output):
            result = export_assets_menu(self.path)
        self.assertIs(result, False)
        self.assertEqual(output.getvalue().count("Assets exported"), 1)
        self.assertIn("Unable to load assets or save the file", output.getvalue())

    # loop 2, checking the file name

    # L6, 1 pass
    def test_l6_name_one_pass(self):
        result, output, passes = self.run_menu("a", "", "")
        self.assertIn("Assets exported: 1", output)
        self.assertTrue((self.folder / "a.csv").exists())

    # L7, n passes
    def test_l7_name_n_passes(self):
        result, output, passes = self.run_menu("a" * N, "", "")
        self.assertIn("Assets exported: 1", output)
        self.assertTrue((self.folder / ("a" * N + ".csv")).exists())

    # L8, 1 pass, it stops at the first character
    def test_l8_name_stops_on_first_pass(self):
        result, output, passes = self.run_menu("?" + "a" * (N - 1), "")
        self.assertIn(BAD_NAME, output)

    # L9, n passes, it stops at the last character
    def test_l9_name_stops_on_last_pass(self):
        result, output, passes = self.run_menu("a" * (N - 1) + "?", "")
        self.assertIn(BAD_NAME, output)

    # loop 3 and loop 4, tidying and checking the details

    # L10, not reached, enter is pressed for all of them
    def test_l10_details_not_reached(self):
        result, output, passes = self.run_menu("report", "", "")
        headings = (self.folder / "report.csv").read_text(encoding="utf-8-sig").splitlines()[0]
        self.assertEqual(headings, ",".join(FIELDS))

    # L11, 1 pass
    def test_l11_details_one_pass(self):
        self.check_details(1)

    # L12, 2 passes
    def test_l12_details_two_passes(self):
        self.check_details(2)

    # L13, 3 passes
    def test_l13_details_three_passes(self):
        self.check_details(3)

    # L14, 5 passes
    def test_l14_details_five_passes(self):
        self.check_details(5)

    # L15, 6 passes
    def test_l15_details_six_passes(self):
        self.check_details(6)

    # L16, 7 passes, the last one is a repeat so it is rejected
    def test_l16_details_seven_passes(self):
        result, output, passes = self.run_menu("report", ", ".join(FIELDS + ["name"]), "")
        self.assertIn(BAD_DETAILS, output)

    # L17, 3 passes of loop 3 but loop 4 stops at the first detail
    def test_l17_details_stops_on_first_pass(self):
        result, output, passes = self.run_menu("report", "price, name, value", "")
        self.assertIn(BAD_DETAILS, output)

    # L18, 3 passes of both loops, loop 4 stops at the last detail
    def test_l18_details_stops_on_last_pass(self):
        result, output, passes = self.run_menu("report", "name, value, price", "")
        self.assertIn(BAD_DETAILS, output)

    # all the loops together

    # L19, loop 1 runs m times with a bad name, bad details, 2 details and then all of them
    def test_l19_all_loops(self):
        result, output, passes = self.run_menu("a/b", "report", "price", "report", "name, value", "list", "", "")
        self.assertIs(result, True)
        self.assertEqual(passes, M)
        self.assertEqual(output.count(BAD_NAME), 1)
        self.assertEqual(output.count(BAD_DETAILS), 1)
        self.assertEqual(output.count("Assets exported: 1"), 2)


if __name__ == "__main__":
    unittest.main()