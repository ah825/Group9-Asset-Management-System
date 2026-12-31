# white box testing - loop testing
# tool: unittest
# compare_assets_menu has 3 loops, loop 2 and loop 3 are both inside loop 1:
#   loop 1, "while True" the menu itself, it has no top limit so it is tested with 1, 2, m and n passes (m = 5, n = 10)
#   loop 2, "for asset_id in missing" prints the ids that dont exist, it does 1 or 2 passes or isnt reached at all
#   loop 3, "for field, ... in details" prints a row for each detail, it always does 5 passes or isnt reached at all
# loop 2 and loop 3 cant both be reached in the same pass of loop 1

import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from src.compare_assets import compare_assets_menu

N = 10
M = 5

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "status": "Available", "location": "Office", "value": 750.0}
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture",
        "status": "In Use", "location": "Office", "value": 120}


class TestCompareAssetsMenuLoop(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.path.write_text(json.dumps({"assets": [LAPTOP, DESK]}), encoding="utf-8")

    def tearDown(self):
        self.temp.cleanup()

    # returns the result, what was printed and how many times the first id was asked for
    def run_menu(self, *answers):
        output = io.StringIO()
        with patch("builtins.input", side_effect=list(answers)) as typed, redirect_stdout(output):
            result = compare_assets_menu(self.path)
        passes = sum("first asset id" in call.args[0] for call in typed.call_args_list)
        return result, output.getvalue(), passes

    # the detail at the start of each row in the last table
    def last_rows(self, output):
        rows = output.split("-\n")[-1].split("Difference in value")[0]
        return [row.split()[0] for row in rows.splitlines()]

    # loop 1, the menu

    # L1, 1 pass (go back straight away)
    def test_l1_menu_one_pass(self):
        result, output, passes = self.run_menu("")
        self.assertIs(result, True)
        self.assertEqual(passes, 1)

    # L2, 2 passes
    def test_l2_menu_two_passes(self):
        result, output, passes = self.run_menu("1", "2", "")
        self.assertIs(result, True)
        self.assertEqual(passes, 2)
        self.assertEqual(output.count("Difference in value"), 1)

    # L3, m passes
    def test_l3_menu_m_passes(self):
        result, output, passes = self.run_menu(*(["1", "2"] * (M - 1)), "")
        self.assertIs(result, True)
        self.assertEqual(passes, M)
        self.assertEqual(output.count("Difference in value"), M - 1)

    # L4, n passes
    def test_l4_menu_n_passes(self):
        result, output, passes = self.run_menu(*(["abc", "2"] * (N - 1)), "")
        self.assertIs(result, True)
        self.assertEqual(passes, N)
        self.assertEqual(output.count("Asset ids must be positive whole numbers"), N - 1)

    # L5, the loop is left on a pass that is not the first when the file cant be loaded
    def test_l5_menu_left_with_false(self):
        answers = iter(["1", "2", "1", "2"])
        output = io.StringIO()

        # the file is deleted after the first table so the second pass fails
        def type_answer(prompt=""):
            if "Difference in value" in output.getvalue():
                self.path.unlink(missing_ok=True)
            return next(answers)

        with patch("builtins.input", side_effect=type_answer), redirect_stdout(output):
            result = compare_assets_menu(self.path)
        self.assertIs(result, False)
        self.assertEqual(output.getvalue().count("Difference in value"), 1)
        self.assertIn("Unable to load assets", output.getvalue())

    # loop 2, printing the missing ids

    # L6, not reached, both assets exist
    def test_l6_missing_not_reached(self):
        result, output, passes = self.run_menu("1", "2", "")
        self.assertNotIn("No asset found", output)

    # L7, 1 pass, one of the ids doesnt exist
    def test_l7_missing_one_pass(self):
        result, output, passes = self.run_menu("1", "9", "")
        self.assertEqual(output.count("No asset found"), 1)
        self.assertIn("No asset found with id 9\n", output)

    # L8, 2 passes, both ids dont exist
    def test_l8_missing_two_passes(self):
        result, output, passes = self.run_menu("8", "9", "")
        self.assertEqual(output.count("No asset found"), 2)
        self.assertIn("No asset found with id 8\nNo asset found with id 9\n", output)

    # loop 3, printing the rows

    # L9, not reached, an asset is missing so no table is printed
    def test_l9_rows_not_reached(self):
        result, output, passes = self.run_menu("9", "2", "")
        self.assertNotIn("Detail", output)

    # L10, 5 passes, one row for each detail in order
    def test_l10_rows_five_passes(self):
        result, output, passes = self.run_menu("1", "2", "")
        self.assertEqual(self.last_rows(output), ["Name", "Category", "Status", "Location", "Value"])

    # all the loops together

    # L11, loop 1 runs m times, loop 2 runs 2 times then 1 time and loop 3 runs 5 times
    def test_l11_all_loops(self):
        result, output, passes = self.run_menu("8", "9", "1", "1", "1", "9", "2", "1", "")
        self.assertIs(result, True)
        self.assertEqual(passes, M)
        self.assertEqual(output.count("No asset found"), 3)
        self.assertEqual(output.count("Enter two different asset ids"), 1)
        self.assertEqual(output.count("Difference in value"), 1)
        self.assertEqual(len(self.last_rows(output)), 5)


if __name__ == "__main__":
    unittest.main()