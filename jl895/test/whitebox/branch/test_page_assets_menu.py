# white box testing - branch testing
# tool: unittest, coverage.py (branch coverage)
# smallest set of tests that takes every branch in page_assets_menu at least once
# line numbers are from src/page_assets.py, T = true branch, F = false branch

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


class TestPageAssetsMenuBranch(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_json({"assets": [LAPTOP, DESK]})

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # gives back what the menu returned, what it printed and the page numbers shown in order
    def run_menu(self, *answers):
        output = io.StringIO()
        with patch("builtins.input", side_effect=list(answers)), redirect_stdout(output):
            result = page_assets_menu(self.path)
        pages = [line for line in output.getvalue().splitlines() if line.startswith("Page ")]
        return result, output.getvalue(), pages

    # B1, line 60 F, line 68 T, line 75 T
    def test_b1_load_failed(self):
        self.path.unlink()
        result, output, pages = self.run_menu("2")
        self.assertIs(result, False)
        self.assertIn("Unable to load assets", output)
        self.assertEqual(pages, [])

    # B2, line 66 except taken, line 68 F, line 75 F, line 80 T
    def test_b2_not_a_number_then_no_assets(self):
        self.write_json({"assets": []})
        result, output, pages = self.run_menu("two", "2")
        self.assertIs(result, True)
        self.assertIn("Enter a whole number of at least 1", output)
        self.assertIn("There are no assets to view", output)
        self.assertEqual(pages, [])

    # B3, line 80 F, line 87 enter loop and loop ends, line 103 T and F, line 106 T and F, line 107 T and F,
    #     line 112 T and F, line 113 T and F, line 118 T and F, line 121 except taken, line 123 T and F
    def test_b3_every_option(self):
        result, output, pages = self.run_menu(
            "1",
            "1",         # line 103 F, 106 T and 107 F, goes to page 2
            "1",         # line 107 T, already on the last page
            "2",         # line 106 F, 112 T and 113 F, goes to page 1
            "2",         # line 113 T, already on the first page
            "3", "two",  # line 112 F, 118 T, 121 except taken and 123 F
            "3", "2",    # line 123 T, goes to page 2
            "4",         # line 118 F, not on the menu
            "",          # line 103 T, goes back
        )
        self.assertIs(result, True)
        self.assertEqual(pages, [f"Page {page} of 2" for page in (1, 2, 2, 1, 1, 1, 2, 2)])
        self.assertIn("Dell Laptop", output)
        self.assertIn("Desk", output)
        for message in ("You are already on the last page", "You are already on the first page",
                        "That page does not exist", "Invalid option"):
            self.assertEqual(output.count(message), 1)

    # B4, line 60 T, line 132 T (line 132 F happens when the tests import the file)
    def test_b4_run_as_main(self):
        output = io.StringIO()
        with patch("builtins.input", side_effect=[""]), redirect_stdout(output):
            runpy.run_path(module.__file__, run_name="__main__")
        self.assertIn(" Page Through Assets", output.getvalue())


if __name__ == "__main__":
    unittest.main()