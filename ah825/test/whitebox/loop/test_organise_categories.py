# White-box testing: Loop Testing (simple loop)
# Tool: unittest
# Tests the "for asset in assets" loop with 0, 1, 2, m, n-1, n and n+1 passes (n = 10, m = 5).

import json
import tempfile
import unittest
from pathlib import Path

from src.organise_categories import organise_categories


N = 10


class TestOrganiseCategoriesLoop(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    # Writes a file with the given number of assets, alternating Electronics and Furniture
    def write_assets(self, count):
        assets = []
        for i in range(count):
            category = "Electronics" if i % 2 == 0 else "Furniture"
            assets.append({"asset_id": i + 1, "name": f"Asset {i + 1}", "category": category})
        self.path.write_text(json.dumps({"assets": assets}), encoding="utf-8")
        return assets

    # Returns only the Electronics assets from a list
    def electronics(self, assets):
        return [asset for asset in assets if asset["category"] == "Electronics"]

    # L1: Skip the loop entirely (0 passes)
    def test_l1_zero_passes(self):
        self.write_assets(0)
        self.assertEqual(organise_categories("Electronics", self.path), [])

    # L2: One pass through the loop
    def test_l2_one_pass(self):
        assets = self.write_assets(1)
        self.assertEqual(organise_categories("Electronics", self.path), self.electronics(assets))

    # L3: Two passes through the loop
    def test_l3_two_passes(self):
        assets = self.write_assets(2)
        self.assertEqual(organise_categories("Electronics", self.path), self.electronics(assets))

    # L4: m passes where m < n (m = 5)
    def test_l4_m_passes(self):
        assets = self.write_assets(5)
        self.assertEqual(organise_categories("Electronics", self.path), self.electronics(assets))

    # L5: n - 1 passes
    def test_l5_n_minus_one_passes(self):
        assets = self.write_assets(N - 1)
        self.assertEqual(organise_categories("Electronics", self.path), self.electronics(assets))

    # L6: n passes
    def test_l6_n_passes(self):
        assets = self.write_assets(N)
        self.assertEqual(organise_categories("Electronics", self.path), self.electronics(assets))

    # L7: n + 1 passes
    def test_l7_n_plus_one_passes(self):
        assets = self.write_assets(N + 1)
        self.assertEqual(organise_categories("Electronics", self.path), self.electronics(assets))

    # L8: Loop continues past skipped records (continue) and still finds later matches
    def test_l8_continue_inside_loop(self):
        laptop = {"asset_id": 1, "name": "Laptop", "category": "Electronics"}
        self.path.write_text(json.dumps({"assets": ["junk", {"name": "Chair"}, laptop]}), encoding="utf-8")
        self.assertEqual(organise_categories("Electronics", self.path), [laptop])


if __name__ == "__main__":
    unittest.main()