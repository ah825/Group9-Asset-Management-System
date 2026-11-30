# white box testing - loop testing
# tool: unittest
# filter_assets_menu has 4 loops:
#   loop 1, "while True" the menu itself, it has no top limit so it is tested with 1, 2, m and n passes (m = 5, n = 10)
#   loop 2, "for asset in all_assets" collects the existing values, tested with 0, 1, 2, m, n-1, n and n+1 passes
#   loop 3, "for number, option in enumerate(options)" prints the options to pick from
#   loop 4, "for asset in results" prints a row for each matching asset

import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from src.filter_assets import filter_assets_menu

N = 10
M = 5


class TestFilterAssetsMenuLoop(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    # writes a file with the given number of assets, each one in its own location
    def write_assets(self, count, same_location=False):
        assets = []
        for i in range(count):
            assets.append({"asset_id": i + 1, "name": f"Asset {i + 1}", "category": "Electronics",
                           "value": float(i * 100), "status": "Available",
                           "location": "Office" if same_location else f"Room {i + 1:02d}"})
        self.path.write_text(json.dumps({"assets": assets}), encoding="utf-8")
        return assets

    def run_menu(self, *answers):
        output = io.StringIO()
        with patch("builtins.input", side_effect=list(answers)), redirect_stdout(output):
            result = filter_assets_menu(self.path)
        return result, output.getvalue()

    # loop 1, the menu

    # L1, 1 pass (go back straight away)
    def test_l1_menu_one_pass(self):
        self.write_assets(2)
        result, output = self.run_menu("")
        self.assertIs(result, True)
        self.assertEqual(output.count("Current filters:"), 1)

    # L2, 2 passes
    def test_l2_menu_two_passes(self):
        self.write_assets(2)
        result, output = self.run_menu("5", "")
        self.assertEqual(output.count("Current filters:"), 2)

    # L3, m passes
    def test_l3_menu_m_passes(self):
        self.write_assets(2)
        result, output = self.run_menu(*(["5"] * (M - 1)), "")
        self.assertEqual(output.count("Current filters:"), M)

    # L4, n passes
    def test_l4_menu_n_passes(self):
        self.write_assets(2)
        result, output = self.run_menu(*(["9"] * (N - 1)), "")
        self.assertEqual(output.count("Current filters:"), N)
        self.assertEqual(output.count("Invalid option"), N - 1)

    # loop 2, collecting the existing locations

    # L5, 0 passes
    def test_l5_collect_zero_passes(self):
        self.write_assets(0)
        result, output = self.run_menu("3", "")
        self.assertIn("There are no location values to filter by", output)

    # L6, 1 pass
    def test_l6_collect_one_pass(self):
        self.write_assets(1)
        result, output = self.run_menu("3", "1", "")
        self.assertIn("1. Room 01\n", output)
        self.assertNotIn("2. Room", output)

    # L7, 2 passes
    def test_l7_collect_two_passes(self):
        self.write_assets(2)
        result, output = self.run_menu("3", "2", "")
        self.assertIn("2. Room 02\n", output)
        self.assertNotIn("3. Room", output)

    # L8, m passes
    def test_l8_collect_m_passes(self):
        self.write_assets(M)
        result, output = self.run_menu("3", str(M), "")
        self.assertIn(f"{M}. Room {M:02d}\n", output)
        self.assertNotIn(f"{M + 1}. Room", output)

    # L9, n - 1 passes
    def test_l9_collect_n_minus_one_passes(self):
        self.write_assets(N - 1)
        result, output = self.run_menu("3", str(N - 1), "")
        self.assertIn(f"{N - 1}. Room {N - 1:02d}\n", output)
        self.assertNotIn(f"{N}. Room", output)

    # L10, n passes
    def test_l10_collect_n_passes(self):
        self.write_assets(N)
        result, output = self.run_menu("3", str(N), "")
        self.assertIn(f"{N}. Room {N:02d}\n", output)
        self.assertNotIn(f"{N + 1}. Room", output)

    # L11, n + 1 passes
    def test_l11_collect_n_plus_one_passes(self):
        self.write_assets(N + 1)
        result, output = self.run_menu("3", str(N + 1), "")
        self.assertIn(f"{N + 1}. Room {N + 1:02d}\n", output)
        self.assertIn("Matching assets: 1", output)

    # loop 3, printing the options, many assets but only 1 different value

    # L12, collect loop runs n times but only 1 option is printed
    def test_l12_print_one_option(self):
        self.write_assets(N, same_location=True)
        result, output = self.run_menu("3", "1", "")
        self.assertIn("Existing location options:\n1. Office\n", output)
        self.assertNotIn("2. Office", output)

    # loop 4, printing the matching rows (0 rows is handled before the loop)

    # L13, 1 row
    def test_l13_print_one_row(self):
        self.write_assets(N)
        result, output = self.run_menu("4", "0", "0", "")
        self.assertEqual(output.count("Asset "), 1)
        self.assertIn("Matching assets: 1", output)

    # L14, 2 rows
    def test_l14_print_two_rows(self):
        self.write_assets(N)
        result, output = self.run_menu("4", "0", "100", "")
        self.assertEqual(output.count("Asset "), 2)

    # L15, m rows
    def test_l15_print_m_rows(self):
        self.write_assets(N)
        result, output = self.run_menu("4", "0", str((M - 1) * 100), "")
        self.assertEqual(output.count("Asset "), M)

    # L16, n rows
    def test_l16_print_n_rows(self):
        self.write_assets(N)
        result, output = self.run_menu("4", "", "", "")
        self.assertEqual(output.count("Asset "), N)
        self.assertIn(f"Matching assets: {N}", output)


if __name__ == "__main__":
    unittest.main()