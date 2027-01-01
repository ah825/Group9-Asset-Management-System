# white box testing - statement testing
# tool: unittest, coverage.py (statement coverage)
# smallest set of tests that runs every statement in main_menu at least once
# line numbers are from src/main.py, input() is faked with patch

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

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
DESK = {"asset_id": 3, "name": "Desk", "category": "Furniture",
        "value": 120.0, "status": "Lost", "location": "Office"}


class TestMainMenuStatement(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)

    def tearDown(self):
        self.temp.cleanup()

    # S1, covers lines 154-156 (the file cant be set up because the path is a folder)
    def test_s1_not_set_up(self):
        output = io.StringIO()
        with redirect_stdout(output):
            self.assertIs(main_menu(self.root), False)
        self.assertIn("Unable to set up the storage file", output.getvalue())

    # S2, covers lines 158-221 (every kind of choice and every kind of result)
    def test_s2_every_result(self):
        path = self.root / "assets.json"
        path.write_text(json.dumps({"assets": [LAPTOP, DESK]}), encoding="utf-8")
        answers = [
            "abc",                 # not a number, lines 169 and 179-180
            "0", "n",              # not sure about exiting, line 176
            "8", "",               # search has its own menu, lines 186-187
            "17", "lost", "",      # the feature gives an error, line 191
            "24", "1", "half", "",  # False, line 194
            "9", "",               # True, line 196
            "3", "2", "",          # text, line 198
            "23", "1", "",         # a float, line 200
            "14", "",              # empty, line 202
            "18", "",              # names with values, lines 204-205
            "16", "",              # assets, lines 207-211
            "15", "",              # ids, line 220
            "0", "y",              # exit, lines 174-175
        ]
        output = io.StringIO()
        with patch("src.main.standardise_status", side_effect=OSError("disk is full")):
            with patch("builtins.input", side_effect=answers), redirect_stdout(output):
                self.assertIs(main_menu(path), True)

        # what was shown after each list of features
        shown = [menu.split("0. Exit\n")[1] for menu in output.getvalue().split("\n Asset Management System\n")[1:]]
        self.assertEqual(shown, [
            "Choose a number from the menu\n",
            "",
            "\n Search Assets\n\n1. Search by name\n2. Search by asset id\n",
            "\n Standardise a status\nSomething went wrong: disk is full\n",
            "\n Replacement budget\nUnable to do that, check your answers and the saved assets\n",
            "\n Sort saved assets by id\nDone\n",
            "\n Remove an asset\nNo asset has that id\n",
            "\n Calculate insurance cost\n37.50\n",
            "\n Find duplicate assets\nThere is nothing to show\n",
            "\n Inventory report\ntotal assets: 2\nelectronics: 1\nfurniture: 1\n",
            "\n Find unrecognised statuses\n"
            "ID    Name                     Category            Status        Location               Value\n" +
            "-" * 93 + "\n"
            "3     Desk                     Furniture           Lost          Office                 120.0\n",
            "\n Find available ids\n2\n",
            "Goodbye\n"])

    # S3, covers line 225 (file run on its own opens the menu)
    # PROJECT_ROOT is patched so the real file isnt used
    def test_s3_run_as_main(self):
        output = io.StringIO()
        with patch("src.storage.PROJECT_ROOT", self.root), patch("builtins.input", side_effect=["0", "y"]):
            with redirect_stdout(output):
                runpy.run_path(module.__file__, run_name="__main__")
        self.assertIn(" Asset Management System", output.getvalue())


if __name__ == "__main__":
    unittest.main()