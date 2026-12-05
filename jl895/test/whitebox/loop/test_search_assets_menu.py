# white box testing - loop testing
# tool: unittest
# search_assets_menu has 2 loops, loop 2 is inside loop 1:
#   loop 1, "while True" the menu itself, it has no top limit so it is tested with 1, 2, m and n passes (m = 5, n = 10)
#   loop 2, "for asset in results" prints a row for each asset found, tested with 0, 1, 2, m, n-1, n and n+1 passes

import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from src.search_assets import search_assets_menu

N = 10
M = 5


class TestSearchAssetsMenuLoop(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    # writes a file with the given number of assets, every name has "asset" in it
    def write_assets(self, count):
        assets = []
        for i in range(1, count + 1):
            assets.append({"asset_id": i, "name": f"Asset {i:02d}", "category": "Electronics",
                           "value": 10.0, "status": "Available", "location": "Office"})
        self.path.write_text(json.dumps({"assets": assets}), encoding="utf-8")

    def run_menu(self, *answers):
        output = io.StringIO()
        with patch("builtins.input", side_effect=list(answers)), redirect_stdout(output):
            result = search_assets_menu(self.path)
        return result, output.getvalue()

    # how many rows were printed in the last table
    def last_rows(self, output):
        return output.split("ID    Name")[-1].count("Asset ")

    # loop 1, the menu

    # L1, 1 pass (go back straight away)
    def test_l1_menu_one_pass(self):
        self.write_assets(2)
        result, output = self.run_menu("")
        self.assertIs(result, True)
        self.assertEqual(output.count("1. Search by name"), 1)

    # L2, 2 passes
    def test_l2_menu_two_passes(self):
        self.write_assets(2)
        result, output = self.run_menu("1", "asset", "")
        self.assertIs(result, True)
        self.assertEqual(output.count("1. Search by name"), 2)

    # L3, m passes
    def test_l3_menu_m_passes(self):
        self.write_assets(2)
        result, output = self.run_menu(*(["2", "1"] * (M - 1)), "")
        self.assertEqual(output.count("1. Search by name"), M)
        self.assertEqual(output.count("Assets found: 1"), M - 1)

    # L4, n passes
    def test_l4_menu_n_passes(self):
        self.write_assets(2)
        result, output = self.run_menu(*(["9"] * (N - 1)), "")
        self.assertEqual(output.count("1. Search by name"), N)
        self.assertEqual(output.count("Invalid option"), N - 1)

    # L5, the loop is left on a pass that is not the first when the file cant be loaded
    def test_l5_menu_left_with_false(self):
        self.write_assets(2)
        answers = iter(["1", "asset", "1", "asset"])

        # the file is deleted after the first search so the second one fails
        def type_answer(prompt=""):
            if prompt.startswith("Choose") and "Assets found" in output.getvalue():
                self.path.unlink(missing_ok=True)
            return next(answers)

        output = io.StringIO()
        with patch("builtins.input", side_effect=type_answer), redirect_stdout(output):
            result = search_assets_menu(self.path)
        self.assertIs(result, False)
        self.assertEqual(output.getvalue().count("1. Search by name"), 2)
        self.assertIn("Unable to load assets", output.getvalue())

    # loop 2, printing the rows

    # L6, 0 passes, nothing is found so the table is never printed
    def test_l6_rows_zero_passes(self):
        self.write_assets(N)
        result, output = self.run_menu("1", "sofa", "")
        self.assertIn("No assets found for name 'sofa'", output)
        self.assertNotIn("ID    Name", output)

    # L7, 1 pass
    def test_l7_rows_one_pass(self):
        self.write_assets(1)
        result, output = self.run_menu("1", "asset", "")
        self.assertEqual(self.last_rows(output), 1)
        self.assertIn("Assets found: 1", output)

    # L8, 2 passes
    def test_l8_rows_two_passes(self):
        self.write_assets(2)
        result, output = self.run_menu("1", "asset", "")
        self.assertEqual(self.last_rows(output), 2)
        self.assertIn("Assets found: 2", output)

    # L9, m passes
    def test_l9_rows_m_passes(self):
        self.write_assets(M)
        result, output = self.run_menu("1", "asset", "")
        self.assertEqual(self.last_rows(output), M)
        self.assertIn(f"Assets found: {M}", output)

    # L10, n - 1 passes
    def test_l10_rows_n_minus_one_passes(self):
        self.write_assets(N - 1)
        result, output = self.run_menu("1", "asset", "")
        self.assertEqual(self.last_rows(output), N - 1)
        self.assertIn(f"Assets found: {N - 1}", output)

    # L11, n passes
    def test_l11_rows_n_passes(self):
        self.write_assets(N)
        result, output = self.run_menu("1", "asset", "")
        self.assertEqual(self.last_rows(output), N)
        self.assertIn(f"Assets found: {N}", output)

    # L12, n + 1 passes
    def test_l12_rows_n_plus_one_passes(self):
        self.write_assets(N + 1)
        result, output = self.run_menu("1", "asset", "")
        self.assertEqual(self.last_rows(output), N + 1)
        self.assertIn(f"Assets found: {N + 1}", output)

    # both loops together

    # L13, loop 1 runs m times and loop 2 prints a different number of rows each time
    def test_l13_both_loops(self):
        self.write_assets(N)
        result, output = self.run_menu("1", "asset 0", "1", "asset 1", "2", "3", "1", "asset", "")
        self.assertEqual(output.count("1. Search by name"), M)
        self.assertIn("Assets found: 9", output)
        self.assertIn("Assets found: 1", output)
        self.assertIn(f"Assets found: {N}", output)
        self.assertEqual(self.last_rows(output), N)


if __name__ == "__main__":
    unittest.main()