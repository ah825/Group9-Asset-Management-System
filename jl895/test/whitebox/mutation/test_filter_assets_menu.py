# white box testing - mutation testing
# tool: mutmut (mutants), unittest (tests)
# kills the filter_assets_menu mutants that survived the category partition, condition and loop tests
# most of them changed printed text ("text" -> "XXtextXX") so these tests check whole lines
# three other mutants survive because they are equivalent (they never change the result):
#   | -> & in the filters type hint (2 mutants), python doesnt run type hints on local variables
#   " ".join -> "XX XX".join in the found key, the key is never shown and still matches the same values
# choice = None is found by a timeout because the menu never ends

import io
import json
import runpy
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from src import filter_assets as module
from src.filter_assets import filter_assets_menu

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 1750.0, "status": "Available", "location": "Office"}

MENU = ("1. Filter by category\n2. Filter by status\n3. Filter by location\n"
        "4. Filter by value range\n5. Clear filters\n")
HEADER = "ID    Name                     Category            Status        Location               Value"
LAPTOP_ROW = "1     Dell Laptop              Electronics         Available     Office              1,750.00"
EMPTY_ROW = "N/A   N/A                      N/A                 N/A           N/A                      N/A"


class TestFilterAssetsMenuMutation(unittest.TestCase):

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
            result = filter_assets_menu(self.path)
        return result, output.getvalue(), [call.args[0] for call in fake_input.call_args_list]

    # the message has to be a whole line and the menu has to carry on until enter is pressed
    def check_message(self, message, *answers):
        result, output, questions = self.run_menu(*answers)
        self.assertIn(message, output.splitlines())
        self.assertIs(result, True)
        self.assertEqual(len(questions), len(answers))

    # M1, kills the changed title, header, line, row, value and total text and the changed asset keys
    def test_m1_whole_screen(self):
        result, output, questions = self.run_menu("1", "1", "")
        self.assertEqual(output, "\n Filter Assets\n"
                                 "\nCurrent filters: none\n" + MENU +
                                 "\nExisting category options:\n1. Electronics\n" +
                                 HEADER + "\n" + "-" * 93 + "\n" + LAPTOP_ROW + "\n"
                                 "Matching assets: 1\n"
                                 "\nCurrent filters: category = Electronics\n" + MENU)

    # M2, kills 'N/A' -> 'XXN/AXX'
    def test_m2_missing_fields_row(self):
        self.write_json({"assets": [{}]})
        result, output, questions = self.run_menu("4", "", "", "")
        self.assertIn(EMPTY_ROW, output.splitlines())

    # M3, kills the changed questions for picking a value
    def test_m3_pick_questions(self):
        result, output, questions = self.run_menu("2", "1", "")
        self.assertEqual(questions, ["Choose an option (or press Enter to go back): ",
                                     "Choose a status number (leave blank to remove this filter): ",
                                     "Choose an option (or press Enter to go back): "])

    # M4, kills the changed questions for the value range
    def test_m4_value_questions(self):
        result, output, questions = self.run_menu("4", "1", "2", "")
        self.assertEqual(questions[1:3], ["Enter minimum value (leave blank for no minimum): ",
                                          "Enter maximum value (leave blank for no maximum): "])

    # M5, kills the changed "Unable to load assets" text
    def test_m5_load_failed(self):
        self.path.unlink()
        self.check_message("Unable to load assets", "1", "")

    # M6, kills the changed "There are no ..." text and continue -> break
    def test_m6_no_options(self):
        self.write_json({"assets": []})
        self.check_message("There are no category values to filter by", "1", "")

    # M7, kills the changed "Invalid option" text and continue -> break after a bad pick
    def test_m7_bad_pick(self):
        self.check_message("Invalid option", "1", "9", "")

    # M8, kills the changed "Values must be ..." text and continue -> break when its not a number
    def test_m8_value_not_number(self):
        self.check_message("Values must be non-negative numbers", "4", "abc", "", "")

    # M9, kills the changed "Values must be ..." text when its negative
    def test_m9_value_negative(self):
        self.check_message("Values must be non-negative numbers", "4", "-1", "", "")

    # M10, kills the changed "Minimum value ..." text and continue -> break
    def test_m10_min_more_than_max(self):
        self.check_message("Minimum value cannot be more than maximum value", "4", "2", "1", "")

    # M11, kills the changed "Filters cleared" text
    def test_m11_filters_cleared(self):
        self.check_message("Filters cleared", "5", "")

    # M12, kills the changed "Invalid option" text for a bad menu choice
    def test_m12_bad_choice(self):
        self.check_message("Invalid option", "8", "")

    # M13, kills the changed "Unable to filter assets" text
    def test_m13_filter_failed(self):
        self.path.unlink()
        self.check_message("Unable to filter assets", "4", "1", "2", "")

    # M14, kills the changed "No assets match ..." text and continue -> break
    def test_m14_no_matches(self):
        self.check_message("No assets match the current filters.", "4", "1", "2", "")
        self.check_message("Matching assets: 0", "4", "1", "2", "")

    # M15, kills "__main__" -> "XX__main__XX", running the file on its own opens the menu
    def test_m15_run_as_main(self):
        output = io.StringIO()
        with patch("builtins.input", side_effect=[""]), redirect_stdout(output):
            runpy.run_path(module.__file__, run_name="__main__")
        self.assertIn(" Filter Assets", output.getvalue().splitlines())


if __name__ == "__main__":
    unittest.main()