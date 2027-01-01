# white box testing - loop testing
# tool: unittest
# highest_lowest_assets_menu has 3 loops, loop 2 is inside loop 1 and loop 3 is inside loop 2:
#   loop 1, "while True" the menu itself, it has no top limit so it is tested with 1, 2, m and n passes (m = 5, n = 10)
#   loop 2, "for title, assets in ..." prints the two tables, it always does 2 passes or isnt reached at all
#   loop 3, "for asset in assets" prints a row for each asset, tested with 1, 2, m, n-1, n and n+1 passes
#   loop 3 cant do 0 passes because the menu goes back to the start when nothing is found

import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from src.highest_lowest_assets import highest_lowest_assets_menu

N = 10
M = 5


class TestHighestLowestAssetsMenuLoop(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    # writes a file with the given number of tied highest assets and tied lowest assets
    def write_assets(self, highest, lowest):
        assets = []
        for i, value in enumerate([900] * highest + [100] * lowest, 1):
            assets.append({"asset_id": i, "name": f"Asset {i:02d}", "category": "Electronics",
                           "value": value, "status": "Available", "location": "Office"})
        self.path.write_text(json.dumps({"assets": assets}), encoding="utf-8")

    def run_menu(self, *answers):
        output = io.StringIO()
        with patch("builtins.input", side_effect=list(answers)), redirect_stdout(output):
            result = highest_lowest_assets_menu(self.path)
        return result, output.getvalue()

    # how many rows were printed in the last highest table and the last lowest table
    def last_rows(self, output):
        highest, lowest = output.split("Highest value\n")[-1].split("Lowest value\n")
        return highest.count("Asset "), lowest.count("Asset ")

    # loop 1, the menu

    # L1, 1 pass (go back straight away)
    def test_l1_menu_one_pass(self):
        self.write_assets(1, 1)
        result, output = self.run_menu("")
        self.assertIs(result, True)
        self.assertEqual(output.count("1. Check all assets"), 1)

    # L2, 2 passes
    def test_l2_menu_two_passes(self):
        self.write_assets(1, 1)
        result, output = self.run_menu("1", "")
        self.assertIs(result, True)
        self.assertEqual(output.count("1. Check all assets"), 2)

    # L3, m passes
    def test_l3_menu_m_passes(self):
        self.write_assets(1, 1)
        result, output = self.run_menu(*(["2", "electronics"] * (M - 1)), "")
        self.assertEqual(output.count("1. Check all assets"), M)
        self.assertEqual(output.count("Highest value\n"), M - 1)

    # L4, n passes
    def test_l4_menu_n_passes(self):
        self.write_assets(1, 1)
        result, output = self.run_menu(*(["9"] * (N - 1)), "")
        self.assertEqual(output.count("1. Check all assets"), N)
        self.assertEqual(output.count("Invalid option"), N - 1)

    # L5, the loop is left on a pass that is not the first when the file cant be loaded
    def test_l5_menu_left_with_false(self):
        self.write_assets(1, 1)
        answers = iter(["1", "1"])

        # the file is deleted after the first check so the second one fails
        def type_answer(prompt=""):
            if "Lowest value" in output.getvalue():
                self.path.unlink(missing_ok=True)
            return next(answers)

        output = io.StringIO()
        with patch("builtins.input", side_effect=type_answer), redirect_stdout(output):
            result = highest_lowest_assets_menu(self.path)
        self.assertIs(result, False)
        self.assertEqual(output.getvalue().count("1. Check all assets"), 2)
        self.assertIn("Unable to load assets", output.getvalue())

    # loop 2, printing the two tables

    # L6, not reached, nothing is found so no tables are printed
    def test_l6_tables_not_reached(self):
        self.write_assets(0, 0)
        result, output = self.run_menu("1", "")
        self.assertIn("No assets with a valid value found", output)
        self.assertNotIn("ID    Name", output)

    # L7, 2 passes, the highest table is printed and then the lowest
    def test_l7_tables_two_passes(self):
        self.write_assets(1, 1)
        result, output = self.run_menu("1", "")
        self.assertEqual(output.count("ID    Name"), 2)
        self.assertLess(output.index("Highest value\n"), output.index("Lowest value\n"))

    # loop 3, printing the rows

    # L8, 1 pass for both tables
    def test_l8_rows_one_pass(self):
        self.write_assets(1, 1)
        result, output = self.run_menu("1", "")
        self.assertEqual(self.last_rows(output), (1, 1))

    # L9, 2 passes for the highest and 1 for the lowest
    def test_l9_rows_two_passes(self):
        self.write_assets(2, 1)
        result, output = self.run_menu("1", "")
        self.assertEqual(self.last_rows(output), (2, 1))

    # L10, 1 pass for the highest and m for the lowest
    def test_l10_rows_m_passes(self):
        self.write_assets(1, M)
        result, output = self.run_menu("1", "")
        self.assertEqual(self.last_rows(output), (1, M))

    # L11, n - 1 passes for the highest and 1 for the lowest
    def test_l11_rows_n_minus_one_passes(self):
        self.write_assets(N - 1, 1)
        result, output = self.run_menu("1", "")
        self.assertEqual(self.last_rows(output), (N - 1, 1))

    # L12, 1 pass for the highest and n for the lowest
    def test_l12_rows_n_passes(self):
        self.write_assets(1, N)
        result, output = self.run_menu("1", "")
        self.assertEqual(self.last_rows(output), (1, N))

    # L13, n + 1 passes for both tables
    def test_l13_rows_n_plus_one_passes(self):
        self.write_assets(N + 1, N + 1)
        result, output = self.run_menu("1", "")
        self.assertEqual(self.last_rows(output), (N + 1, N + 1))

    # all the loops together

    # L14, loop 1 runs m times, the tables are printed twice and loop 3 runs m times then 2 times
    def test_l14_all_loops(self):
        self.write_assets(M, 2)
        result, output = self.run_menu("1", "2", "vehicles", "9", "2", "electronics", "")
        self.assertIs(result, True)
        self.assertEqual(output.count("1. Check all assets"), M)
        self.assertEqual(output.count("ID    Name"), 4)
        self.assertEqual(output.count("Asset "), 2 * (M + 2))
        self.assertEqual(self.last_rows(output), (M, 2))


if __name__ == "__main__":
    unittest.main()