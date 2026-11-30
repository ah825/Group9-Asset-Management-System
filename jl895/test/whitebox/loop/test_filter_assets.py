# white box testing - loop testing
# tool: unittest
# filter_assets has 4 loops:
#   loop 1, "for key, value in ..." checks the 3 text filters (fixed 3 passes, can stop early with return)
#   loop 2, "for value in (min_value, max_value)" checks the range (fixed 2 passes, can stop early with return)
#   loop 3, "for asset in assets" the main simple loop, tested with 0, 1, 2, m, n-1, n and n+1 passes (n = 10, m = 5)
#   loop 4, "for key, wanted in text_filters.items()" is nested inside loop 3 and can stop early with break

import json
import tempfile
import unittest
from pathlib import Path

from src.filter_assets import filter_assets

N = 10


class TestFilterAssetsLoop(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    # writes a file with the given number of assets, every other one is Electronics
    def write_assets(self, count):
        assets = []
        for i in range(count):
            assets.append({"asset_id": i + 1, "name": f"Asset {i + 1}",
                           "category": "Electronics" if i % 2 == 0 else "Furniture",
                           "value": float(i * 100), "status": "Available", "location": "Office"})
        self.path.write_text(json.dumps({"assets": assets}), encoding="utf-8")
        return assets

    def electronics(self, assets):
        return [asset for asset in assets if asset["category"] == "Electronics"]

    # loop 1, text filter checks

    # L1, all 3 passes run with no filters given
    def test_l1_text_check_all_passes(self):
        assets = self.write_assets(2)
        self.assertEqual(filter_assets(file_path=self.path), assets)

    # L2, stops on pass 1 (bad category)
    def test_l2_text_check_stops_pass_1(self):
        self.write_assets(2)
        self.assertIs(filter_assets(category="", status="Available", file_path=self.path), False)

    # L3, stops on pass 2 (bad status)
    def test_l3_text_check_stops_pass_2(self):
        self.write_assets(2)
        self.assertIs(filter_assets(category="Electronics", status=7, file_path=self.path), False)

    # L4, stops on pass 3 (bad location)
    def test_l4_text_check_stops_pass_3(self):
        self.write_assets(2)
        self.assertIs(filter_assets(category="Electronics", status="Available", location=" ",
                                    file_path=self.path), False)

    # loop 2, value range checks

    # L5, both passes run with valid min and max
    def test_l5_range_check_all_passes(self):
        assets = self.write_assets(4)
        self.assertEqual(filter_assets(min_value=100, max_value=200, file_path=self.path), assets[1:3])

    # L6, stops on pass 1 (bad min)
    def test_l6_range_check_stops_pass_1(self):
        self.write_assets(2)
        self.assertIs(filter_assets(min_value=-1, max_value=100, file_path=self.path), False)

    # L7, stops on pass 2 (bad max)
    def test_l7_range_check_stops_pass_2(self):
        self.write_assets(2)
        self.assertIs(filter_assets(min_value=1, max_value=float("inf"), file_path=self.path), False)

    # loop 3, main loop over the assets

    # L8, skip the loop (0 passes)
    def test_l8_zero_passes(self):
        self.write_assets(0)
        self.assertEqual(filter_assets(category="Electronics", file_path=self.path), [])

    # L9, 1 pass
    def test_l9_one_pass(self):
        assets = self.write_assets(1)
        self.assertEqual(filter_assets(category="Electronics", file_path=self.path), self.electronics(assets))

    # L10, 2 passes
    def test_l10_two_passes(self):
        assets = self.write_assets(2)
        self.assertEqual(filter_assets(category="Electronics", file_path=self.path), self.electronics(assets))

    # L11, m passes (m = 5)
    def test_l11_m_passes(self):
        assets = self.write_assets(5)
        self.assertEqual(filter_assets(category="Electronics", file_path=self.path), self.electronics(assets))

    # L12, n - 1 passes
    def test_l12_n_minus_one_passes(self):
        assets = self.write_assets(N - 1)
        self.assertEqual(filter_assets(category="Electronics", file_path=self.path), self.electronics(assets))

    # L13, n passes
    def test_l13_n_passes(self):
        assets = self.write_assets(N)
        self.assertEqual(filter_assets(category="Electronics", file_path=self.path), self.electronics(assets))

    # L14, n + 1 passes
    def test_l14_n_plus_one_passes(self):
        assets = self.write_assets(N + 1)
        self.assertEqual(filter_assets(category="Electronics", file_path=self.path), self.electronics(assets))

    # L15, loop carries on after skipping records with continue
    def test_l15_continue_inside_loop(self):
        laptop = {"asset_id": 1, "name": "Laptop", "category": "Electronics", "value": 10.0,
                  "status": "Available", "location": "Office"}
        content = {"assets": ["junk", {"category": "Furniture"}, dict(laptop, value="x"), laptop]}
        self.path.write_text(json.dumps(content), encoding="utf-8")
        self.assertEqual(filter_assets(category="Electronics", min_value=0, file_path=self.path), [laptop])

    # loop 4, nested loop over the text filters, outer loop kept at 1 asset

    # L16, inner loop 0 passes (no text filters)
    def test_l16_inner_zero_passes(self):
        assets = self.write_assets(1)
        self.assertEqual(filter_assets(min_value=0, file_path=self.path), assets)

    # L17, inner loop 1 pass
    def test_l17_inner_one_pass(self):
        assets = self.write_assets(1)
        self.assertEqual(filter_assets(category="Electronics", file_path=self.path), assets)

    # L18, inner loop 2 passes
    def test_l18_inner_two_passes(self):
        assets = self.write_assets(1)
        self.assertEqual(filter_assets(category="Electronics", status="Available", file_path=self.path), assets)

    # L19, inner loop all 3 passes
    def test_l19_inner_three_passes(self):
        assets = self.write_assets(1)
        self.assertEqual(filter_assets(category="Electronics", status="Available", location="Office",
                                       file_path=self.path), assets)

    # L20, inner loop breaks on pass 1
    def test_l20_inner_break_pass_1(self):
        self.write_assets(1)
        self.assertEqual(filter_assets(category="Furniture", status="Available", location="Office",
                                       file_path=self.path), [])

    # L21, inner loop breaks on pass 2
    def test_l21_inner_break_pass_2(self):
        self.write_assets(1)
        self.assertEqual(filter_assets(category="Electronics", status="Retired", location="Office",
                                       file_path=self.path), [])

    # L22, inner loop breaks on pass 3
    def test_l22_inner_break_pass_3(self):
        self.write_assets(1)
        self.assertEqual(filter_assets(category="Electronics", status="Available", location="Garage",
                                       file_path=self.path), [])

    # L23, both loops at their bigger sizes, n assets with all 3 text filters
    def test_l23_nested_outer_n_inner_three(self):
        assets = self.write_assets(N)
        result = filter_assets(category="Electronics", status="Available", location="Office", file_path=self.path)
        self.assertEqual(result, self.electronics(assets))


if __name__ == "__main__":
    unittest.main()