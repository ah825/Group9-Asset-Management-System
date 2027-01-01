# white box testing - branch testing
# tool: unittest, coverage.py (branch coverage)
# smallest set of tests that takes every branch in main_menu at least once
# an except is counted as a branch too, it is either taken or not taken
# line numbers are from src/main.py, T = true branch, F = false branch, input() is faked with patch

import io
import json
import runpy
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from src import main as module
from src.main import main_menu

LAPTOP = {"asset_id": 2, "name": "Dell Laptop", "category": "Electronics",
          "value": 900.0, "status": "In Use", "location": "Office"}
VAN = {"asset_id": 4, "name": "Van", "category": "Vehicles",
       "value": 5000.0, "status": "Stolen", "location": "Depot"}


class TestMainMenuBranch(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)

    def tearDown(self):
        self.temp.cleanup()

    # B1, line 154 T, the path is a folder
    def test_b1_not_set_up(self):
        output = io.StringIO()
        with redirect_stdout(output):
            self.assertIs(main_menu(self.root), False)
        self.assertIn("Unable to set up the storage file", output.getvalue())

    # B2, line 154 F, line 161 enter loop and loop ends, line 204 enter loop and loop ends,
    #     line 210 enter loop and loop ends, line 168 and line 190 except taken and not taken,
    #     lines 171, 173, 178, 185, 193, 195, 197, 199, 201, 203 and 206 T and F
    def test_b2_every_choice_and_result(self):
        def broken(file_path):
            raise OSError("disk is full")

        path = self.root / "assets.json"
        path.write_text(json.dumps({"assets": [VAN, LAPTOP]}), encoding="utf-8")
        answers = [
            "two",         # line 168 except taken, 171 F and 178 T
            "0", "no",     # line 168 except not taken, 171 T and 173 F
            "6", "",       # line 178 F, 185 T and 190 except not taken
            "8", "",       # line 190 except taken
            "17", "x", "",  # line 185 F and 193 T
            "9", "",       # line 193 F and 195 T
            "3", "5", "",  # line 195 F and 197 T
            "23", "2", "",  # line 197 F and 199 T
            "14", "",      # line 199 F and 201 T
            "21", "",      # line 201 F, 203 T and the loop on line 204
            "16", "",      # line 203 F, 206 T and the loop on line 210
            "15", "",      # line 206 F
            "0", "yes",    # line 173 T
        ]
        output = io.StringIO()
        with patch.dict("src.main.FEATURES", {"Search assets": broken}):
            with patch("builtins.input", side_effect=answers), redirect_stdout(output):
                self.assertIs(main_menu(path), True)

        # what was shown after each list of features
        shown = [menu.split("0. Exit\n")[1] for menu in output.getvalue().split("\n Asset Management System\n")[1:]]
        self.assertEqual(shown, [
            "Choose a number from the menu\n",
            "",
            "\n Page Through Assets\n",
            "Something went wrong: disk is full\n",
            "\n Standardise a status\nUnable to do that, check your answers and the saved assets\n",
            "\n Sort saved assets by id\nDone\n",
            "\n Remove an asset\nNo asset has that id\n",
            "\n Calculate insurance cost\n45.00\n",
            "\n Find duplicate assets\nThere is nothing to show\n",
            "\n Value by location\noffice: 900.0\ndepot: 5000.0\n",
            "\n Find unrecognised statuses\n"
            "ID    Name                     Category            Status        Location               Value\n" +
            "-" * 93 + "\n"
            "4     Van                      Vehicles            Stolen        Depot                 5000.0\n",
            "\n Find available ids\n1, 3\n",
            "Goodbye\n"])

    # B3, line 224 T (line 224 F happens when the tests import the file)
    # PROJECT_ROOT is patched so the real file isnt used
    def test_b3_run_as_main(self):
        output = io.StringIO()
        with patch("src.storage.PROJECT_ROOT", self.root), patch("builtins.input", side_effect=["0", "y"]):
            with redirect_stdout(output):
                runpy.run_path(module.__file__, run_name="__main__")
        self.assertIn(" Asset Management System", output.getvalue())


if __name__ == "__main__":
    unittest.main()