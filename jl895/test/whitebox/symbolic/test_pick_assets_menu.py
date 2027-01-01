# white box testing - symbolic execution
# tool: unittest
# one test per path in the symbolic tree, each comment gives the path condition (PC)
# symbols: n = number typed in, c = n as an int, l = location typed in, R = what pick_assets returns
# whole(n) means n can be changed into an int, ok n means whole(n) and c >= 1
# pick_assets is patched so R is a symbol too, its own paths are in test_pick_assets
# the menu loop is unrolled to 2 passes, enter is pressed on the second one to go back (P1 only needs 1)
# the loop that prints the rows is unrolled to at most 2 passes

import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from src.pick_assets import pick_assets_menu

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture",
        "value": 120, "status": "In Use", "location": "Office"}

BAD_NUMBER = "Enter a whole number of at least 1\n"


class TestPickAssetsMenuSymbolic(unittest.TestCase):

    # picked is what pick_assets returns
    # gives back what the menu returned, what it printed and the patched pick_assets
    def run_menu(self, answers, picked=None):
        output = io.StringIO()
        with patch("src.pick_assets.pick_assets", return_value=picked) as pick:
            with patch("builtins.input", side_effect=answers), redirect_stdout(output):
                result = pick_assets_menu("assets.json")
        return result, output.getvalue(), pick

    # checks the names in the table and if the message about fewer assets was shown
    def check_table(self, output, names, fewer):
        self.assertIn(f"Assets to check: {len(names)}\n", output)
        rows = output.split("-\n")[1].splitlines()
        self.assertEqual([row[6:31].strip() for row in rows], names)
        self.assertEqual("could be picked" in output, fewer)

    # P1, n = "" -> True
    def test_p1_go_back(self):
        result, output, pick = self.run_menu([""])
        self.assertIs(result, True)
        self.assertEqual(output, "\n Pick Assets for Audit\n")
        pick.assert_not_called()

    # P2, n != "" and not whole(n) -> bad number message
    def test_p2_not_a_whole_number(self):
        result, output, pick = self.run_menu(["1.5", ""])
        self.assertIs(result, True)
        self.assertIn(BAD_NUMBER, output)
        pick.assert_not_called()

    # P3, whole(n) and c < 1 -> bad number message
    def test_p3_number_too_small(self):
        result, output, pick = self.run_menu(["-1", ""])
        self.assertIs(result, True)
        self.assertIn(BAD_NUMBER, output)
        pick.assert_not_called()

    # P4, ok n and l = "" and not list(R) -> False
    def test_p4_all_load_failed(self):
        result, output, pick = self.run_menu(["1", ""], False)
        self.assertIs(result, False)
        self.assertIn("Unable to load assets\n", output)
        pick.assert_called_once_with(1, None, "assets.json")

    # P5, ok n and l = "" and list(R) and len(R) = 0 -> no assets message
    def test_p5_all_nothing_picked(self):
        result, output, pick = self.run_menu(["1", "", ""], [])
        self.assertIs(result, True)
        self.assertIn("No assets to pick from\n", output)

    # P6, ok n and l = "" and list(R) and len(R) = 1 and c = 1 -> one row
    def test_p6_all_one_row(self):
        result, output, pick = self.run_menu(["1", "", ""], [LAPTOP])
        self.assertIs(result, True)
        self.check_table(output, ["Dell Laptop"], False)

    # P7, ok n and l = "" and list(R) and len(R) = 1 and c > 1 -> fewer assets message, one row
    def test_p7_all_one_row_fewer(self):
        result, output, pick = self.run_menu(["3", "", ""], [LAPTOP])
        self.assertIs(result, True)
        self.assertIn("You asked for 3 but only 1 could be picked\n", output)
        self.check_table(output, ["Dell Laptop"], True)

    # P8, ok n and l = "" and list(R) and len(R) = 2 and c = 2 -> two rows
    def test_p8_all_two_rows(self):
        result, output, pick = self.run_menu(["2", "", ""], [DESK, LAPTOP])
        self.assertIs(result, True)
        self.check_table(output, ["Desk", "Dell Laptop"], False)
        pick.assert_called_once_with(2, None, "assets.json")

    # P9, ok n and l = "" and list(R) and len(R) = 2 and c > 2 -> fewer assets message, two rows
    def test_p9_all_two_rows_fewer(self):
        result, output, pick = self.run_menu(["3", "", ""], [DESK, LAPTOP])
        self.assertIs(result, True)
        self.assertIn("You asked for 3 but only 2 could be picked\n", output)
        self.check_table(output, ["Desk", "Dell Laptop"], True)

    # P10 to P15 are the same as P4 to P9 but with l != "" so the location is used

    # P10, ok n and l != "" and not list(R) -> False
    def test_p10_location_load_failed(self):
        result, output, pick = self.run_menu(["1", "office"], False)
        self.assertIs(result, False)
        self.assertIn("Unable to load assets\n", output)
        pick.assert_called_once_with(1, "office", "assets.json")

    # P11, ok n and l != "" and list(R) and len(R) = 0 -> the same message with the location in it
    def test_p11_location_nothing_picked(self):
        result, output, pick = self.run_menu(["1", "garage", ""], [])
        self.assertIs(result, True)
        self.assertIn("No assets to pick from in 'garage'\n", output)

    # P12, ok n and l != "" and list(R) and len(R) = 1 and c = 1 -> one row
    def test_p12_location_one_row(self):
        result, output, pick = self.run_menu(["1", "office", ""], [DESK])
        self.assertIs(result, True)
        self.check_table(output, ["Desk"], False)

    # P13, ok n and l != "" and list(R) and len(R) = 1 and c > 1 -> fewer assets message, one row
    def test_p13_location_one_row_fewer(self):
        result, output, pick = self.run_menu(["2", "office", ""], [DESK])
        self.assertIs(result, True)
        self.assertIn("You asked for 2 but only 1 could be picked\n", output)
        self.check_table(output, ["Desk"], True)

    # P14, ok n and l != "" and list(R) and len(R) = 2 and c = 2 -> two rows
    def test_p14_location_two_rows(self):
        result, output, pick = self.run_menu(["2", " office ", ""], [LAPTOP, DESK])
        self.assertIs(result, True)
        self.check_table(output, ["Dell Laptop", "Desk"], False)
        pick.assert_called_once_with(2, "office", "assets.json")

    # P15, ok n and l != "" and list(R) and len(R) = 2 and c > 2 -> fewer assets message, two rows
    def test_p15_location_two_rows_fewer(self):
        result, output, pick = self.run_menu(["5", "office", ""], [LAPTOP, DESK])
        self.assertIs(result, True)
        self.assertIn("You asked for 5 but only 2 could be picked\n", output)
        self.check_table(output, ["Dell Laptop", "Desk"], True)


if __name__ == "__main__":
    unittest.main()