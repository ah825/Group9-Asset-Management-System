# white box testing - condition testing
# tool: unittest, input() is faked with patch
# every condition in main_menu is made True and False at least once
# each error in an except is treated as its own condition

import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from src.main import main_menu

LAPTOP = {"asset_id": 3, "name": "Dell Laptop", "category": "Electronics",
          "value": 800.0, "status": "Available", "location": "Office"}
DESK = {"asset_id": 1, "name": "Desk", "category": "Furniture",
        "value": 100, "status": "Lost", "location": "Office"}

TITLE = "\n Asset Management System\n"
BAD_CHOICE = "Choose a number from the menu\n"
UNABLE = "Unable to do that, check your answers and the saved assets\n"


class TestMainMenuCondition(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.path.write_text(json.dumps({"assets": [LAPTOP, DESK]}), encoding="utf-8")

    def tearDown(self):
        self.temp.cleanup()

    # types the answers in and gives back what it returned and what was shown after each menu
    def run_menu(self, answers, file_path):
        output = io.StringIO()
        with patch("builtins.input", side_effect=answers) as fake_input, redirect_stdout(output):
            result = main_menu(file_path)
        self.assertEqual(fake_input.call_count, len(answers))
        menus = output.getvalue().split(TITLE)[1:]
        return result, [menu.split("0. Exit\n")[1] for menu in menus]

    # types the answers in and exits, then checks what was shown before the menu came back
    def check(self, answers, expected):
        result, shown = self.run_menu(answers + ["0", "y"], self.path)
        self.assertIs(result, True)
        self.assertEqual(shown, [expected, "Goodbye\n"])

    # setting up the file

    # M1 not init_storage(file_path) -> True because the path is a folder
    def test_m1_not_set_up_true(self):
        result, shown = self.run_menu([], self.temp.name)
        self.assertIs(result, False)
        self.assertEqual(shown, [])

    # choosing a feature

    # M1 -> False, M2 ValueError raised -> True so choice is -1, M3 choice == 0 -> False, M5 1 <= choice -> False
    def test_m2_choice_not_number_true(self):
        self.check(["exit"], BAD_CHOICE)

    # M2 -> False, M3 choice == 0 -> True, M4 answer in ("y", "yes") -> True with y
    def test_m4_exit_y_true(self):
        result, shown = self.run_menu(["0", "y"], self.path)
        self.assertIs(result, True)
        self.assertEqual(shown, ["Goodbye\n"])

    # M4 -> True with yes
    def test_m4_exit_yes_true(self):
        result, shown = self.run_menu(["0", "yes"], self.path)
        self.assertIs(result, True)
        self.assertEqual(shown, ["Goodbye\n"])

    # M4 -> False
    def test_m4_exit_not_sure_false(self):
        self.check(["0", "no"], "")

    # M5 1 <= choice -> False with a real number
    def test_m5_choice_negative_false(self):
        self.check(["-1"], BAD_CHOICE)

    # M5 -> True, M6 choice <= len(names) -> False
    def test_m6_choice_after_last_false(self):
        self.check(["25"], BAD_CHOICE)

    # opening the feature

    # M5, M6 -> True, M7 FEATURES[name] is not None -> True, M8 Exception raised -> False
    def test_m7_own_menu_true(self):
        self.check(["8", ""], "\n Search Assets\n\n1. Search by name\n2. Search by asset id\n")

    # M7 -> True, M8 Exception raised -> True
    def test_m8_own_menu_fails_true(self):
        def broken(file_path):
            raise OSError("disk is full")

        with patch.dict("src.main.FEATURES", {"Search assets": broken}):
            self.check(["8", ""], "Something went wrong: disk is full\n")

    # M7 FEATURES[name] is not None -> False, M8 Exception raised -> True
    def test_m7_m8_run_feature_fails(self):
        with patch("src.main.run_feature", side_effect=TypeError("bad value")):
            self.check(["18", ""], "\n Inventory report\nSomething went wrong: bad value\n")

    # showing the result

    # M7 -> False, M9 result is None -> True because the id is repeated
    def test_m9_result_none_true(self):
        self.check(["24", "1,1", "", ""], "\n Replacement budget\n" + UNABLE)

    # M9 -> False, M10 result is False -> True
    def test_m10_result_false_true(self):
        self.check(["17", "lost", ""], "\n Standardise a status\n" + UNABLE)

    # M10 -> False, M11 result is True -> True
    def test_m11_result_true_true(self):
        self.check(["9", ""], "\n Sort saved assets by id\nDone\n")

    # M11 -> False, M12 isinstance(result, str) -> True
    def test_m12_result_text_true(self):
        self.check(["3", "7", ""], "\n Remove an asset\nNo asset has that id\n")

    # M12 -> False, M13 isinstance(result, float) -> True
    def test_m13_result_number_true(self):
        self.check(["23", "3", ""], "\n Calculate insurance cost\n40.00\n")

    # M13 -> False, M14 not result -> True
    def test_m14_result_empty_true(self):
        self.check(["14", ""], "\n Find duplicate assets\nThere is nothing to show\n")

    # M14 -> False, M15 isinstance(result, dict) -> True
    def test_m15_result_names_with_values_true(self):
        self.check(["21", ""], "\n Value by location\noffice: 900.0\n")

    # M15 -> False, M16 isinstance(result[0], dict) -> True
    def test_m16_result_assets_true(self):
        self.check(["16", ""],
                   "\n Find unrecognised statuses\n"
                   "ID    Name                     Category            Status        Location               Value\n" +
                   "-" * 93 + "\n"
                   "1     Desk                     Furniture           Lost          Office                   100\n")

    # M16 -> False
    def test_m16_result_ids_false(self):
        self.check(["15", ""], "\n Find available ids\n2\n")


if __name__ == "__main__":
    unittest.main()