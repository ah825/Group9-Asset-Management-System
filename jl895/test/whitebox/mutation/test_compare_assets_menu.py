# white box testing - mutation testing
# tool: unittest
# kills the mutants (small changes to the code) that the other compare_assets_menu tests missed
# most of them change printed text ("text" -> "XXtextXX") so these tests check whole lines

import io
import json
import runpy
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from src import compare_assets as module
from src.compare_assets import compare_assets_menu

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "status": "Available", "location": "Office", "value": 1750.0}
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture",
        "status": "In Use", "location": "Office", "value": 120}

TABLE = [
    "Detail      Asset 1                  Asset 2                  Result   ",
    "-" * 71,
    "Name        Dell Laptop              Desk                     Different",
    "Category    Electronics              Furniture                Different",
    "Status      Available                In Use                   Different",
    "Location    Office                   Office                   Same",
    "Value       1750.0                   120                      Different",
    "Difference in value: 1,630.00",
]


class TestCompareAssetsMenuMutation(unittest.TestCase):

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
            result = compare_assets_menu(self.path)
        return result, output.getvalue(), [call.args[0] for call in fake_input.call_args_list]

    # the message has to be a whole line and the menu has to carry on until enter is pressed
    def check_message(self, message, *answers):
        result, output, questions = self.run_menu(*answers)
        self.assertIn(message, output.splitlines())
        self.assertIs(result, True)
        self.assertEqual(len(questions), len(answers))

    # M1, kills any change to the title or the table
    def test_m1_whole_screen(self):
        result, output, questions = self.run_menu("1", "2", "")
        self.assertEqual(output, "\n Compare Two Assets\n\n" + "\n".join(TABLE) + "\n")

    # M2, kills the changed questions
    def test_m2_questions(self):
        result, output, questions = self.run_menu("1", "2", "")
        self.assertEqual(questions, ["\nEnter the first asset id (or press Enter to go back): ",
                                     "Enter the second asset id: ",
                                     "\nEnter the first asset id (or press Enter to go back): "])

    # M3, kills the changed "Asset ids must be positive whole numbers" text
    def test_m3_bad_id(self):
        self.check_message("Asset ids must be positive whole numbers", "abc", "2", "")

    # M4, kills the changed "Enter two different asset ids" text
    def test_m4_same_id(self):
        self.check_message("Enter two different asset ids", "1", "1", "")

    # M5, kills the changed "Unable to load assets" text
    def test_m5_load_failed(self):
        self.path.unlink()
        result, output, questions = self.run_menu("1", "2")
        self.assertIs(result, False)
        self.assertIn("Unable to load assets", output.splitlines())

    # M6, kills "__main__" -> "XX__main__XX", running the file on its own opens the menu
    def test_m6_run_as_main(self):
        output = io.StringIO()
        with patch("builtins.input", side_effect=[""]), redirect_stdout(output):
            runpy.run_path(module.__file__, run_name="__main__")
        self.assertIn(" Compare Two Assets", output.getvalue().splitlines())


if __name__ == "__main__":
    unittest.main()