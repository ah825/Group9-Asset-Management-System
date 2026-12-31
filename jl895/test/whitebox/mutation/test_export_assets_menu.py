# white box testing - mutation testing
# tool: unittest
# kills the mutants (small changes to the code) that the other export_assets_menu tests missed
# most of them change printed text ("text" -> "XXtextXX") so these tests check all of the text

import io
import json
import runpy
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from src import export_assets as module
from src.export_assets import export_assets_menu

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}

NAME_QUESTION = "\nEnter a name for the CSV file (or press Enter to go back): "
DETAILS_QUESTION = "Enter the details to include, separated by commas (or press Enter for all): "
REPLACE_QUESTION = "That file already exists, replace it? (y/n): "


class TestExportAssetsMenuMutation(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.csv_path = Path(self.temp.name) / "report.csv"
        self.path.write_text(json.dumps({"assets": [LAPTOP]}), encoding="utf-8")

    def tearDown(self):
        self.temp.cleanup()

    # gives back what the menu printed and the questions it asked
    def run_menu(self, *answers):
        output = io.StringIO()
        with patch("builtins.input", side_effect=list(answers)) as fake_input, redirect_stdout(output):
            export_assets_menu(self.path)
        return output.getvalue(), [call.args[0] for call in fake_input.call_args_list]

    # M1, kills both changes to the "Details: " line
    def test_m1_whole_screen(self):
        output, questions = self.run_menu("report", "", "")
        self.assertEqual(output, "\n Export Assets to CSV\n"
                                 "Details: asset_id, name, category, value, status, location\n"
                                 "Assets exported: 1\n"
                                 f"Saved to: {self.csv_path}\n")

    # M2, kills the changes to the file name question and the details question
    def test_m2_questions(self):
        output, questions = self.run_menu("report", "", "")
        self.assertEqual(questions, [NAME_QUESTION, DETAILS_QUESTION, NAME_QUESTION])

    # M3, kills the change to the replace question
    def test_m3_replace_question(self):
        self.csv_path.write_text("old report", encoding="utf-8")
        output, questions = self.run_menu("report", "", "n", "")
        self.assertEqual(questions, [NAME_QUESTION, DETAILS_QUESTION, REPLACE_QUESTION, NAME_QUESTION])

    # M4, kills "__main__" -> "XX__main__XX", running the file on its own opens the menu
    def test_m4_run_as_main(self):
        output = io.StringIO()
        with patch("builtins.input", side_effect=[""]), redirect_stdout(output):
            runpy.run_path(module.__file__, run_name="__main__")
        self.assertEqual(output.getvalue(), "\n Export Assets to CSV\n")


if __name__ == "__main__":
    unittest.main()