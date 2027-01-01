# white box testing - symbolic execution
# tool: unittest, input() is faked with patch
# one test per path in the symbolic tree, each comment gives the path condition (PC)
# symbols: S = what init_storage returns, c = the choice typed in, n = c as an int, t = the answer to the exit question,
#          M = the menu the feature has of its own, R = what run_feature returns, r = R[0]
# whole(c) means c can be changed into an int, ok c means whole(c) and 1 <= n <= 24
# init_storage, M and run_feature are patched so S, M and R are symbols too, their own paths are in other files
# the menu loop and the loops over R are unrolled to at most 2 passes, the loop that prints the features always does 24
# every path from P3 on is followed by 0 and y to end the program

import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import Mock, patch

from src.main import main_menu

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture",
        "value": 120, "status": "Lost", "location": "Office"}

TITLE = "\n Asset Management System\n"
REPORT = "\n Inventory report\n"
BAD_CHOICE = "Choose a number from the menu\n"
UNABLE = "Unable to do that, check your answers and the saved assets\n"
HEADER = ("ID    Name                     Category            Status        Location               Value\n" +
          "-" * 93 + "\n")
LAPTOP_ROW = "1     Dell Laptop              Electronics         Available     Office                 750.0\n"
DESK_ROW = "2     Desk                     Furniture           Lost          Office                   120\n"


class TestMainMenuSymbolic(unittest.TestCase):

    # types the answers in and gives back what the menu returned and what was shown after each list of features
    def run_menu(self, answers, set_up=True):
        output = io.StringIO()
        with patch("src.main.init_storage", return_value=set_up) as fake_init:
            with patch("builtins.input", side_effect=answers) as typed, redirect_stdout(output):
                result = main_menu("assets.json")
        fake_init.assert_called_once_with("assets.json")
        self.assertEqual(typed.call_count, len(answers))
        before, *menus = output.getvalue().split(TITLE)
        return result, before, [menu.split("0. Exit\n")[1] for menu in menus]

    # types the answers in and exits, then checks what was shown before the menu came back
    def check(self, answers, expected):
        result, before, shown = self.run_menu(answers + ["0", "y"])
        self.assertIs(result, True)
        self.assertEqual(before, "")
        self.assertEqual(shown, [expected, "Goodbye\n"])

    # picks the inventory report, which has no menu of its own, and makes run_feature return R
    def check_result(self, returned, expected):
        with patch("src.main.run_feature", return_value=returned) as fake_run:
            self.check(["18", ""], REPORT + expected)
        fake_run.assert_called_once_with("Inventory report", "assets.json")

    # P1, not S -> False
    def test_p1_not_set_up(self):
        result, before, shown = self.run_menu([], set_up=False)
        self.assertIs(result, False)
        self.assertEqual(before, "Unable to set up the storage file\n")
        self.assertEqual(shown, [])

    # P2, S and whole(c) and n = 0 and t in ("y", "yes") -> True
    def test_p2_exit(self):
        result, before, shown = self.run_menu(["0", "y"])
        self.assertIs(result, True)
        self.assertEqual(shown, ["Goodbye\n"])

    # P3, S and whole(c) and n = 0 and t not in ("y", "yes") -> back to the menu
    def test_p3_exit_not_sure(self):
        self.check(["0", "n"], "")

    # P4, S and not whole(c) -> bad choice message
    def test_p4_choice_not_whole(self):
        self.check(["1.5"], BAD_CHOICE)

    # P5, S and whole(c) and n != 0 and n < 1 -> bad choice message
    def test_p5_choice_too_small(self):
        self.check(["-1"], BAD_CHOICE)

    # P6, S and whole(c) and n > 24 -> bad choice message
    def test_p6_choice_too_big(self):
        self.check(["25"], BAD_CHOICE)

    # P7, S and ok c and M != None and no error in M -> M is opened
    def test_p7_own_menu(self):
        own_menu = Mock()
        with patch.dict("src.main.FEATURES", {"Search assets": own_menu}):
            self.check(["8"], "")
        own_menu.assert_called_once_with("assets.json")

    # P8, S and ok c and M != None and error in M -> error message
    def test_p8_own_menu_error(self):
        own_menu = Mock(side_effect=OSError("disk is full"))
        with patch.dict("src.main.FEATURES", {"Search assets": own_menu}):
            self.check(["8", ""], "Something went wrong: disk is full\n")

    # P9, S and ok c and M = None and error in run_feature -> error message
    def test_p9_run_feature_error(self):
        with patch("src.main.run_feature", side_effect=TypeError("bad value")):
            self.check(["18", ""], REPORT + "Something went wrong: bad value\n")

    # P10 to P21, S and ok c and M = None and no error in run_feature and

    # P10, R = None -> unable message
    def test_p10_result_none(self):
        self.check_result(None, UNABLE)

    # P11, R = False -> unable message
    def test_p11_result_false(self):
        self.check_result(False, UNABLE)

    # P12, R = True -> done message
    def test_p12_result_true(self):
        self.check_result(True, "Done\n")

    # P13, str(R) -> R as it is
    def test_p13_result_text(self):
        self.check_result("No asset has that id", "No asset has that id\n")

    # P14, float(R) -> R with commas and 2 decimal places
    def test_p14_result_float(self):
        self.check_result(1234.5, "1,234.50\n")

    # P15, R is empty -> nothing to show message
    def test_p15_result_empty(self):
        self.check_result([], "There is nothing to show\n")

    # P16, dict(R) and len(R) = 1 -> one line
    def test_p16_result_dict_one(self):
        self.check_result({"total_assets": 1}, "total assets: 1\n")

    # P17, dict(R) and len(R) = 2 -> two lines
    def test_p17_result_dict_two(self):
        self.check_result({"total_assets": 1, "office": 1}, "total assets: 1\noffice: 1\n")

    # P18, list(R) and dict(r) and len(R) = 1 -> one row
    def test_p18_result_assets_one(self):
        self.check_result([LAPTOP], HEADER + LAPTOP_ROW)

    # P19, list(R) and dict(r) and len(R) = 2 -> two rows
    def test_p19_result_assets_two(self):
        self.check_result([LAPTOP, DESK], HEADER + LAPTOP_ROW + DESK_ROW)

    # P20, list(R) and not dict(r) and len(R) = 1 -> one id
    def test_p20_result_ids_one(self):
        self.check_result([4], "4\n")

    # P21, list(R) and not dict(r) and len(R) = 2 -> two ids
    def test_p21_result_ids_two(self):
        self.check_result([4, 7], "4, 7\n")


if __name__ == "__main__":
    unittest.main()