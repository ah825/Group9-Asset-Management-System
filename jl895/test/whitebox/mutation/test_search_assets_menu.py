# white box testing - mutation testing
# tool: unittest
# kills the mutants (small changes to the code) that the other search_assets_menu tests missed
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

from src import search_assets as module
from src.search_assets import search_assets_menu

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 1750.0, "status": "Available", "location": "Office"}

MENU = "\n1. Search by name\n2. Search by asset id\n"
HEADER = "ID    Name                     Category            Status        Location               Value"
LAPTOP_ROW = "1     Dell Laptop              Electronics         Available     Office              1,750.00"
NO_ID_ROW = "N/A   Box                      N/A                 N/A           N/A                      N/A"
NO_NAME_ROW = "5     N/A                      N/A                 N/A           N/A                      N/A"


class TestSearchAssetsMenuMutation(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_json({"assets": [LAPTOP]})

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # gives back what the menu returned, what it printed and the questions it asked
    def run_menu(self, *answers):
        output = io.StringIO()
        with patch("builtins.input", side_effect=list(answers)) as fake_input, redirect_stdout(output):
            result = search_assets_menu(self.path)
        return result, output.getvalue(), [call.args[0] for call in fake_input.call_args_list]

    # the message has to be a whole line and the menu has to carry on until enter is pressed
    def check_message(self, message, *answers):
        result, output, questions = self.run_menu(*answers)
        self.assertIn(message, output.splitlines())
        self.assertIs(result, True)
        self.assertEqual(len(questions), len(answers))

    # M1, kills the changed title, menu, header, line and "Assets found" text
    def test_m1_whole_screen(self):
        result, output, questions = self.run_menu("1", "dell", "")
        self.assertEqual(output, "\n Search Assets\n" + MENU +
                                 HEADER + "\n" + "-" * 93 + "\n" + LAPTOP_ROW + "\n"
                                 "Assets found: 1\n" + MENU)

    # M2, kills the changed questions, including the "_" -> " " in "asset id"
    def test_m2_questions(self):
        result, output, questions = self.run_menu("1", "dell", "2", "1", "")
        self.assertEqual(questions, ["Choose an option (or press Enter to go back): ",
                                     "Enter the name to search for: ",
                                     "Choose an option (or press Enter to go back): ",
                                     "Enter the asset id to search for: ",
                                     "Choose an option (or press Enter to go back): "])

    # M3, kills 'N/A' -> 'XXN/AXX' for the asset id, name, status and location
    def test_m3_missing_fields_rows(self):
        self.write_json({"assets": [{"name": "Box"}, {"asset_id": 5}]})
        result, output, questions = self.run_menu("1", "box", "2", "5", "")
        self.assertIn(NO_ID_ROW, output.splitlines())
        self.assertIn(NO_NAME_ROW, output.splitlines())

    # M4, kills the changed "Invalid option" text
    def test_m4_bad_choice(self):
        self.check_message("Invalid option", "7", "")

    # M5, kills the changed "Search cannot be blank" text
    def test_m5_blank_search(self):
        self.check_message("Search cannot be blank", "1", "", "")

    # M6, kills the changed "Asset id must be ..." text
    def test_m6_bad_id(self):
        self.check_message("Asset id must be a positive whole number", "2", "0", "")

    # M7, kills the changed "No assets found ..." text
    def test_m7_nothing_found(self):
        self.check_message("No assets found for asset id '9'", "2", "9", "")

    # M8, kills the changed "Unable to load assets" text
    def test_m8_load_failed(self):
        self.path.unlink()
        result, output, questions = self.run_menu("1", "dell")
        self.assertIs(result, False)
        self.assertIn("Unable to load assets", output.splitlines())

    # M9, kills "__main__" -> "XX__main__XX", running the file on its own opens the menu
    def test_m9_run_as_main(self):
        output = io.StringIO()
        with patch("builtins.input", side_effect=[""]), redirect_stdout(output):
            runpy.run_path(module.__file__, run_name="__main__")
        self.assertIn(" Search Assets", output.getvalue().splitlines())


if __name__ == "__main__":
    unittest.main()