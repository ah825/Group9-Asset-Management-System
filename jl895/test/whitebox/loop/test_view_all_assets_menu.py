# white box testing - loop testing
# tool: unittest
# view_all_assets_menu has 6 loops, loops 2 to 6 are all inside loop 1:
#   loop 1, "while True" the menu itself, it has no top limit so it is tested with 1, 2, m and n passes (m = 5, n = 10)
#   loop 2, "for asset in all_assets if asset in in_category" keeps the assets in the chosen category
#   loop 3, "for asset in shown" prints a row for each asset, tested with 0, 1, 2, m, n-1, n and n+1 passes
#   loop 4, "for number, field in enumerate(FIELDS)" prints the fields to sort by (fixed 6 passes)
#   loop 5, "for asset in all_assets" collects the existing categories, tested with 0, 1, 2, m, n-1, n and n+1 passes
#   loop 6, "for number, option in enumerate(options)" prints the categories to pick from

import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from src.view_all_assets import view_all_assets_menu

N = 10
M = 5


class TestViewAllAssetsMenuLoop(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    # writes a file with the given number of assets, each one in its own category
    # unless same is given, then that many of them are all in Office
    def write_assets(self, count, same=0):
        assets = []
        for i in range(1, count + 1):
            assets.append({"asset_id": i, "name": f"Asset {i}", "value": 10.0, "status": "Available",
                           "location": "Warehouse", "category": "Office" if i <= same else f"Type {i:02d}"})
        self.path.write_text(json.dumps({"assets": assets}), encoding="utf-8")

    def run_menu(self, *answers):
        output = io.StringIO()
        with patch("builtins.input", side_effect=list(answers)), redirect_stdout(output):
            result = view_all_assets_menu(self.path)
        return result, output.getvalue()

    # how many rows were printed in the last table
    def last_rows(self, output):
        return output.split("Sorted by:")[-1].count("Asset ")

    # loop 1, the menu

    # L1, 1 pass (go back straight away)
    def test_l1_menu_one_pass(self):
        self.write_assets(2)
        result, output = self.run_menu("")
        self.assertIs(result, True)
        self.assertEqual(output.count("Sorted by:"), 1)

    # L2, 2 passes
    def test_l2_menu_two_passes(self):
        self.write_assets(2)
        result, output = self.run_menu("1", "2", "1", "")
        self.assertEqual(output.count("Sorted by:"), 2)

    # L3, m passes
    def test_l3_menu_m_passes(self):
        self.write_assets(2)
        result, output = self.run_menu(*(["2", "1"] * (M - 1)), "")
        self.assertEqual(output.count("Sorted by:"), M)

    # L4, n passes
    def test_l4_menu_n_passes(self):
        self.write_assets(2)
        result, output = self.run_menu(*(["9"] * (N - 1)), "")
        self.assertEqual(output.count("Sorted by:"), N)
        self.assertEqual(output.count("Invalid option"), N - 1)

    # loop 2, keeping the assets in the chosen category, always n passes but a different number kept

    # L5, 1 kept
    def test_l5_category_one_kept(self):
        self.write_assets(N, same=1)
        result, output = self.run_menu("2", "1", "")
        self.assertIn("Category: Office", output)
        self.assertEqual(self.last_rows(output), 1)

    # L6, m kept
    def test_l6_category_m_kept(self):
        self.write_assets(N, same=M)
        result, output = self.run_menu("2", "1", "")
        self.assertEqual(self.last_rows(output), M)

    # L7, all n kept
    def test_l7_category_n_kept(self):
        self.write_assets(N, same=N)
        result, output = self.run_menu("2", "1", "")
        self.assertEqual(self.last_rows(output), N)

    # L8, 0 passes, the file is emptied after the category was picked
    def test_l8_category_zero_passes(self):
        self.write_assets(1, same=1)
        answers = iter(["2", "1", ""])

        def type_answer(prompt=""):
            answer = next(answers)
            if answer == "1":
                self.write_assets(0)
            return answer

        output = io.StringIO()
        with patch("builtins.input", side_effect=type_answer), redirect_stdout(output):
            result = view_all_assets_menu(self.path)
        self.assertIs(result, True)
        self.assertIn("Category: Office", output.getvalue())
        self.assertEqual(self.last_rows(output.getvalue()), 0)

    # loop 3, printing the rows

    # L9, 0 passes
    def test_l9_rows_zero_passes(self):
        self.write_assets(0)
        result, output = self.run_menu("")
        self.assertEqual(self.last_rows(output), 0)
        self.assertIn("Total assets: 0\nTotal value: 0.00", output)

    # L10, 1 pass
    def test_l10_rows_one_pass(self):
        self.write_assets(1)
        result, output = self.run_menu("")
        self.assertEqual(self.last_rows(output), 1)
        self.assertIn("Total assets: 1\nTotal value: 10.00", output)

    # L11, 2 passes
    def test_l11_rows_two_passes(self):
        self.write_assets(2)
        result, output = self.run_menu("")
        self.assertEqual(self.last_rows(output), 2)
        self.assertIn("Total assets: 2\nTotal value: 20.00", output)

    # L12, m passes
    def test_l12_rows_m_passes(self):
        self.write_assets(M)
        result, output = self.run_menu("")
        self.assertEqual(self.last_rows(output), M)
        self.assertIn(f"Total assets: {M}\nTotal value: {M * 10}.00", output)

    # L13, n - 1 passes
    def test_l13_rows_n_minus_one_passes(self):
        self.write_assets(N - 1)
        result, output = self.run_menu("")
        self.assertEqual(self.last_rows(output), N - 1)
        self.assertIn(f"Total assets: {N - 1}\nTotal value: {(N - 1) * 10}.00", output)

    # L14, n passes
    def test_l14_rows_n_passes(self):
        self.write_assets(N)
        result, output = self.run_menu("")
        self.assertEqual(self.last_rows(output), N)
        self.assertIn(f"Total assets: {N}\nTotal value: {N * 10}.00", output)

    # L15, n + 1 passes
    def test_l15_rows_n_plus_one_passes(self):
        self.write_assets(N + 1)
        result, output = self.run_menu("")
        self.assertEqual(self.last_rows(output), N + 1)
        self.assertIn(f"Total assets: {N + 1}\nTotal value: {(N + 1) * 10}.00", output)

    # loop 4, printing the fields to sort by

    # L16, always all 6 passes
    def test_l16_fields_six_passes(self):
        self.write_assets(1)
        result, output = self.run_menu("1", "", "")
        self.assertIn("1. asset id\n2. name\n3. category\n4. value\n5. status\n6. location\n", output)

    # loop 5, collecting the existing categories

    # L17, 0 passes
    def test_l17_collect_zero_passes(self):
        self.write_assets(0)
        result, output = self.run_menu("2", "")
        self.assertIn("There are no categories to view", output)

    # L18, 1 pass
    def test_l18_collect_one_pass(self):
        self.write_assets(1)
        result, output = self.run_menu("2", "1", "")
        self.assertIn("1. Type 01\n", output)
        self.assertNotIn("2. Type", output)

    # L19, 2 passes
    def test_l19_collect_two_passes(self):
        self.write_assets(2)
        result, output = self.run_menu("2", "2", "")
        self.assertIn("2. Type 02\n", output)
        self.assertNotIn("3. Type", output)

    # L20, m passes
    def test_l20_collect_m_passes(self):
        self.write_assets(M)
        result, output = self.run_menu("2", str(M), "")
        self.assertIn(f"{M}. Type {M:02d}\n", output)
        self.assertNotIn(f"{M + 1}. Type", output)

    # L21, n - 1 passes
    def test_l21_collect_n_minus_one_passes(self):
        self.write_assets(N - 1)
        result, output = self.run_menu("2", str(N - 1), "")
        self.assertIn(f"{N - 1}. Type {N - 1:02d}\n", output)
        self.assertNotIn(f"{N}. Type", output)

    # L22, n passes
    def test_l22_collect_n_passes(self):
        self.write_assets(N)
        result, output = self.run_menu("2", str(N), "")
        self.assertIn(f"{N}. Type {N:02d}\n", output)
        self.assertNotIn(f"{N + 1}. Type", output)

    # L23, n + 1 passes
    def test_l23_collect_n_plus_one_passes(self):
        self.write_assets(N + 1)
        result, output = self.run_menu("2", str(N + 1), "")
        self.assertIn(f"{N + 1}. Type {N + 1:02d}\n", output)
        self.assertIn(f"Category: Type {N + 1:02d}\n", output)

    # loop 6, printing the categories, loop 5 kept at n passes

    # L24, 1 pass, they are all in the same category
    def test_l24_print_one_option(self):
        self.write_assets(N, same=N)
        result, output = self.run_menu("2", "1", "")
        self.assertIn("1. Office\n", output)
        self.assertNotIn("2. Office", output)

    # L25, 2 passes
    def test_l25_print_two_options(self):
        self.write_assets(N, same=N - 1)
        result, output = self.run_menu("2", "2", "")
        self.assertIn(f"1. Office\n2. Type {N:02d}\n", output)
        self.assertNotIn("3. Type", output)


if __name__ == "__main__":
    unittest.main()