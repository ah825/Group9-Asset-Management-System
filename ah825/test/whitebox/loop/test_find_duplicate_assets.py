# White-box testing: Loop Testing (two simple loops)
# Tool: unittest
# Loop 1: "for asset in assets" (line 44), passes = number of assets in the file.
# Loop 2: "for group in groups.values()" (line 71), passes = number of different assets (groups).
# Each loop is tested with 0, 1, 2, m, n-1, n and n+1 passes (n = 10, m = 5).

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.find_duplicates import find_duplicate_assets


def make_asset(asset_id, name, category="Electronics", location="Office"):
    return {"asset_id": asset_id, "name": name, "category": category,
            "value": 100.0, "status": "Available", "location": location}


N = 10


class TestFindDuplicateAssetsLoop(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_assets(self, assets):
        self.path.write_text(json.dumps({"assets": assets}), encoding="utf-8")

    # Loop 1: `count` copies of the same asset, so all of them must be read to form one group
    def check_loop_one(self, count):
        assets = [make_asset(i, "Dell Laptop") for i in range(1, count + 1)]
        self.write_assets(assets)
        expected = [assets] if count > 1 else []
        self.assertEqual(find_duplicate_assets(self.path), expected)

    # Loop 2: `count` different groups, each with 2 copies, so the loop passes once per group
    def check_loop_two(self, count):
        assets = []
        for group in range(count):
            assets.append(make_asset(group * 2 + 1, f"Item {group}"))
            assets.append(make_asset(group * 2 + 2, f"Item {group}"))
        self.write_assets(assets)
        expected = [[assets[i], assets[i + 1]] for i in range(0, len(assets), 2)]
        self.assertEqual(find_duplicate_assets(self.path), expected)

    # L1: Loop 1 skipped (0 assets)
    def test_l1_loop_one_zero_passes(self):
        self.check_loop_one(0)

    # L2: Loop 1 one pass
    def test_l2_loop_one_one_pass(self):
        self.check_loop_one(1)

    # L3: Loop 1 two passes
    def test_l3_loop_one_two_passes(self):
        self.check_loop_one(2)

    # L4: Loop 1 m passes (m = 5)
    def test_l4_loop_one_m_passes(self):
        self.check_loop_one(5)

    # L5: Loop 1 n - 1 passes
    def test_l5_loop_one_n_minus_one_passes(self):
        self.check_loop_one(N - 1)

    # L6: Loop 1 n passes
    def test_l6_loop_one_n_passes(self):
        self.check_loop_one(N)

    # L7: Loop 1 n + 1 passes
    def test_l7_loop_one_n_plus_one_passes(self):
        self.check_loop_one(N + 1)

    # L8: Loop 2 skipped (0 groups)
    def test_l8_loop_two_zero_passes(self):
        self.check_loop_two(0)

    # L9: Loop 2 one pass
    def test_l9_loop_two_one_pass(self):
        self.check_loop_two(1)

    # L10: Loop 2 two passes
    def test_l10_loop_two_two_passes(self):
        self.check_loop_two(2)

    # L11: Loop 2 m passes (m = 5)
    def test_l11_loop_two_m_passes(self):
        self.check_loop_two(5)

    # L12: Loop 2 n - 1 passes
    def test_l12_loop_two_n_minus_one_passes(self):
        self.check_loop_two(N - 1)

    # L13: Loop 2 n passes
    def test_l13_loop_two_n_passes(self):
        self.check_loop_two(N)

    # L14: Loop 2 n + 1 passes
    def test_l14_loop_two_n_plus_one_passes(self):
        self.check_loop_two(N + 1)

    # L15: Loop 1 with continue (records skipped inside the loop, the loop keeps going), default path
    def test_l15_loop_one_continue(self):
        laptop, copy = make_asset(1, "Dell Laptop"), make_asset(2, "Dell Laptop")
        assets = ["junk", laptop, make_asset(3, 5), copy, make_asset(4, "  ")]
        data_folder = Path(self.temp.name) / "data"
        data_folder.mkdir()
        (data_folder / "assets.json").write_text(json.dumps({"assets": assets}), encoding="utf-8")
        with patch("src.find_duplicates.PROJECT_ROOT", Path(self.temp.name)):
            self.assertEqual(find_duplicate_assets(), [[laptop, copy]])

    # L16: Neither loop is reached (the function returns False before line 44)
    def test_l16_loops_never_reached(self):
        cases = {
            "wrong path type": 123,
            "missing file": Path(self.temp.name) / "missing.json",
            "invalid JSON": "{invalid json}",
            "file is not an object": "[1, 2]",
            "assets is not a list": '{"assets": 5}',
        }
        for name, value in cases.items():
            with self.subTest(case=name):
                if isinstance(value, str):
                    self.path.write_text(value, encoding="utf-8")
                    value = self.path
                self.assertIs(find_duplicate_assets(value), False)


if __name__ == "__main__":
    unittest.main()