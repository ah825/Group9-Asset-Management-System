# white box testing - loop testing
# tool: unittest
# search_assets has 1 loop:
#   loop 1, "for asset in assets" a simple loop, tested with 0, 1, 2, m, n-1, n and n+1 passes (n = 10, m = 5)
# it is also tested when only some passes find a match and when the continue is used

import json
import tempfile
import unittest
from pathlib import Path

from src.search_assets import search_assets

N = 10
M = 5


class TestSearchAssetsLoop(unittest.TestCase):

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
                           "value": float(i * 100), "status": "Available", "location": "Office"})
        self.path.write_text(json.dumps({"assets": assets}), encoding="utf-8")
        return assets

    # loop 1, searching every asset, all of them match so each pass adds one

    # L1, skip the loop (0 passes)
    def test_l1_zero_passes(self):
        self.write_assets(0)
        self.assertEqual(search_assets("asset", "name", self.path), [])

    # L2, 1 pass
    def test_l2_one_pass(self):
        assets = self.write_assets(1)
        self.assertEqual(search_assets("asset", "name", self.path), assets)

    # L3, 2 passes
    def test_l3_two_passes(self):
        assets = self.write_assets(2)
        self.assertEqual(search_assets("asset", "name", self.path), assets)

    # L4, m passes
    def test_l4_m_passes(self):
        assets = self.write_assets(M)
        self.assertEqual(search_assets("asset", "name", self.path), assets)

    # L5, n - 1 passes
    def test_l5_n_minus_one_passes(self):
        assets = self.write_assets(N - 1)
        self.assertEqual(search_assets("asset", "name", self.path), assets)

    # L6, n passes
    def test_l6_n_passes(self):
        assets = self.write_assets(N)
        self.assertEqual(search_assets("asset", "name", self.path), assets)

    # L7, n + 1 passes
    def test_l7_n_plus_one_passes(self):
        assets = self.write_assets(N + 1)
        self.assertEqual(search_assets("asset", "name", self.path), assets)

    # some passes match and some dont

    # L8, n passes by name, only asset 01 and asset 10 have "1" in the name
    def test_l8_n_passes_some_match(self):
        assets = self.write_assets(N)
        self.assertEqual(search_assets("1", "name", self.path), [assets[0], assets[9]])

    # L9, n passes by asset id, only the last pass matches
    def test_l9_n_passes_id_last_match(self):
        assets = self.write_assets(N)
        self.assertEqual(search_assets(str(N), "asset_id", self.path), [assets[-1]])

    # L10, n passes and none of them match
    def test_l10_n_passes_no_match(self):
        self.write_assets(N)
        self.assertEqual(search_assets("sofa", "name", self.path), [])

    # the continue inside the loop

    # L11, loop carries on after skipping records with continue
    def test_l11_continue_inside_loop(self):
        laptop = {"asset_id": 1, "name": "Asset Laptop"}
        desk = {"asset_id": 2, "name": "Asset Desk"}
        self.path.write_text(json.dumps({"assets": ["junk", laptop, 5, None, desk, []]}), encoding="utf-8")
        self.assertEqual(search_assets("asset", "name", self.path), [laptop, desk])

    # L12, every pass is skipped
    def test_l12_continue_every_pass(self):
        self.path.write_text(json.dumps({"assets": ["junk"] * N}), encoding="utf-8")
        self.assertEqual(search_assets("junk", "name", self.path), [])


if __name__ == "__main__":
    unittest.main()