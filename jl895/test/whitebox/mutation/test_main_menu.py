# white box testing - mutation testing
# tool: unittest, input() is faked with patch
# kills the mutants (small changes to the code) that the other main_menu tests missed
# one other mutant survives because it is equivalent (it never changes the result):
#   choice = -1 -> choice = -2, neither of them is on the menu so the same message is shown

import io
import runpy
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from src import main as module
from src.main import main_menu


class TestMainMenuMutation(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)

    def tearDown(self):
        self.temp.cleanup()

    # gives back the questions the menu asked
    def run_menu(self, *answers):
        with patch("builtins.input", side_effect=list(answers)) as fake_input, redirect_stdout(io.StringIO()):
            main_menu(self.root / "assets.json")
        return [call.args[0] for call in fake_input.call_args_list]

    # M1 and M2, kills the changes to the feature question and the exit question
    def test_m1_m2_exit_questions(self):
        questions = self.run_menu("0", "y")
        self.assertEqual(questions, ["Choose a feature: ", "Are you sure you want to exit? (y/n): "])

    # M3, kills the change to the question after a feature is done
    def test_m3_go_back_question(self):
        questions = self.run_menu("18", "", "0", "y")
        self.assertEqual(questions[1], "\nPress Enter to go back to the main menu")

    # M4, kills "__main__" -> "XX__main__XX", running the file on its own opens the menu
    # PROJECT_ROOT is patched so the real file isnt used
    def test_m4_run_as_main(self):
        output = io.StringIO()
        with patch("src.storage.PROJECT_ROOT", self.root), patch("builtins.input", side_effect=["0", "y"]):
            with redirect_stdout(output):
                runpy.run_path(module.__file__, run_name="__main__")
        self.assertTrue(output.getvalue().startswith("\n Asset Management System\n1. Add an asset\n"))
        self.assertTrue(output.getvalue().endswith("24. Replacement budget\n0. Exit\nGoodbye\n"))


if __name__ == "__main__":
    unittest.main()