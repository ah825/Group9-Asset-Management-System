# white box testing - loop testing
# tool: unittest
# highest_lowest_assets has 1 loop:
#   loop 1, "for asset in assets" a simple loop, tested with 0, 1, 2, m, n-1, n and n+1 passes (n = 10, m = 5)
# it is also tested with the values in different orders and when the continue is used

import json
import tempfile
import unittest
from pathlib import Path

from src.highest_lowest_assets import highest_lowest_assets

N = 10
M = 5


class TestHighestLowestAssetsLoop(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # writes a file with one asset for each value given
    def write_values(self, values):
        assets = []
        for i, value in enumerate(values, 1):
            assets.append({"asset_id": i, "name": f"Asset {i:02d}", "category": "Electronics",
                           "value": value, "status": "Available", "location": "Office"})
        self.write_json({"assets": assets})
        return assets

    # writes a file where the values go up, so the first asset is the lowest and the last is the highest
    def write_assets(self, count):
        return self.write_values([i * 100 for i in range(1, count + 1)])

    # loop 1, checking every asset, each pass finds a new highest

    # L1, skip the loop (0 passes)
    def test_l1_zero_passes(self):
        self.write_assets(0)
        self.assertEqual(highest_lowest_assets(None, self.path), ([], []))

    # L2, 1 pass, the same asset is the highest and the lowest
    def test_l2_one_pass(self):
        assets = self.write_assets(1)
        self.assertEqual(highest_lowest_assets(None, self.path), (assets, assets))

    # L3, 2 passes
    def test_l3_two_passes(self):
        assets = self.write_assets(2)
        self.assertEqual(highest_lowest_assets(None, self.path), ([assets[1]], [assets[0]]))

    # L4, m passes
    def test_l4_m_passes(self):
        assets = self.write_assets(M)
        self.assertEqual(highest_lowest_assets(None, self.path), ([assets[-1]], [assets[0]]))

    # L5, n - 1 passes
    def test_l5_n_minus_one_passes(self):
        assets = self.write_assets(N - 1)
        self.assertEqual(highest_lowest_assets(None, self.path), ([assets[-1]], [assets[0]]))

    # L6, n passes
    def test_l6_n_passes(self):
        assets = self.write_assets(N)
        self.assertEqual(highest_lowest_assets(None, self.path), ([assets[-1]], [assets[0]]))

    # L7, n + 1 passes
    def test_l7_n_plus_one_passes(self):
        assets = self.write_assets(N + 1)
        self.assertEqual(highest_lowest_assets(None, self.path), ([assets[-1]], [assets[0]]))

    # the values in different orders

    # L8, the values go down so each pass finds a new lowest
    def test_l8_n_passes_new_lowest_each_pass(self):
        assets = self.write_values([i * 100 for i in range(N, 0, -1)])
        self.assertEqual(highest_lowest_assets(None, self.path), ([assets[0]], [assets[-1]]))

    # L9, the highest and lowest are both in the middle passes
    def test_l9_m_passes_found_in_middle(self):
        assets = self.write_values([300, 900, 400, 50, 200])
        self.assertEqual(highest_lowest_assets(None, self.path), ([assets[1]], [assets[3]]))

    # L10, every value is the same so each pass adds the asset to both lists
    def test_l10_n_passes_all_tied(self):
        assets = self.write_values([100] * N)
        self.assertEqual(highest_lowest_assets(None, self.path), (assets, assets))

    # the continue inside the loop

    # L11, loop carries on after skipping junk, bad values and other categories with continue
    def test_l11_continue_inside_loop(self):
        laptop = {"asset_id": 1, "category": "Electronics", "value": 500}
        phone = {"asset_id": 2, "category": "Electronics", "value": 100}
        van = {"asset_id": 3, "category": "Vehicles", "value": 9000}
        broken = {"asset_id": 4, "category": "Electronics", "value": "cheap"}
        self.write_json({"assets": ["junk", laptop, van, None, broken, phone]})
        self.assertEqual(highest_lowest_assets("Electronics", self.path), ([laptop], [phone]))

    # L12, every pass is skipped
    def test_l12_continue_every_pass(self):
        self.write_json({"assets": ["junk"] * N})
        self.assertEqual(highest_lowest_assets(None, self.path), ([], []))


if __name__ == "__main__":
    unittest.main()