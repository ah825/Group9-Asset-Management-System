# white box testing - mutation testing
# tool: unittest, input() is faked with patch
# kills the mutants (small changes to the code) that the other page_assets_menu tests missed
# most of them change some text ("text" -> "XXtextXX") so these tests check all of the text

import io
import json
import runpy
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from src import page_assets as module
from src.page_assets import page_assets_menu

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}


class TestPageAssetsMenuMutation(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.path.write_text(json.dumps({"assets": [LAPTOP]}), encoding="utf-8")

    def tearDown(self):
        self.temp.cleanup()

    # gives back the questions the menu asked and what it printed
    def run_menu(self, *answers):
        output = io.StringIO()
        with patch("builtins.input", side_effect=list(answers)) as fake_input, redirect_stdout(output):
            page_assets_menu(self.path)
        return [call.args[0] for call in fake_input.call_args_list], output.getvalue()

    # M1, kills the change to the page size question
    def test_m1_page_size_question(self):
        questions, output = self.run_menu("")
        self.assertEqual(questions,
                         ["\nEnter how many assets to show on each page (or press Enter to go back): "])

    # M2 and M3, kills the changes to options 2 and 3 on the menu
    def test_m2_m3_menu_options(self):
        questions, output = self.run_menu("1", "")
        self.assertTrue(output.endswith("\n1. Next page\n2. Previous page\n3. Go to a page\n"))

    # M4, kills the change to the option question
    def test_m4_option_question(self):
        questions, output = self.run_menu("1", "")
        self.assertEqual(questions[1], "Choose an option (or press Enter to go back): ")

    # M5, kills the change to the page number question
    def test_m5_page_number_question(self):
        questions, output = self.run_menu("1", "3", "1", "")
        self.assertEqual(questions[2], "Enter a page number from 1 to 1: ")

    # M6, kills "__main__" -> "XX__main__XX", running the file on its own opens the menu
    def test_m6_run_as_main(self):
        output = io.StringIO()
        with patch("builtins.input", side_effect=[""]), redirect_stdout(output):
            runpy.run_path(module.__file__, run_name="__main__")
        self.assertEqual(output.getvalue(), "\n Page Through Assets\n")


if __name__ == "__main__":
    unittest.main()