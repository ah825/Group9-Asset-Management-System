# white box testing - loop testing
# tool: unittest
# pick_assets has 1 loop:
#   loop 1, "for asset in assets" a simple loop, tested with 0, 1, 2, m, n-1, n and n+1 passes (n = 10, m = 5)
# it is also tested with fewer assets asked for and when each continue is used

import json
import tempfile
import unittest
from pathlib import Path

from src.pick_assets import pick_assets

N = 10
M = 5


class TestPickAssetsLoop(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # writes a file with the given number of assets
    def write_assets(self, count):
        assets = [{"asset_id": i, "name": f"Asset {i:02d}", "category": "Electronics",
                   "value": i * 100, "status": "Available", "location": "Office"} for i in range(1, count + 1)]
        self.write_json({"assets": assets})
        return assets

    # asks for more than there are so every allowed asset is picked, only the order is random
    def check_all_picked(self, expected, location=None):
        picked = pick_assets(100, location, self.path)
        self.assertIsInstance(picked, list)
        self.assertCountEqual(picked, expected)

    # loop 1, checking every asset

    # L1, skip the loop (0 passes)
    def test_l1_zero_passes(self):
        self.write_assets(0)
        self.check_all_picked([])

    # L2, 1 pass
    def test_l2_one_pass(self):
        self.check_all_picked(self.write_assets(1))

    # L3, 2 passes
    def test_l3_two_passes(self):
        self.check_all_picked(self.write_assets(2))

    # L4, m passes
    def test_l4_m_passes(self):
        self.check_all_picked(self.write_assets(M))

    # L5, n - 1 passes
    def test_l5_n_minus_one_passes(self):
        self.check_all_picked(self.write_assets(N - 1))

    # L6, n passes
    def test_l6_n_passes(self):
        self.check_all_picked(self.write_assets(N))

    # L7, n + 1 passes
    def test_l7_n_plus_one_passes(self):
        self.check_all_picked(self.write_assets(N + 1))

    # L8, n passes even when only 1 asset is asked for, every asset is checked before any are picked
    def test_l8_n_passes_one_asked_for(self):
        assets = self.write_assets(N)
        picked = pick_assets(1, None, self.path)
        self.assertEqual(len(picked), 1)
        self.assertIn(picked[0], assets)

    # the continues inside the loop

    # L9, n passes, the first one is skipped
    def test_l9_continue_on_first_pass(self):
        assets = self.write_assets(N)
        assets[0]["status"] = "Retired"
        self.write_json({"assets": assets})
        self.check_all_picked(assets[1:])

    # L10, n passes, the last one is skipped
    def test_l10_continue_on_last_pass(self):
        assets = self.write_assets(N)
        assets[-1]["status"] = "Retired"
        self.write_json({"assets": assets})
        self.check_all_picked(assets[:-1])

    # L11, 6 passes, every continue is used once and the loop still gets to the assets after them
    def test_l11_every_continue_used(self):
        laptop = {"asset_id": 1, "status": "Available", "location": "Office"}
        phone = {"asset_id": 2, "status": "In Use", "location": "Office"}
        retired = {"asset_id": 3, "status": "Retired", "location": "Office"}
        no_location = {"asset_id": 4, "status": "Available"}
        van = {"asset_id": 5, "status": "Available", "location": "Warehouse"}
        self.write_json({"assets": ["junk", laptop, retired, no_location, van, phone]})
        self.check_all_picked([laptop, phone], "Office")

    # L12, n passes and every one is skipped
    def test_l12_continue_every_pass(self):
        self.write_json({"assets": ["junk"] * N})
        self.check_all_picked([])


if __name__ == "__main__":
    unittest.main()