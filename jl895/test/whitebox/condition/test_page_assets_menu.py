# white box testing - condition testing
# tool: unittest, input() is faked with patch
# every condition in page_assets_menu is made True and False at least once
# each ValueError in an except is treated as its own condition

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
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture",
        "value": 120, "status": "In Use", "location": "Warehouse"}
VAN = {"asset_id": 3, "name": "Van", "category": "Vehicles",
       "value": 9000, "status": "In Repair", "location": "Garage"}

BAD_NUMBER = "Enter a whole number of at least 1"
LAST_PAGE = "You are already on the last page"
FIRST_PAGE = "You are already on the first page"
NO_PAGE = "That page does not exist"
BAD_OPTION = "Invalid option"
MESSAGES = [BAD_NUMBER, LAST_PAGE, FIRST_PAGE, NO_PAGE, BAD_OPTION,
            "Unable to load assets", "There are no assets to view"]


class TestPageAssetsMenuCondition(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.path.write_text(json.dumps({"assets": [LAPTOP, DESK, VAN]}), encoding="utf-8")

    def tearDown(self):
        self.temp.cleanup()

    # types the answers in, then checks the result, the page numbers shown in order and the messages shown
    def check(self, answers, result, pages, *messages):
        output = io.StringIO()
        with patch("builtins.input", side_effect=answers) as fake_input, redirect_stdout(output):
            self.assertIs(page_assets_menu(self.path), result)
        self.assertEqual(fake_input.call_count, len(answers))
        lines = output.getvalue().splitlines()
        self.assertEqual([line for line in lines if line.startswith("Page ")], pages)
        self.assertEqual([line for line in lines if line in MESSAGES], list(messages))

    # choosing the page size

    # M1 answer == "" -> True
    def test_m1_no_page_size_true(self):
        self.check([""], True, [])

    # M1 -> False, M2 ValueError raised -> True so page_size is 0, M3 page_size >= 1 -> False
    def test_m2_page_size_not_number_true(self):
        self.check(["abc", ""], True, [], BAD_NUMBER)

    # M2 ValueError raised -> False, M3 page_size >= 1 -> False
    def test_m3_page_size_zero_false(self):
        self.check(["0", ""], True, [], BAD_NUMBER)

    # M2 -> False, M3 page_size >= 1 -> True with the smallest page size allowed
    def test_m3_page_size_one_true(self):
        self.check(["1", ""], True, ["Page 1 of 3"])

    # loading the page

    # M4 not isinstance(results, tuple) -> True
    def test_m4_file_not_loaded_true(self):
        self.path.unlink()
        self.check(["2"], False, [], "Unable to load assets")

    # M4 -> False, M5 pages == 0 -> True
    def test_m5_no_pages_true(self):
        self.path.write_text('{"assets": []}', encoding="utf-8")
        self.check(["2"], True, [], "There are no assets to view")

    # M4, M5 -> False, M6 choice == "" -> True
    def test_m4_m5_m6_page_shown(self):
        self.check(["2", ""], True, ["Page 1 of 2"])

    # next page

    # M6 -> False, M7 choice == "1" -> True, M8 page == pages -> False
    def test_m8_next_not_on_last_false(self):
        self.check(["2", "1", ""], True, ["Page 1 of 2", "Page 2 of 2"])

    # M7 -> True, M8 page == pages -> True
    def test_m8_next_on_last_true(self):
        self.check(["3", "1", ""], True, ["Page 1 of 1", "Page 1 of 1"], LAST_PAGE)

    # previous page

    # M7 -> False, M9 choice == "2" -> True, M10 page == 1 -> True
    def test_m10_previous_on_first_true(self):
        self.check(["2", "2", ""], True, ["Page 1 of 2", "Page 1 of 2"], FIRST_PAGE)

    # M9 -> True, M10 page == 1 -> False
    def test_m10_previous_not_on_first_false(self):
        self.check(["2", "1", "2", ""], True, ["Page 1 of 2", "Page 2 of 2", "Page 1 of 2"])

    # going to a page

    # M9 -> False, M11 choice == "3" -> True, M12 ValueError raised -> True so new_page is 0
    def test_m12_page_number_not_number_true(self):
        self.check(["2", "3", "abc", ""], True, ["Page 1 of 2", "Page 1 of 2"], NO_PAGE)

    # M12 -> False, M13 1 <= new_page -> False
    def test_m13_page_number_zero_false(self):
        self.check(["2", "3", "0", ""], True, ["Page 1 of 2", "Page 1 of 2"], NO_PAGE)

    # M13 -> True, M14 new_page <= pages -> False
    def test_m14_page_number_after_last_false(self):
        self.check(["2", "3", "3", ""], True, ["Page 1 of 2", "Page 1 of 2"], NO_PAGE)

    # M13, M14 -> True
    def test_m13_m14_page_exists_true(self):
        self.check(["2", "3", "2", ""], True, ["Page 1 of 2", "Page 2 of 2"])

    # M7, M9, M11 -> False
    def test_m11_not_on_menu_false(self):
        self.check(["2", "4", ""], True, ["Page 1 of 2", "Page 1 of 2"], BAD_OPTION)


if __name__ == "__main__":
    unittest.main()