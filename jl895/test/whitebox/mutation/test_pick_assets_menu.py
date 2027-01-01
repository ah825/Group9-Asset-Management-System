# white box testing - mutation testing
# tool: unittest
# kills the mutants (small changes to the code) that the other pick_assets_menu tests missed
# two of them change the text of a question ("text" -> "XXtextXX") so these tests check all of the text

import io
import json
import runpy
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from src import pick_assets as module
from src.pick_assets import pick_assets_menu

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}


class TestPickAssetsMenuMutation(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.path.write_text(json.dumps({"assets": [LAPTOP]}), encoding="utf-8")

    def tearDown(self):
        self.temp.cleanup()

    # gives back the questions the menu asked
    def questions(self, *answers):
        with patch("builtins.input", side_effect=list(answers)) as fake_input, redirect_stdout(io.StringIO()):
            pick_assets_menu(self.path)
        return [call.args[0] for call in fake_input.call_args_list]

    # M1, kills the change to the number question
    def test_m1_number_question(self):
        self.assertEqual(self.questions(""), ["\nEnter how many assets to pick (or press Enter to go back): "])

    # M2, kills the change to the location question
    def test_m2_location_question(self):
        self.assertEqual(self.questions("1", "", "")[1], "Enter a location (or press Enter for all locations): ")

    # M3, kills "__main__" -> "XX__main__XX", running the file on its own opens the menu
    def test_m3_run_as_main(self):
        output = io.StringIO()
        with patch("builtins.input", side_effect=[""]), redirect_stdout(output):
            runpy.run_path(module.__file__, run_name="__main__")
        self.assertEqual(output.getvalue(), "\n Pick Assets for Audit\n")


if __name__ == "__main__":
    unittest.main()