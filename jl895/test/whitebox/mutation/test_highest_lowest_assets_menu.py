# white box testing - mutation testing
# tool: unittest
# kills the mutants (small changes to the code) that the other highest_lowest_assets_menu tests missed
# most of them change printed text ("text" -> "XXtextXX") so these tests check whole lines
# the mutant choice = None makes the menu never end, so it is killed by a timeout

import io
import json
import runpy
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from src import highest_lowest_assets as module
from src.highest_lowest_assets import highest_lowest_assets_menu

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 1750.0, "status": "Available", "location": "Office"}
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture",
        "value": 120, "status": "In Use", "location": "Warehouse"}

MENU = "\n1. Check all assets\n2. Check one category\n"
HEADER = "ID    Name                     Category            Status        Location               Value"
LAPTOP_ROW = "1     Dell Laptop              Electronics         Available     Office              1,750.00"
DESK_ROW = "2     Desk                     Furniture           In Use        Warehouse             120.00"


class TestHighestLowestAssetsMenuMutation(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.path.write_text(json.dumps({"assets": [LAPTOP, DESK]}), encoding="utf-8")

    def tearDown(self):
        self.temp.cleanup()

    # gives back what the menu returned, what it printed and the questions it asked
    def run_menu(self, *answers):
        output = io.StringIO()
        with patch("builtins.input", side_effect=list(answers)) as fake_input, redirect_stdout(output):
            result = highest_lowest_assets_menu(self.path)
        return result, output.getvalue(), [call.args[0] for call in fake_input.call_args_list]

    # the message has to be a whole line and the menu has to carry on until enter is pressed
    def check_message(self, message, *answers):
        result, output, questions = self.run_menu(*answers)
        self.assertIn(message, output.splitlines())
        self.assertIs(result, True)
        self.assertEqual(len(questions), len(answers))

    # M1, kills the changed title, menu, table titles, headers and lines
    def test_m1_whole_screen(self):
        result, output, questions = self.run_menu("1", "")
        table_top = HEADER + "\n" + "-" * 93 + "\n"
        self.assertEqual(output, "\n Highest and Lowest Value Assets\n" + MENU +
                                 "\nHighest value\n" + table_top + LAPTOP_ROW + "\n"
                                 "\nLowest value\n" + table_top + DESK_ROW + "\n" + MENU)

    # M2, kills the changed questions
    def test_m2_questions(self):
        result, output, questions = self.run_menu("2", "furniture", "")
        self.assertEqual(questions, ["Choose an option (or press Enter to go back): ",
                                     "Enter the category to check: ",
                                     "Choose an option (or press Enter to go back): "])

    # M3, kills the changed "Invalid option" text
    def test_m3_bad_choice(self):
        self.check_message("Invalid option", "7", "")

    # M4, kills the changed "Category cannot be blank" text
    def test_m4_blank_category(self):
        self.check_message("Category cannot be blank", "2", "", "")

    # M5, kills the changed "No assets with a valid value found in ..." text
    def test_m5_nothing_found_in_category(self):
        self.check_message("No assets with a valid value found in 'vehicles'", "2", "vehicles", "")

    # M6, kills the changed "No assets with a valid value found" text
    def test_m6_nothing_found(self):
        self.path.write_text(json.dumps({"assets": []}), encoding="utf-8")
        self.check_message("No assets with a valid value found", "1", "")

    # M7, kills the changed "Unable to load assets" text
    def test_m7_load_failed(self):
        self.path.unlink()
        result, output, questions = self.run_menu("1")
        self.assertIs(result, False)
        self.assertIn("Unable to load assets", output.splitlines())

    # M8, kills "__main__" -> "XX__main__XX", running the file on its own opens the menu
    def test_m8_run_as_main(self):
        output = io.StringIO()
        with patch("builtins.input", side_effect=[""]), redirect_stdout(output):
            runpy.run_path(module.__file__, run_name="__main__")
        self.assertIn(" Highest and Lowest Value Assets", output.getvalue().splitlines())


if __name__ == "__main__":
    unittest.main()