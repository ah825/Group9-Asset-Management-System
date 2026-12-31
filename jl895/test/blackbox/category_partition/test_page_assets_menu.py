# black box testing - category partition
# test cases come from the spec in page_assets_menu.txt
# input() is faked with patch so each test types a list of answers into the menu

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
DESK = {"asset_id": 2, "name": "Standing Desk", "category": "Furniture",
        "value": 120, "status": "In Use", "location": "Office"}
VAN = {"asset_id": 3, "name": "Van", "category": "Vehicles",
       "value": 9000, "status": "In Repair", "location": "Warehouse"}
CHAIR = {"asset_id": 4, "name": "Office Chair", "category": "Furniture",
         "value": 60.5, "status": "Available", "location": "Warehouse"}
PHONE = {"asset_id": 5, "name": "Desk Phone", "category": "Electronics",
         "value": 40, "status": "Retired", "location": "Store Room"}

# how the pages should look when 2 assets are shown on each page
HEADER = "ID    Name                     Category            Status        Location               Value\n"
LINE = "-" * 93 + "\n"
PAGE_1 = ("1     Dell Laptop              Electronics         Available     Office                 750.0\n"
          "2     Standing Desk            Furniture           In Use        Office                   120\n"
          "Page 1 of 3")
PAGE_2 = ("3     Van                      Vehicles            In Repair     Warehouse               9000\n"
          "4     Office Chair             Furniture           Available     Warehouse               60.5\n"
          "Page 2 of 3")
PAGE_3 = ("5     Desk Phone               Electronics         Retired       Store Room                40\n"
          "Page 3 of 3")

BAD_NUMBER = "Enter a whole number of at least 1\n"
LAST_PAGE = "You are already on the last page\n"
FIRST_PAGE = "You are already on the first page\n"
NO_PAGE = "That page does not exist\n"
NO_ASSETS = "There are no assets to view\n"
BAD_OPTION = "Invalid option\n"
MESSAGES = [BAD_NUMBER, LAST_PAGE, FIRST_PAGE, NO_PAGE, NO_ASSETS, BAD_OPTION]


