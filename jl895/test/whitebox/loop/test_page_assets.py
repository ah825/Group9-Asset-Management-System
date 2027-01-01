# white box testing - loop testing
# tool: unittest
# page_assets has 1 loop:
#   loop 1, "for asset in assets" a simple loop, tested with 0, 1, 2, m, n-1, n and n+1 passes (n = 10, m = 5)
# it is also tested with small pages and with records that get skipped

import json
import tempfile
import unittest
from pathlib import Path

from src.page_assets import page_assets

N = 10
M = 5


class TestPageAssetsLoop(unittest.TestCase):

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

    # uses a big page size so every asset the loop kept is on 1 page
    def check_all_on_one_page(self, expected):
        self.assertEqual(page_assets(1, 100, self.path), (expected, 1))

    # loop 1, going through every asset

    # L1, skip the loop (0 passes)
    def test_l1_zero_passes(self):
        self.write_assets(0)
        self.assertEqual(page_assets(1, 100, self.path), ([], 0))

    # L2, 1 pass
    def test_l2_one_pass(self):
        self.check_all_on_one_page(self.write_assets(1))

    # L3, 2 passes
    def test_l3_two_passes(self):
        self.check_all_on_one_page(self.write_assets(2))

    # L4, m passes
    def test_l4_m_passes(self):
        self.check_all_on_one_page(self.write_assets(M))

    # L5, n - 1 passes
    def test_l5_n_minus_one_passes(self):
        self.check_all_on_one_page(self.write_assets(N - 1))

    # L6, n passes
    def test_l6_n_passes(self):
        self.check_all_on_one_page(self.write_assets(N))

    # L7, n + 1 passes
    def test_l7_n_plus_one_passes(self):
        self.check_all_on_one_page(self.write_assets(N + 1))

    # small pages, the loop still goes through every asset

    # L8, n passes for the first page
    def test_l8_n_passes_first_page(self):
        assets = self.write_assets(N)
        self.assertEqual(page_assets(1, 3, self.path), (assets[:3], 4))

    # L9, n passes for the last page
    def test_l9_n_passes_last_page(self):
        assets = self.write_assets(N)
        self.assertEqual(page_assets(4, 3, self.path), (assets[9:], 4))

    # L10, n passes for a page that doesnt exist
    def test_l10_n_passes_page_not_there(self):
        self.write_assets(N)
        self.assertIsNone(page_assets(5, 3, self.path))

    # records that get skipped inside the loop

    # L11, n + 1 passes, the first one is skipped
    def test_l11_first_pass_skipped(self):
        assets = self.write_assets(N)
        self.write_json({"assets": ["junk"] + assets})
        self.check_all_on_one_page(assets)

    # L12, n + 1 passes, the last one is skipped
    def test_l12_last_pass_skipped(self):
        assets = self.write_assets(N)
        self.write_json({"assets": assets + [None]})
        self.check_all_on_one_page(assets)

    # L13, 5 passes, every other one is skipped
    def test_l13_every_other_pass_skipped(self):
        first, second = self.write_assets(2)
        self.write_json({"assets": ["junk", first, 5, second, None]})
        self.check_all_on_one_page([first, second])

    # L14, n passes and every one is skipped so there are no pages
    def test_l14_every_pass_skipped(self):
        self.write_json({"assets": ["junk"] * N})
        self.assertEqual(page_assets(1, 100, self.path), ([], 0))


if __name__ == "__main__":
    unittest.main()