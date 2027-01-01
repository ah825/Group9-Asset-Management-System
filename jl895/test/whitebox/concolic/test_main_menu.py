# white box testing - concolic testing
# tool: unittest, input() is faked with patch
# run 1 uses real inputs, then each run after it flips one condition from the path, starting from the last
# when a flip leads to new conditions they are flipped next, before going back to the older path
# c = the choice typed in, n = c as an int, t = the answer to the exit question
# M = the menu the feature has of its own, R = the result of run_feature, r = the first thing in R
# 0 and y are typed at the end to exit, unless the program ends by itself

import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from src.main import main_menu

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
VAN = {"asset_id": 3, "name": "Van", "category": "Vehicles",
       "value": 9000.0, "status": "Lost", "location": "Depot"}

TITLE = "\n Asset Management System\n"
IDS = "\n Find available ids\n"
BAD_CHOICE = "Choose a number from the menu\n"
UNABLE = "Unable to do that, check your answers and the saved assets\n"
GOODBYE = "Goodbye\n"


class TestMainMenuConcolic(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_assets(LAPTOP, VAN)

    def tearDown(self):
        self.temp.cleanup()

    def write_assets(self, *assets):
        self.path.write_text(json.dumps({"assets": list(assets)}), encoding="utf-8")

    # types the answers in, then checks the result and what was shown after each list of features
    def check(self, answers, *expected):
        output = io.StringIO()
        with patch("builtins.input", side_effect=answers) as typed, redirect_stdout(output):
            self.assertIs(main_menu(self.path), True)
        self.assertEqual(typed.call_count, len(answers))
        menus = output.getvalue().split(TITLE)[1:]
        self.assertEqual([menu.split("0. Exit\n")[1] for menu in menus], list(expected))

    # run 1 (starting input), c = "15" (find available ids), then c = "0" and t = "y" on the second menu
    # path: the file is set up and c is a whole number and n isnt 0 and n is at least 1 and n isnt more than 24
    #       and M is None and run_feature gives no error
    #       and R isnt None and R isnt False and R isnt True and R isnt text and R isnt a float
    #       and R isnt empty and R isnt a dict and r isnt a dict
    #       and on the second menu c is a whole number and n is 0 and t is y or yes
    def test_run1_starting_input(self):
        self.check(["15", "", "0", "y"], IDS + "2\n", GOODBYE)

    # run 2, flip t is y or yes on the second menu -> t = "n"
    def test_run2_second_menu_not_sure(self):
        self.check(["15", "", "0", "n", "0", "y"], IDS + "2\n", "", GOODBYE)

    # run 3, flip n is 0 on the second menu -> c = "25"
    def test_run3_second_menu_not_exit(self):
        self.check(["15", "", "25", "0", "y"], IDS + "2\n", BAD_CHOICE, GOODBYE)

    # run 4, flip c is a whole number on the second menu -> c = "exit"
    def test_run4_second_menu_not_whole(self):
        self.check(["15", "", "exit", "0", "y"], IDS + "2\n", BAD_CHOICE, GOODBYE)

    # run 5, flip r isnt a dict -> c = "16" (find unrecognised statuses)
    def test_run5_result_assets(self):
        self.check(["16", "", "0", "y"],
                   "\n Find unrecognised statuses\n"
                   "ID    Name                     Category            Status        Location               Value\n" +
                   "-" * 93 + "\n"
                   "3     Van                      Vehicles            Lost          Depot                 9000.0\n",
                   GOODBYE)

    # run 6, flip R isnt a dict -> c = "18" (inventory report)
    def test_run6_result_dict(self):
        self.check(["18", "", "0", "y"],
                   "\n Inventory report\ntotal assets: 2\nelectronics: 1\nvehicles: 1\n", GOODBYE)

    # run 7, flip R isnt empty -> the van has id 2 so there are no gaps in the ids
    def test_run7_result_empty(self):
        self.write_assets(LAPTOP, dict(VAN, asset_id=2))
        self.check(["15", "", "0", "y"], IDS + "There is nothing to show\n", GOODBYE)

    # run 8, flip R isnt a float -> c = "23" (calculate insurance cost) for asset 1
    def test_run8_result_float(self):
        self.check(["23", "1", "", "0", "y"], "\n Calculate insurance cost\n37.50\n", GOODBYE)

    # run 9, flip R isnt text -> c = "23" (calculate insurance cost) for asset 2, which doesnt exist
    def test_run9_result_text(self):
        self.check(["23", "2", "", "0", "y"], "\n Calculate insurance cost\nNo asset has that id\n", GOODBYE)

    # run 10, flip R isnt True -> c = "9" (sort saved assets by id)
    def test_run10_result_true(self):
        self.check(["9", "", "0", "y"], "\n Sort saved assets by id\nDone\n", GOODBYE)

    # run 11, flip R isnt False -> c = "17" (standardise a status) with a status that doesnt exist
    def test_run11_result_false(self):
        self.check(["17", "broken", "", "0", "y"], "\n Standardise a status\n" + UNABLE, GOODBYE)

    # run 12, flip R isnt None -> c = "24" (replacement budget) with the same id twice
    def test_run12_result_none(self):
        self.check(["24", "1,1", "", "", "0", "y"], "\n Replacement budget\n" + UNABLE, GOODBYE)

    # run 13, flip run_feature gives no error -> run_feature is patched to raise one
    def test_run13_run_feature_error(self):
        with patch("src.main.run_feature", side_effect=OSError("disk is full")):
            self.check(["15", "", "0", "y"], IDS + "Something went wrong: disk is full\n", GOODBYE)

    # run 14, flip M is None -> c = "8" (search assets)
    # new condition: M gives no error
    def test_run14_own_menu(self):
        self.check(["8", "", "0", "y"], "\n Search Assets\n\n1. Search by name\n2. Search by asset id\n", GOODBYE)

    # run 15, flip M gives no error -> M is patched to raise one
    def test_run15_own_menu_error(self):
        def broken(file_path):
            raise OSError("disk is full")

        with patch.dict("src.main.FEATURES", {"Search assets": broken}):
            self.check(["8", "", "0", "y"], "Something went wrong: disk is full\n", GOODBYE)

    # run 16, flip n isnt more than 24 -> c = "25"
    def test_run16_choice_too_big(self):
        self.check(["25", "0", "y"], BAD_CHOICE, GOODBYE)

    # run 17, flip n is at least 1 -> c = "-1"
    def test_run17_choice_too_small(self):
        self.check(["-1", "0", "y"], BAD_CHOICE, GOODBYE)

    # run 18, flip n isnt 0 -> c = "0" and t = "y"
    # new condition: t is y or yes
    def test_run18_exit(self):
        self.check(["0", "y"], GOODBYE)

    # run 19, flip t is y or yes -> t = "n"
    def test_run19_exit_not_sure(self):
        self.check(["0", "n", "0", "y"], "", GOODBYE)

    # run 20, flip c is a whole number -> c = "two"
    def test_run20_choice_not_whole(self):
        self.check(["two", "0", "y"], BAD_CHOICE, GOODBYE)

    # run 21, flip the file is set up -> the path is a folder
    def test_run21_not_set_up(self):
        output = io.StringIO()
        with patch("builtins.input", side_effect=[]), redirect_stdout(output):
            self.assertIs(main_menu(self.temp.name), False)
        self.assertIn("Unable to set up the storage file\n", output.getvalue())
        self.assertNotIn(TITLE, output.getvalue())


if __name__ == "__main__":
    unittest.main()