class TestPageAssetsMenuCategoryPartition(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_json({"assets": [LAPTOP, DESK, VAN, CHAIR, PHONE]})

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # types the answers into the menu and gives back what it returned and printed
    def run_menu(self, *answers, file_path="use temp file"):
        if file_path == "use temp file":
            file_path = self.path
        output = io.StringIO()
        with patch("builtins.input", side_effect=list(answers)), redirect_stdout(output):
            result = page_assets_menu(file_path)
        return result, output.getvalue()

    # checks every page that was shown, in order, and that only the right message was shown
    def check(self, pages, *answers, message=None):
        result, output = self.run_menu(*answers)
        self.assertIs(result, True)
        self.assertEqual([page.split("\n\n")[0] for page in output.split(HEADER + LINE)[1:]], pages)
        self.assertEqual([text for text in MESSAGES if text in output], [message] if message else [])

    # combined cases, 2 assets are shown on each page

    # TC1 - on the first page, next
    def test_tc1_first_next(self):
        self.check([PAGE_1, PAGE_2], "2", "1", "")

    # TC2 - on the first page, previous
    def test_tc2_first_previous(self):
        self.check([PAGE_1, PAGE_1], "2", "2", "", message=FIRST_PAGE)

    # TC3 - on the first page, go to a page
    def test_tc3_first_go_to(self):
        self.check([PAGE_1, PAGE_3], "2", "3", "3", "")

    # TC4 - on the middle page, next
    def test_tc4_middle_next(self):
        self.check([PAGE_1, PAGE_2, PAGE_3], "2", "1", "1", "")

    # TC5 - on the middle page, previous
    def test_tc5_middle_previous(self):
        self.check([PAGE_1, PAGE_2, PAGE_1], "2", "1", "2", "")

    # TC6 - on the middle page, go to a page
    def test_tc6_middle_go_to(self):
        self.check([PAGE_1, PAGE_2, PAGE_1], "2", "1", "3", "1", "")

    # TC7 - on the last page, next
    def test_tc7_last_next(self):
        self.check([PAGE_1, PAGE_3, PAGE_3], "2", "3", "3", "1", "", message=LAST_PAGE)

    # TC8 - on the last page, previous
    def test_tc8_last_previous(self):
        self.check([PAGE_1, PAGE_3, PAGE_2], "2", "3", "3", "2", "")

    # TC9 - on the last page, go to a page
    def test_tc9_last_go_to(self):
        self.check([PAGE_1, PAGE_3, PAGE_2], "2", "3", "3", "3", "2", "")

    # single cases

    # TC10 - page size is more than the number of assets so there is only 1 page
    def test_tc10_page_size_more_than_assets(self):
        result, output = self.run_menu("20", "")
        self.assertIs(result, True)
        self.assertIn("Page 1 of 1\n", output)
        for name in ("Dell Laptop", "Standing Desk", "Van", "Office Chair", "Desk Phone"):
            self.assertIn(name, output)

    # TC11 - spaces around the page size are ignored
    def test_tc11_page_size_with_spaces(self):
        self.check([PAGE_1], "  2 ", "")

    # TC12 - enter straight away to go back
    def test_tc12_enter_for_page_size(self):
        result, output = self.run_menu("")
        self.assertIs(result, True)
        self.assertEqual(output, "\n Page Through Assets\n")

    # TC13 - enter on the first page to go back
    def test_tc13_enter_for_choice(self):
        self.check([PAGE_1], "2", "")

    # TC14 - no assets in the file
    def test_tc14_no_assets(self):
        self.write_json({"assets": []})
        self.check([], "2", message=NO_ASSETS)

    # TC15 - details that are missing are shown as N/A
    def test_tc15_details_missing(self):
        self.write_json({"assets": [{"colour": "red"}]})
        self.check(["N/A   N/A                      N/A                 N/A           N/A                      N/A\n"
                    "Page 1 of 1"], "2", "")

    # TC16 - no file path given so it uses the default file
    def test_tc16_default_path(self):
        data = Path(self.temp.name) / "data"
        data.mkdir()
        (data / "assets.json").write_text(json.dumps({"assets": [VAN]}), encoding="utf-8")
        with patch("src.page_assets.PROJECT_ROOT", Path(self.temp.name)):
            result, output = self.run_menu("2", "", file_path=None)
        self.assertIs(result, True)
        self.assertIn("Van", output)
        self.assertIn("Page 1 of 1\n", output)

    # error cases

    # TC17 - page size is zero
    def test_tc17_page_size_zero(self):
        self.check([], "0", "", message=BAD_NUMBER)

    # TC18 - page size is negative
    def test_tc18_page_size_negative(self):
        self.check([], "-2", "", message=BAD_NUMBER)

    # TC19 - page size is a decimal number
    def test_tc19_page_size_decimal(self):
        self.check([], "2.5", "", message=BAD_NUMBER)

    # TC20 - page size isnt a number
    def test_tc20_page_size_not_number(self):
        self.check([], "two", "", message=BAD_NUMBER)

    # TC21 - choice isnt on the menu
    def test_tc21_choice_not_on_menu(self):
        self.check([PAGE_1, PAGE_1], "2", "4", "", message=BAD_OPTION)

    # TC22 - go to page zero
    def test_tc22_page_number_zero(self):
        self.check([PAGE_1, PAGE_1], "2", "3", "0", "", message=NO_PAGE)

    # TC23 - go to a page after the last one
    def test_tc23_page_number_after_last(self):
        self.check([PAGE_1, PAGE_1], "2", "3", "4", "", message=NO_PAGE)

    # TC24 - go to a page that isnt a number
    def test_tc24_page_number_not_number(self):
        self.check([PAGE_1, PAGE_1], "2", "3", "last", "", message=NO_PAGE)

    # TC25 - page number is left blank
    def test_tc25_page_number_blank(self):
        self.check([PAGE_1, PAGE_1], "2", "3", "", "", message=NO_PAGE)

    # TC26 - file is missing or broken so the menu stops
    def test_tc26_file_missing_or_broken(self):
        for broken in ("missing", "{not valid json"):
            if broken == "missing":
                self.path.unlink()
            else:
                self.path.write_text(broken, encoding="utf-8")
            result, output = self.run_menu("2")
            self.assertIs(result, False)
            self.assertIn("Unable to load assets\n", output)


if __name__ == "__main__":
    unittest.main()