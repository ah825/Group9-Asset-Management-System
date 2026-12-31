# white box testing - concolic testing
# tool: unittest, input() is faked with patch
# run 1 uses real inputs, then each run after it flips one condition from the path, starting from the last
# n = page size typed in, s = n as an int, R = what page_assets returns, t = the number of pages in R
# g = the current page, c = the choice typed in, m = page number typed in, k = m as an int
# enter is pressed at the end to go back unless the menu ends by itself

import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from src.page_assets import page_assets_menu

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
CHAIR = {"asset_id": 2, "name": "Office Chair", "category": "Furniture",
         "value": 60.0, "status": "In Use", "location": "Office"}
VAN = {"asset_id": 3, "name": "Van", "category": "Vehicles",
       "value": 9000.0, "status": "In Use", "location": "Warehouse"}

BAD_NUMBER = "Enter a whole number of at least 1"
LAST_PAGE = "You are already on the last page"
FIRST_PAGE = "You are already on the first page"
NO_PAGE = "That page does not exist"
BAD_OPTION = "Invalid option"
NOT_LOADED = "Unable to load assets"
NO_ASSETS = "There are no assets to view"
MESSAGES = [BAD_NUMBER, LAST_PAGE, FIRST_PAGE, NO_PAGE, BAD_OPTION, NOT_LOADED, NO_ASSETS]


class TestPageAssetsMenuConcolic(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.path.write_text(json.dumps({"assets": [LAPTOP, CHAIR, VAN]}), encoding="utf-8")

    def tearDown(self):
        self.temp.cleanup()

    # types the answers in, then checks the result, the page numbers in order and the only message shown
    def check(self, answers, result, pages, message=None):
        output = io.StringIO()
        with patch("builtins.input", side_effect=answers) as typed, redirect_stdout(output):
            self.assertIs(page_assets_menu(self.path), result)
        self.assertEqual(typed.call_count, len(answers))
        lines = output.getvalue().splitlines()
        self.assertEqual([line for line in lines if line.startswith("Page ")], pages)
        self.assertEqual([line for line in lines if line in MESSAGES], [message] if message else [])

    # run 1 (starting input), n = "2", c = "3", m = "2" then c = "" on the second page, so t = 2
    # path: n isnt "" and n is a whole number and s is at least 1
    #       and R is a tuple and t isnt 0
    #       and c isnt "" and c isnt "1" and c isnt "2" and c is "3"
    #       and m is a whole number and k is at least 1 and k isnt more than t
    #       and c is "" on the second page
    def test_run1_starting_input(self):
        self.check(["2", "3", "2", ""], True, ["Page 1 of 2", "Page 2 of 2"])

    # run 2, flip c is "" on the second page -> c = "2" (g isnt 1 so it goes back to page 1)
    def test_run2_previous_from_second_page(self):
        self.check(["2", "3", "2", "2", ""], True, ["Page 1 of 2", "Page 2 of 2", "Page 1 of 2"])

    # run 3, flip k isnt more than t -> m = "3"
    def test_run3_page_number_too_big(self):
        self.check(["2", "3", "3", ""], True, ["Page 1 of 2", "Page 1 of 2"], NO_PAGE)

    # run 4, flip k is at least 1 -> m = "0"
    def test_run4_page_number_too_small(self):
        self.check(["2", "3", "0", ""], True, ["Page 1 of 2", "Page 1 of 2"], NO_PAGE)

    # run 5, flip m is a whole number -> m = "two"
    def test_run5_page_number_not_whole(self):
        self.check(["2", "3", "two", ""], True, ["Page 1 of 2", "Page 1 of 2"], NO_PAGE)

    # run 6, flip c is "3" -> c = "4"
    def test_run6_choice_not_on_menu(self):
        self.check(["2", "4", ""], True, ["Page 1 of 2", "Page 1 of 2"], BAD_OPTION)

    # run 7, flip c isnt "2" -> c = "2" (g is 1 so there is no previous page)
    def test_run7_previous_on_first_page(self):
        self.check(["2", "2", ""], True, ["Page 1 of 2", "Page 1 of 2"], FIRST_PAGE)

    # run 8, flip c isnt "1" -> c = "1" (adds g isnt t to the path so it goes to page 2)
    def test_run8_next(self):
        self.check(["2", "1", ""], True, ["Page 1 of 2", "Page 2 of 2"])

    # run 9, same as run 8 but flip g isnt t -> n = "3" (everything fits on 1 page so t is 1)
    def test_run9_next_on_last_page(self):
        self.check(["3", "1", ""], True, ["Page 1 of 1", "Page 1 of 1"], LAST_PAGE)

    # run 10, flip c isnt "" -> c = ""
    def test_run10_go_back_from_first_page(self):
        self.check(["2", ""], True, ["Page 1 of 2"])

    # run 11, flip t isnt 0 -> the file has no assets
    def test_run11_no_assets(self):
        self.path.write_text('{"assets": []}', encoding="utf-8")
        self.check(["2"], True, [], NO_ASSETS)

    # run 12, flip R is a tuple -> the file is missing so R is False
    def test_run12_file_missing(self):
        self.path.unlink()
        self.check(["2"], False, [], NOT_LOADED)

    # run 13, flip s is at least 1 -> n = "0"
    def test_run13_page_size_too_small(self):
        self.check(["0", ""], True, [], BAD_NUMBER)

    # run 14, flip n is a whole number -> n = "2.0"
    def test_run14_page_size_not_whole(self):
        self.check(["2.0", ""], True, [], BAD_NUMBER)

    # run 15, flip n isnt "" -> n = ""
    def test_run15_go_back_straight_away(self):
        self.check([""], True, [])


if __name__ == "__main__":
    unittest.main()