# white box testing - statement testing
# tool: unittest, coverage.py (statement coverage)
# smallest set of tests that runs every statement in page_assets_menu at least once
# line numbers are from src/page_assets.py, input() is faked with patch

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
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture",
        "value": 120.0, "status": "In Use", "location": "Office"}


class TestPageAssetsMenuStatement(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_json({"assets": [LAPTOP, DESK]})

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    def run_menu(self, *answers):
        output = io.StringIO()
        with patch("builtins.input", side_effect=list(answers)), redirect_stdout(output):
            result = page_assets_menu(self.path)
        return result, output.getvalue()

    # S1, covers lines 56-60, 64-65, 68-69, 72-77 (assets cant load)
    def test_s1_file_missing(self):
        self.path.unlink()
        result, output = self.run_menu("1")
        self.assertIs(result, False)
        self.assertIn("Unable to load assets", output)

    # S2, covers lines 66-67, 70 (not a number), 79-82 (no assets)
    def test_s2_not_a_number_then_no_assets(self):
        self.write_json({"assets": []})
        result, output = self.run_menu("abc", "1")
        self.assertIs(result, True)
        self.assertIn("Enter a whole number of at least 1", output)
        self.assertIn("There are no assets to view", output)

    # S3, covers lines 84-129 (pages shown and every option used)
    def test_s3_every_option(self):
        result, output = self.run_menu(
            "1",
            "2",         # already on the first page, line 114
            "1",         # next page, line 110
            "1",         # already on the last page, line 108
            "2",         # previous page, line 116
            "3", "abc",  # page number isnt a number, lines 122 and 126
            "3", "2",    # go to page 2, line 124
            "9",         # not on the menu, line 129
            "",          # go back, line 104
        )
        self.assertIs(result, True)
        self.assertIn("Dell Laptop", output)
        self.assertIn("Desk", output)
        self.assertEqual([line for line in output.splitlines() if line.startswith("Page ")],
                         [f"Page {page} of 2" for page in (1, 1, 2, 2, 1, 1, 2, 2)])
        for message in ("You are already on the first page", "You are already on the last page",
                        "That page does not exist", "Invalid option"):
            self.assertEqual(output.count(message), 1)

    # S4, covers lines 61 (enter to go back) and 133 (file run on its own opens the menu)
    def test_s4_run_as_main(self):
        output = io.StringIO()
        with patch("builtins.input", side_effect=[""]), redirect_stdout(output):
            runpy.run_path(module.__file__, run_name="__main__")
        self.assertIn(" Page Through Assets", output.getvalue())


if __name__ == "__main__":
    unittest.main()