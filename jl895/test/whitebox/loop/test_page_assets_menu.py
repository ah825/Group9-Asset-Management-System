# white box testing - loop testing
# tool: unittest, input() is faked with patch
# page_assets_menu has 3 loops, loop 2 comes after loop 1 and loop 3 is inside loop 2:
#   loop 1, "while True" asks for the page size, it has no top limit so it is tested with 1, 2, m and n passes
#   loop 2, "while True" shows a page, it has no top limit so it is tested with 1, 2, m and n passes (m = 5, n = 10)
#   loop 3, "for asset in shown" prints a row for each asset, tested with 1, 2, m, n-1, n and n+1 passes
#   loop 3 cant do 0 passes because the menu ends when there are no assets to view

import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from src.page_assets import page_assets_menu

N = 10
M = 5


class TestPageAssetsMenuLoop(unittest.TestCase):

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

    # gives back what the menu returned and printed, and how many passes loops 1 and 2 did
    # both loops ask their question once in every pass so counting the questions gives the passes
    def run_menu(self, *answers):
        output = io.StringIO()
        with patch("builtins.input", side_effect=list(answers)) as typed, redirect_stdout(output):
            result = page_assets_menu(self.path)
        questions = [call.args[0] for call in typed.call_args_list]
        loop1 = sum("how many assets" in question for question in questions)
        loop2 = sum("Choose an option" in question for question in questions)
        return result, output.getvalue(), (loop1, loop2)

    # how many rows were printed on each page
    def rows(self, output):
        return [page.count("Asset ") for page in output.split("-" * 93)[1:]]

    # loop 1, asking for the page size

    # L1, 1 pass (go back straight away)
    def test_l1_page_size_one_pass(self):
        self.write_assets(1)
        result, output, passes = self.run_menu("")
        self.assertIs(result, True)
        self.assertEqual(passes, (1, 0))

    # L2, 2 passes
    def test_l2_page_size_two_passes(self):
        self.write_assets(1)
        result, output, passes = self.run_menu("0", "1", "")
        self.assertIs(result, True)
        self.assertEqual(passes, (2, 1))

    # L3, m passes
    def test_l3_page_size_m_passes(self):
        self.write_assets(1)
        result, output, passes = self.run_menu(*(["abc"] * (M - 1)), "1", "")
        self.assertIs(result, True)
        self.assertEqual(passes, (M, 1))
        self.assertEqual(output.count("Enter a whole number of at least 1"), M - 1)

    # L4, n passes
    def test_l4_page_size_n_passes(self):
        self.write_assets(1)
        result, output, passes = self.run_menu(*(["-1"] * (N - 1)), "")
        self.assertIs(result, True)
        self.assertEqual(passes, (N, 0))
        self.assertEqual(output.count("Enter a whole number of at least 1"), N - 1)

    # loop 2, showing a page

    # L5, 1 pass (go back after the first page)
    def test_l5_pages_one_pass(self):
        self.write_assets(N)
        result, output, passes = self.run_menu("1", "")
        self.assertIs(result, True)
        self.assertEqual(passes, (1, 1))
        self.assertIn("Page 1 of 10\n", output)

    # L6, 2 passes
    def test_l6_pages_two_passes(self):
        self.write_assets(N)
        result, output, passes = self.run_menu("1", "1", "")
        self.assertIs(result, True)
        self.assertEqual(passes, (1, 2))
        self.assertIn("Page 2 of 10\n", output)

    # L7, m passes
    def test_l7_pages_m_passes(self):
        self.write_assets(N)
        result, output, passes = self.run_menu("1", *(["1"] * (M - 1)), "")
        self.assertIs(result, True)
        self.assertEqual(passes, (1, M))
        self.assertIn(f"Page {M} of 10\n", output)

    # L8, n passes, next is used until the last page is reached
    def test_l8_pages_n_passes(self):
        self.write_assets(N)
        result, output, passes = self.run_menu("1", *(["1"] * (N - 1)), "")
        self.assertIs(result, True)
        self.assertEqual(passes, (1, N))
        for page in range(1, N + 1):
            self.assertEqual(output.count(f"Page {page} of 10\n"), 1)

    # L9, 2 passes, the loop is left on the second one because the file cant be loaded
    def test_l9_pages_left_with_false(self):
        self.write_assets(2)
        answers = iter(["1", "1"])
        output = io.StringIO()

        # the file is deleted after the first page is shown so the second one fails
        def type_answer(prompt):
            if "Page 1 of 2" in output.getvalue():
                self.path.unlink()
            return next(answers)

        with patch("builtins.input", side_effect=type_answer), redirect_stdout(output):
            result = page_assets_menu(self.path)
        self.assertIs(result, False)
        self.assertEqual(list(answers), [])
        self.assertEqual(self.rows(output.getvalue()), [1])
        self.assertIn("Unable to load assets", output.getvalue())

    # loop 3, printing the rows

    # L10, not reached, there are no assets so no table is printed
    def test_l10_rows_not_reached(self):
        self.write_assets(0)
        result, output, passes = self.run_menu("1")
        self.assertIs(result, True)
        self.assertIn("There are no assets to view", output)
        self.assertEqual(self.rows(output), [])

    # L11, 1 pass
    def test_l11_rows_one_pass(self):
        self.write_assets(1)
        result, output, passes = self.run_menu("20", "")
        self.assertEqual(self.rows(output), [1])

    # L12, 2 passes
    def test_l12_rows_two_passes(self):
        self.write_assets(2)
        result, output, passes = self.run_menu("20", "")
        self.assertEqual(self.rows(output), [2])

    # L13, m passes
    def test_l13_rows_m_passes(self):
        self.write_assets(M)
        result, output, passes = self.run_menu("20", "")
        self.assertEqual(self.rows(output), [M])

    # L14, n - 1 passes
    def test_l14_rows_n_minus_one_passes(self):
        self.write_assets(N - 1)
        result, output, passes = self.run_menu("20", "")
        self.assertEqual(self.rows(output), [N - 1])

    # L15, n passes
    def test_l15_rows_n_passes(self):
        self.write_assets(N)
        result, output, passes = self.run_menu("20", "")
        self.assertEqual(self.rows(output), [N])

    # L16, n + 1 passes
    def test_l16_rows_n_plus_one_passes(self):
        self.write_assets(N + 1)
        result, output, passes = self.run_menu("20", "")
        self.assertEqual(self.rows(output), [N + 1])

    # the loops together

    # L17, loop 2 does 3 passes and loop 3 does m passes on the full pages and 1 pass on the last page
    def test_l17_rows_change_on_last_page(self):
        self.write_assets(N + 1)
        result, output, passes = self.run_menu(str(M), "1", "1", "")
        self.assertEqual(passes, (1, 3))
        self.assertEqual(self.rows(output), [M, M, 1])

    # L18, loop 1 does 2 passes, loop 2 does m passes and loop 3 does 2 passes each time
    def test_l18_all_loops(self):
        self.write_assets(4)
        result, output, passes = self.run_menu("two", "2", "2", "1", "3", "9", "x", "")
        self.assertIs(result, True)
        self.assertEqual(passes, (2, M))
        self.assertEqual(self.rows(output), [2] * M)


if __name__ == "__main__":
    unittest.main()