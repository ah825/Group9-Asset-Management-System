# white box testing - loop testing
# tool: unittest
# pick_assets_menu has 2 loops, loop 2 is inside loop 1:
#   loop 1, "while True" the menu itself, it has no top limit so it is tested with 1, 2, m and n passes (m = 5, n = 10)
#   loop 2, "for asset in picked" prints a row for each asset, tested with 1, 2, m, n-1, n and n+1 passes
#   loop 2 cant do 0 passes because the menu goes back to the start when nothing is picked

import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from src.pick_assets import pick_assets_menu

N = 10
M = 5


class TestPickAssetsMenuLoop(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    # writes a file with the given number of assets
    def write_assets(self, count):
        assets = [{"asset_id": i, "name": f"Asset {i:02d}", "category": "Electronics",
                   "value": i * 100, "status": "Available", "location": "Office"} for i in range(1, count + 1)]
        self.path.write_text(json.dumps({"assets": assets}), encoding="utf-8")

    # gives back what the menu returned and printed, and how many passes loop 1 did
    # the first question is asked once in every pass so counting it gives the passes
    def run_menu(self, *answers):
        output = io.StringIO()
        with patch("builtins.input", side_effect=list(answers)) as typed, redirect_stdout(output):
            result = pick_assets_menu(self.path)
        passes = sum("how many assets" in call.args[0] for call in typed.call_args_list)
        return result, output.getvalue(), passes

    # how many rows were printed in each table
    def rows(self, output):
        return [table.count("Asset ") for table in output.split("Assets to check: ")[1:]]

    # loop 1, the menu

    # L1, 1 pass (go back straight away)
    def test_l1_menu_one_pass(self):
        self.write_assets(1)
        result, output, passes = self.run_menu("")
        self.assertIs(result, True)
        self.assertEqual(passes, 1)

    # L2, 2 passes
    def test_l2_menu_two_passes(self):
        self.write_assets(1)
        result, output, passes = self.run_menu("1", "", "")
        self.assertIs(result, True)
        self.assertEqual(passes, 2)
        self.assertEqual(self.rows(output), [1])

    # L3, m passes
    def test_l3_menu_m_passes(self):
        self.write_assets(1)
        result, output, passes = self.run_menu(*(["1", "office"] * (M - 1)), "")
        self.assertIs(result, True)
        self.assertEqual(passes, M)
        self.assertEqual(self.rows(output), [1] * (M - 1))

    # L4, n passes
    def test_l4_menu_n_passes(self):
        self.write_assets(1)
        result, output, passes = self.run_menu(*(["0"] * (N - 1)), "")
        self.assertIs(result, True)
        self.assertEqual(passes, N)
        self.assertEqual(output.count("Enter a whole number of at least 1"), N - 1)

    # L5, 2 passes, the loop is left on the second one because the file cant be loaded
    def test_l5_menu_left_with_false(self):
        self.write_assets(1)
        answers = iter(["1", "", "1", ""])
        output = io.StringIO()

        # the file is deleted after the first pick so the second one fails
        def type_answer(prompt):
            if "Assets to check" in output.getvalue():
                self.path.unlink(missing_ok=True)
            return next(answers)

        with patch("builtins.input", side_effect=type_answer), redirect_stdout(output):
            result = pick_assets_menu(self.path)
        self.assertIs(result, False)
        self.assertEqual(list(answers), [])
        self.assertEqual(self.rows(output.getvalue()), [1])
        self.assertIn("Unable to load assets", output.getvalue())

    # loop 2, printing the rows

    # L6, not reached, there is nothing to pick from so no table is printed
    def test_l6_rows_not_reached(self):
        self.write_assets(0)
        result, output, passes = self.run_menu("1", "", "")
        self.assertIn("No assets to pick from", output)
        self.assertEqual(self.rows(output), [])

    # L7, 1 pass
    def test_l7_rows_one_pass(self):
        self.write_assets(1)
        result, output, passes = self.run_menu("1", "", "")
        self.assertEqual(self.rows(output), [1])

    # L8, 2 passes
    def test_l8_rows_two_passes(self):
        self.write_assets(2)
        result, output, passes = self.run_menu("2", "", "")
        self.assertEqual(self.rows(output), [2])

    # L9, m passes
    def test_l9_rows_m_passes(self):
        self.write_assets(M)
        result, output, passes = self.run_menu(str(M), "", "")
        self.assertEqual(self.rows(output), [M])

    # L10, n - 1 passes
    def test_l10_rows_n_minus_one_passes(self):
        self.write_assets(N - 1)
        result, output, passes = self.run_menu(str(N - 1), "", "")
        self.assertEqual(self.rows(output), [N - 1])

    # L11, n passes
    def test_l11_rows_n_passes(self):
        self.write_assets(N)
        result, output, passes = self.run_menu(str(N), "", "")
        self.assertEqual(self.rows(output), [N])

    # L12, n + 1 passes
    def test_l12_rows_n_plus_one_passes(self):
        self.write_assets(N + 1)
        result, output, passes = self.run_menu(str(N + 1), "", "")
        self.assertEqual(self.rows(output), [N + 1])

    # L13, m passes when there are n assets but only m are asked for
    def test_l13_rows_fewer_than_in_file(self):
        self.write_assets(N)
        result, output, passes = self.run_menu(str(M), "", "")
        self.assertEqual(self.rows(output), [M])

    # L14, n passes when more than n are asked for
    def test_l14_rows_more_than_in_file(self):
        self.write_assets(N)
        result, output, passes = self.run_menu(str(N * 2), "", "")
        self.assertEqual(self.rows(output), [N])

    # both loops together

    # L15, loop 1 does m passes, loop 2 does 1 pass then m passes and isnt reached the other times
    def test_l15_both_loops(self):
        self.write_assets(N)
        result, output, passes = self.run_menu("1", "", "abc", "2", "Garage", str(M), "Office", "")
        self.assertIs(result, True)
        self.assertEqual(passes, M)
        self.assertEqual(self.rows(output), [1, M])


if __name__ == "__main__":
    unittest.main()