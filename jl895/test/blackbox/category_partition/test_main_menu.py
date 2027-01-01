# black box testing - category partition
# test cases come from the spec in main_menu.txt
# input() is faked with patch so each test types a list of answers into the menu

import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from src.main import main_menu

VAN = {"asset_id": 4, "name": "Van", "category": "Vehicles",
       "value": 9000, "status": "In Use", "location": "Warehouse"}
LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
PHONE = {"asset_id": 6, "name": "Desk Phone", "category": "Electronics",
         "value": 40.5, "status": "Retired", "location": "Office"}
ASSETS = [VAN, LAPTOP, PHONE]

# every feature in the order it should be numbered
NAMES = ["Add an asset", "Edit an asset", "Remove an asset", "View all assets", "View assets by category",
         "Page through assets", "Filter assets", "Search assets", "Sort saved assets by id",
         "Compare two assets", "Highest and lowest value assets", "Pick assets for audit",
         "Export assets to CSV", "Find duplicate assets", "Find available ids",
         "Find unrecognised statuses", "Standardise a status", "Inventory report",
         "Total and average value", "Value by category", "Value by location",
         "Convert an asset value", "Calculate insurance cost", "Replacement budget"]
OWN_MENUS = ["View all assets", "Page through assets", "Filter assets", "Search assets", "Compare two assets",
             "Highest and lowest value assets", "Pick assets for audit", "Export assets to CSV"]

MENU = "\n Asset Management System\n"
for position, feature in enumerate(NAMES, start=1):
    MENU += f"{position}. {feature}\n"
MENU += "0. Exit\n"

HEADER = "ID    Name                     Category            Status        Location               Value\n"
LINE = "-" * 93 + "\n"
BAD_CHOICE = "Choose a number from the menu\n"
UNABLE = "Unable to do that, check your answers and the saved assets\n"
GOODBYE = "Goodbye\n"


