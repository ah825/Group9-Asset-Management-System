# white box testing - symbolic execution
# tool: unittest, input() is faked with patch
# one test per path in the symbolic tree, each comment gives the path condition (PC)
# symbols: n = page size typed in, s = n as an int, R = what page_assets returns, W = the assets in R,
#          t = the number of pages in R, g = the current page, c = the choice typed in,
#          m = page number typed in, k = m as an int
# whole(x) means x can be changed into an int, ok n means whole(n) and s >= 1
# page_assets is patched so R is a symbol too, its own paths are in test_page_assets
# each loop is unrolled to at most 2 passes, only P16 needs 3 pages because the first page has no previous page
# enter is pressed at the end of each path to go back unless the menu ends by itself

import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from src.page_assets import page_assets_menu

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture",
        "value": 120, "status": "In Use", "location": "Office"}

BAD_NUMBER = "Enter a whole number of at least 1"
LAST_PAGE = "You are already on the last page"
FIRST_PAGE = "You are already on the first page"
NO_PAGE = "That page does not exist"
BAD_OPTION = "Invalid option"
NOT_LOADED = "Unable to load assets"
NO_ASSETS = "There are no assets to view"
MESSAGES = [BAD_NUMBER, LAST_PAGE, FIRST_PAGE, NO_PAGE, BAD_OPTION, NOT_LOADED, NO_ASSETS]


class TestPageAssetsMenuSymbolic(unittest.TestCase):

    # returned is what page_assets gives back
    # checks the result of the menu, the page numbers in order, the only message shown and the names in each table
    def check(self, answers, returned, result, pages=(), message=None, names=("Dell Laptop",)):
        output = io.StringIO()
        with patch("src.page_assets.page_assets", return_value=returned) as get_page:
            with patch("builtins.input", side_effect=answers) as typed, redirect_stdout(output):
                self.assertIs(page_assets_menu("assets.json"), result)
        self.assertEqual(typed.call_count, len(answers))
        lines = output.getvalue().splitlines()
        self.assertEqual([line for line in lines if line.startswith("Page ")], list(pages))
        self.assertEqual([line for line in lines if line in MESSAGES], [message] if message else [])
        for table in output.getvalue().split("-" * 93 + "\n")[1:]:
            rows = table.split("\nPage ")[0].splitlines()
            self.assertEqual([row[6:31].strip() for row in rows], list(names))
        return get_page

    # P1 to P3 dont get as far as calling page_assets

    # P1, n = "" -> True
    def test_p1_go_back(self):
        get_page = self.check([""], None, True)
        get_page.assert_not_called()

    # P2, n != "" and not whole(n) -> bad number message
    def test_p2_page_size_not_whole(self):
        get_page = self.check(["1.5", ""], None, True, message=BAD_NUMBER)
        get_page.assert_not_called()

    # P3, whole(n) and s < 1 -> bad number message
    def test_p3_page_size_too_small(self):
        get_page = self.check(["-1", ""], None, True, message=BAD_NUMBER)
        get_page.assert_not_called()

    # P4, ok n and not tuple(R) -> False
    def test_p4_load_failed(self):
        get_page = self.check(["5"], False, False, message=NOT_LOADED)
        get_page.assert_called_once_with(1, 5, "assets.json")

    # P5, ok n and tuple(R) and t = 0 -> True
    def test_p5_no_pages(self):
        self.check(["5"], ([], 0), True, message=NO_ASSETS)

    # P6, ok n and tuple(R) and t >= 1 and len(W) = 1 and c = "" -> one row, True
    def test_p6_one_row(self):
        self.check(["5", ""], ([LAPTOP], 1), True, ["Page 1 of 1"])

    # P7, ok n and tuple(R) and t >= 1 and len(W) = 2 and c = "" -> two rows, True
    def test_p7_two_rows(self):
        self.check(["5", ""], ([LAPTOP, DESK], 1), True, ["Page 1 of 1"], names=("Dell Laptop", "Desk"))

    # P8 to P15, ok n and tuple(R) and t >= 1 and len(W) = 1 and g = 1 and

    # P8, c = "1" and g = t -> last page message
    def test_p8_next_on_last_page(self):
        self.check(["1", "1", ""], ([LAPTOP], 1), True, ["Page 1 of 1", "Page 1 of 1"], LAST_PAGE)

    # P9, c = "1" and g != t -> g + 1
    def test_p9_next(self):
        get_page = self.check(["1", "1", ""], ([LAPTOP], 3), True, ["Page 1 of 3", "Page 2 of 3"])
        self.assertEqual([call.args[0] for call in get_page.call_args_list], [1, 2])

    # P10, c = "2" and g = 1 -> first page message
    def test_p10_previous_on_first_page(self):
        self.check(["1", "2", ""], ([LAPTOP], 3), True, ["Page 1 of 3", "Page 1 of 3"], FIRST_PAGE)

    # P11, c = "3" and not whole(m) -> no page message
    def test_p11_page_number_not_whole(self):
        self.check(["1", "3", "two", ""], ([LAPTOP], 3), True, ["Page 1 of 3", "Page 1 of 3"], NO_PAGE)

    # P12, c = "3" and whole(m) and k < 1 -> no page message
    def test_p12_page_number_too_small(self):
        self.check(["1", "3", "-2", ""], ([LAPTOP], 3), True, ["Page 1 of 3", "Page 1 of 3"], NO_PAGE)

    # P13, c = "3" and whole(m) and k > t -> no page message
    def test_p13_page_number_too_big(self):
        self.check(["1", "3", "4", ""], ([LAPTOP], 3), True, ["Page 1 of 3", "Page 1 of 3"], NO_PAGE)

    # P14, c = "3" and whole(m) and k >= 1 and k <= t -> g = k
    def test_p14_go_to_page(self):
        get_page = self.check(["1", "3", "3", ""], ([LAPTOP], 3), True, ["Page 1 of 3", "Page 3 of 3"])
        self.assertEqual([call.args[0] for call in get_page.call_args_list], [1, 3])

    # P15, c != "" and c != "1" and c != "2" and c != "3" -> invalid option message
    def test_p15_choice_not_on_menu(self):
        self.check(["1", "next", ""], ([LAPTOP], 3), True, ["Page 1 of 3", "Page 1 of 3"], BAD_OPTION)

    # P16, same as P9 then c = "2" and g != 1 -> g - 1
    def test_p16_previous(self):
        get_page = self.check(["1", "1", "2", ""], ([LAPTOP], 3), True,
                              ["Page 1 of 3", "Page 2 of 3", "Page 1 of 3"])
        self.assertEqual([call.args[0] for call in get_page.call_args_list], [1, 2, 1])


if __name__ == "__main__":
    unittest.main()