# white box testing - mutation testing
# tool: unittest
# kills the mutants (small changes to the code) that the other view_all_assets_menu tests missed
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

from src import view_all_assets as module
from src.view_all_assets import view_all_assets_menu

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 1750.0, "status": "Available", "location": "Office"}

HEADER = "ID    Name                     Category            Status        Location               Value"
LAPTOP_ROW = "1     Dell Laptop              Electronics         Available     Office              1,750.00"
EMPTY_ROW = "N/A   N/A                      N/A                 N/A           N/A                      N/A"


class TestViewAllAssetsMenuMutation(unittest.TestCase):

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
            result = view_all_assets_menu(self.path)
        return result, output.getvalue(), [call.args[0] for call in fake_input.call_args_list]

    # the message has to be a whole line and the menu has to carry on until enter is pressed
    def check_message(self, message, *answers):
        result, output, questions = self.run_menu(*answers)
        self.assertIn(message, output.splitlines())
        self.assertIs(result, True)
        self.assertEqual(len(questions), len(answers))

    # M1, kills the changed title, header, line, row, value and menu text and the changed asset keys
    def test_m1_whole_screen(self):
        result, output, questions = self.run_menu("")
        self.assertEqual(output, "\n View All Assets\n"
                                 "\nCategory: all\nSorted by: asset id (ascending)\n" +
                                 HEADER + "\n" + "-" * 93 + "\n" + LAPTOP_ROW + "\n"
                                 "Total assets: 1\nTotal value: 1,750.00\n"
                                 "\n1. Sort assets\n2. View by category\n3. Filter assets\n")

    # M2, kills 'N/A' -> 'XXN/AXX'
    def test_m2_missing_fields_row(self):
        self.write_json({"assets": [{}]})
        result, output, questions = self.run_menu("")
        self.assertIn(EMPTY_ROW, output.splitlines())

    # M3, kills the changed questions for sorting
    def test_m3_sort_questions(self):
        result, output, questions = self.run_menu("1", "1", "1", "")
        self.assertEqual(questions, ["Choose an option (or press Enter to go back): ",
                                     "Choose a field number to sort by: ",
                                     "Enter 1 for ascending or 2 for descending: ",
                                     "Choose an option (or press Enter to go back): "])

    # M4, kills the changed question for picking a category
    def test_m4_category_question(self):
        result, output, questions = self.run_menu("2", "1", "")
        self.assertEqual(questions[1], "Choose a category number (leave blank for all): ")

    # M5, kills "1" -> "XX1XX" and the same for the other field numbers
    def test_m5_every_field_number(self):
        fields = ["asset id", "name", "category", "value", "status", "location"]
        for number, field in enumerate(fields, start=1):
            with self.subTest(field=field):
                self.check_message(f"Sorted by: {field} (descending)", "1", str(number), "2", "")

    # M6, kills the changed "Invalid option" text for a bad field number
    def test_m6_bad_field(self):
        self.check_message("Invalid option", "1", "7", "")

    # M7, kills the changed "Invalid option" text for a bad direction
    def test_m7_bad_direction(self):
        self.check_message("Invalid option", "1", "1", "3", "")

    # M8, kills the changed "There are no categories ..." text and continue -> break
    def test_m8_no_categories(self):
        self.write_json({"assets": []})
        self.check_message("There are no categories to view", "2", "")

    # M9, kills the changed "Invalid option" text for a bad category number
    def test_m9_bad_category(self):
        self.check_message("Invalid option", "2", "9", "")

    # M10, kills the changed "Invalid option" text for a bad menu choice
    def test_m10_bad_choice(self):
        self.check_message("Invalid option", "8", "")

    # M11, kills the changed "Unable to load assets" text
    def test_m11_load_failed(self):
        self.path.unlink()
        result, output, questions = self.run_menu()
        self.assertIs(result, False)
        self.assertIn("Unable to load assets", output.splitlines())

    # M12, kills the changed "Unable to load category" text
    def test_m12_category_failed(self):
        with patch("src.view_all_assets.organise_categories", return_value=False):
            result, output, questions = self.run_menu("2", "1")
        self.assertIs(result, False)
        self.assertIn("Unable to load category", output.splitlines())

    # M13, kills "__main__" -> "XX__main__XX", running the file on its own opens the menu
    def test_m13_run_as_main(self):
        output = io.StringIO()
        with patch("builtins.input", side_effect=[""]), redirect_stdout(output):
            runpy.run_path(module.__file__, run_name="__main__")
        self.assertIn(" View All Assets", output.getvalue().splitlines())


if __name__ == "__main__":
    unittest.main()