class TestMainMenuCategoryPartition(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "data" / "assets.json"
        self.path.parent.mkdir()
        self.write_json({"assets": ASSETS})

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # types the answers into the menu and gives back what it returned and printed
    def run_menu(self, *answers, file_path="use temp file"):
        if file_path == "use temp file":
            file_path = self.path
        output = io.StringIO()
        with patch("builtins.input", side_effect=list(answers)) as typed, redirect_stdout(output):
            result = main_menu(file_path)
        self.assertEqual(typed.call_count, len(answers))
        return result, output.getvalue()

    # checks what was shown between the first menu and the second one, then exits
    def check(self, expected, *answers):
        result, output = self.run_menu(*answers, "0", "y")
        self.assertIs(result, True)
        self.assertEqual(output, MENU + expected + MENU + GOODBYE)

    # combined cases, the file exists and the feature works

    # TC1 - open a feature that has its own menu, then press enter to leave it
    def test_tc1_own_menu(self):
        self.check("\n Compare Two Assets\n", "10", "")

    # TC2 - exit and answer yes
    def test_tc2_exit_yes(self):
        result, output = self.run_menu("0", "y")
        self.assertIs(result, True)
        self.assertEqual(output, MENU + GOODBYE)

    # TC3 - exit but answer no so the menu comes back
    def test_tc3_exit_no(self):
        self.check("", "0", "n")

    # TC4 - feature that just says done
    def test_tc4_shows_done(self):
        self.check("\n Sort saved assets by id\nDone\n", "9", "")
        saved = json.loads(self.path.read_text(encoding="utf-8"))
        self.assertEqual(saved, {"assets": [LAPTOP, VAN, PHONE]})

    # TC5 - feature that gives back a message
    def test_tc5_shows_message(self):
        self.check("\n Standardise a status\nIn Use\n", "17", "in use", "")

    # TC6 - feature that gives back a number, 9000 pounds at 1.27
    def test_tc6_shows_number(self):
        self.check("\n Convert an asset value\n11,430.00\n", "22", "4", "USD", "")

    # TC7 - feature that gives back assets
    def test_tc7_shows_assets(self):
        self.check("\n View assets by category\n" + HEADER + LINE +
                   "1     Dell Laptop              Electronics         Available     Office                 750.0\n"
                   "6     Desk Phone               Electronics         Retired       Office                  40.5\n",
                   "5", "electronics", "")

    # TC8 - feature that gives back ids
    def test_tc8_shows_ids(self):
        self.check("\n Find available ids\n2, 3, 5\n", "15", "")

    # TC9 - feature that gives back names with values, underscores are shown as spaces
    def test_tc9_shows_names_with_values(self):
        self.check("\n Replacement budget\nreplacement count: 1\nbase cost: 750.0\n"
                   "contingency cost: 75.0\ntotal budget: 825.0\n", "24", "1", "10", "")

    # single cases

    # TC10 - spaces around the choice
    def test_tc10_choice_spaces(self):
        self.check("\n Find available ids\n2, 3, 5\n", "  15 ", "")

    # TC11 - yes has different capitals and spaces
    def test_tc11_exit_yes_capitals_and_spaces(self):
        result, output = self.run_menu("0", " YES ")
        self.assertIs(result, True)
        self.assertEqual(output, MENU + GOODBYE)

    # TC12 - blank doesnt count as yes
    def test_tc12_exit_blank(self):
        self.check("", "0", "")

    # TC13 - retired assets cost nothing to insure so zero is still shown
    def test_tc13_shows_zero(self):
        self.check("\n Calculate insurance cost\n0.00\n", "23", "6", "")

    # TC14 - no duplicates to show
    def test_tc14_nothing_to_show(self):
        self.check("\n Find duplicate assets\nThere is nothing to show\n", "14", "")

    # TC15 - details that are missing are shown as N/A
    def test_tc15_details_missing(self):
        self.write_json({"assets": [{"status": "Broken"}]})
        self.check("\n Find unrecognised statuses\n" + HEADER + LINE +
                   "N/A   N/A                      N/A                 Broken        N/A                      N/A\n",
                   "16", "")

    # TC16 - open two features before exiting
    def test_tc16_more_than_one_feature(self):
        result, output = self.run_menu("18", "", "19", "", "0", "y")
        self.assertIs(result, True)
        self.assertEqual(output, MENU + "\n Inventory report\ntotal assets: 3\nelectronics: 2\nvehicles: 1\n" +
                         MENU + "\n Total and average value\ntotal: 9,790.50\naverage: 3,263.50\n" +
                         MENU + GOODBYE)

    # TC17 - every number opens the right feature, the features are swapped for fakes that note what was opened
    def test_tc17_every_feature(self):
        opened = []
        fakes = {}
        for name in OWN_MENUS:
            fakes[name] = lambda file_path, name=name: opened.append((name, file_path))

        def fake_run(name, file_path):
            opened.append((name, file_path))
            return True

        answers = []
        for number, name in enumerate(NAMES, start=1):
            answers.append(str(number))
            # only the features without their own menu wait for enter
            if name not in OWN_MENUS:
                answers.append("")

        with patch.dict("src.main.FEATURES", fakes), patch("src.main.run_feature", fake_run):
            result, output = self.run_menu(*answers, "0", "y")
        self.assertIs(result, True)
        self.assertEqual(opened, [(name, self.path) for name in NAMES])

    # TC18 - file doesnt exist yet so it is made
    def test_tc18_file_is_created(self):
        self.path.unlink()
        self.check("\n Inventory report\ntotal assets: 0\n", "18", "")
        self.assertEqual(json.loads(self.path.read_text(encoding="utf-8")), {"assets": []})

    # TC19 - no file path given so it uses the default file
    def test_tc19_default_path(self):
        self.path.unlink()
        with patch("src.storage.PROJECT_ROOT", Path(self.temp.name)):
            result, output = self.run_menu("0", "y", file_path=None)
        self.assertIs(result, True)
        self.assertEqual(json.loads(self.path.read_text(encoding="utf-8")), {"assets": []})

    # error cases, the program should stay open unless the file cant be set up

    # TC20 - choice is blank
    def test_tc20_choice_blank(self):
        self.check(BAD_CHOICE, "")

    # TC21 - choice isnt a number
    def test_tc21_choice_not_number(self):
        self.check(BAD_CHOICE, "compare")

    # TC22 - choice is a decimal number
    def test_tc22_choice_decimal(self):
        self.check(BAD_CHOICE, "1.5")

    # TC23 - choice is negative
    def test_tc23_choice_negative(self):
        self.check(BAD_CHOICE, "-1")

    # TC24 - choice is one more than the last feature
    def test_tc24_choice_after_last(self):
        self.check(BAD_CHOICE, "25")

    # TC25 - the feature couldnt be done
    def test_tc25_unable(self):
        self.check("\n Standardise a status\n" + UNABLE, "17", "Broken", "")
        self.check("\n Replacement budget\n" + UNABLE, "24", "1, 1", "", "")

    # TC26 - a feature with its own menu fails
    def test_tc26_own_menu_fails(self):
        def broken(file_path):
            raise OSError("disk is full")

        with patch.dict("src.main.FEATURES", {"Export assets to CSV": broken}):
            self.check("Something went wrong: disk is full\n", "13", "")

    # TC27 - a feature without its own menu fails
    def test_tc27_feature_fails(self):
        with patch("src.main.run_feature", side_effect=ValueError("bad data")):
            self.check("\n Inventory report\nSomething went wrong: bad data\n", "18", "")

    # TC28 - the path is a folder so the storage file cant be set up
    def test_tc28_storage_not_set_up(self):
        result, output = self.run_menu(file_path=Path(self.temp.name))
        self.assertIs(result, False)
        # init_storage can print its own reason first so only the end is checked
        self.assertTrue(output.endswith("Unable to set up the storage file\n"))
        self.assertNotIn(MENU, output)


if __name__ == "__main__":
    unittest.main()