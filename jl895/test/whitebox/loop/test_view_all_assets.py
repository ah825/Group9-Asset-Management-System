# white box testing - loop testing
# tool: unittest
# view_all_assets has 2 loops, one after the other:
#   loop 1, "for asset in assets" the main simple loop, tested with 0, 1, 2, m, n-1, n and n+1 passes (n = 10, m = 5)
#   loop 2, "for pair in sortable" builds the result, how many passes it does depends on loop 1

import json
import tempfile
import unittest
from pathlib import Path

from src.view_all_assets import view_all_assets

N = 10
M = 5


class TestViewAllAssetsLoop(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    # writes a file with the given number of assets, highest id first so they need sorting
    def write_assets(self, count, bad=0):
        assets = []
        for i in range(count, 0, -1):
            assets.append({"asset_id": i, "name": f"Asset {i:02d}", "category": "Electronics",
                           "value": float(i * 100), "status": "Available", "location": "Office"})
        # the first few have a bad id so they cant be sorted
        for asset in assets[:bad]:
            asset["asset_id"] = None
        self.path.write_text(json.dumps({"assets": assets}), encoding="utf-8")
        return assets

    # loop 1, main loop over the assets

    # L1, skip the loop (0 passes)
    def test_l1_zero_passes(self):
        self.write_assets(0)
        self.assertEqual(view_all_assets(file_path=self.path), [])

    # L2, 1 pass
    def test_l2_one_pass(self):
        assets = self.write_assets(1)
        self.assertEqual(view_all_assets(file_path=self.path), assets)

    # L3, 2 passes
    def test_l3_two_passes(self):
        assets = self.write_assets(2)
        self.assertEqual(view_all_assets(file_path=self.path), assets[::-1])

    # L4, m passes
    def test_l4_m_passes(self):
        assets = self.write_assets(M)
        self.assertEqual(view_all_assets(file_path=self.path), assets[::-1])

    # L5, n - 1 passes
    def test_l5_n_minus_one_passes(self):
        assets = self.write_assets(N - 1)
        self.assertEqual(view_all_assets(file_path=self.path), assets[::-1])

    # L6, n passes
    def test_l6_n_passes(self):
        assets = self.write_assets(N)
        self.assertEqual(view_all_assets(file_path=self.path), assets[::-1])

    # L7, n + 1 passes
    def test_l7_n_plus_one_passes(self):
        assets = self.write_assets(N + 1)
        self.assertEqual(view_all_assets(file_path=self.path), assets[::-1])

    # L8, n passes with a text field
    def test_l8_n_passes_text_field(self):
        assets = self.write_assets(N)
        self.assertEqual(view_all_assets("name", False, self.path), assets[::-1])

    # L9, loop carries on after skipping records with continue
    def test_l9_continue_inside_loop(self):
        laptop = {"asset_id": 2, "name": "Laptop"}
        desk = {"asset_id": 1, "name": "Desk"}
        self.path.write_text(json.dumps({"assets": ["junk", laptop, 5, None, desk, []]}), encoding="utf-8")
        self.assertEqual(view_all_assets(file_path=self.path), [desk, laptop])

    # L10, every pass is skipped
    def test_l10_continue_every_pass(self):
        self.path.write_text(json.dumps({"assets": ["junk"] * N}), encoding="utf-8")
        self.assertEqual(view_all_assets(file_path=self.path), [])

    # loop 2, building the result, loop 1 kept at n passes

    # L11, 0 passes (none of them can be sorted)
    def test_l11_result_zero_passes(self):
        assets = self.write_assets(N, bad=N)
        self.assertEqual(view_all_assets(file_path=self.path), assets)

    # L12, 1 pass
    def test_l12_result_one_pass(self):
        assets = self.write_assets(N, bad=N - 1)
        self.assertEqual(view_all_assets(file_path=self.path), assets[-1:] + assets[:-1])

    # L13, 2 passes
    def test_l13_result_two_passes(self):
        assets = self.write_assets(N, bad=N - 2)
        self.assertEqual(view_all_assets(file_path=self.path), assets[:-3:-1] + assets[:-2])

    # L14, m passes
    def test_l14_result_m_passes(self):
        assets = self.write_assets(N, bad=N - M)
        self.assertEqual(view_all_assets(file_path=self.path), assets[:-M - 1:-1] + assets[:-M])

    # L15, n - 1 passes
    def test_l15_result_n_minus_one_passes(self):
        assets = self.write_assets(N, bad=1)
        self.assertEqual(view_all_assets(file_path=self.path), assets[:0:-1] + assets[:1])


if __name__ == "__main__":
    unittest.main()