# White-box testing: Loop Testing (simple loop with break)
# Tool: unittest
# Tests "for index, item in enumerate(assets)" with 0, 1, 2, m, n-1, n and n+1 passes (n = 10, m = 5).
# The loop stops at the matching asset, so the number of passes is set by where the match is.

import json
import tempfile
import unittest
from pathlib import Path

from src.edit_asset import edit_asset


N = 10


def make_asset(asset_id):
    return {"asset_id": asset_id, "name": f"Asset {asset_id}", "category": "Electronics",
            "value": 100.0, "status": "Available", "location": "Office"}


class TestEditAssetLoop(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def read_assets(self):
        return json.loads(self.path.read_text(encoding="utf-8"))["assets"]

    # Writes `count` assets, edits the last one so the loop makes exactly `count` passes
    def check_passes(self, count):
        assets = [make_asset(i) for i in range(1, count + 1)]
        self.path.write_text(json.dumps({"assets": assets}), encoding="utf-8")
        edited = dict(assets[-1], name="Edited")
        expected = assets[:-1] + [edited]

        self.assertIs(edit_asset(edited, self.path), True)
        self.assertEqual(self.read_assets(), expected)

    # L1: Skip the loop entirely (0 passes) -> nothing to find
    def test_l1_zero_passes(self):
        self.path.write_text(json.dumps({"assets": []}), encoding="utf-8")
        self.assertIs(edit_asset(make_asset(1), self.path), False)

    # L2: One pass through the loop
    def test_l2_one_pass(self):
        self.check_passes(1)

    # L3: Two passes through the loop
    def test_l3_two_passes(self):
        self.check_passes(2)

    # L4: m passes where m < n (m = 5)
    def test_l4_m_passes(self):
        self.check_passes(5)

    # L5: n - 1 passes
    def test_l5_n_minus_one_passes(self):
        self.check_passes(N - 1)

    # L6: n passes
    def test_l6_n_passes(self):
        self.check_passes(N)

    # L7: n + 1 passes
    def test_l7_n_plus_one_passes(self):
        self.check_passes(N + 1)

    # L8: break stops the loop at the first match (assets after it are left alone)
    def test_l8_break_stops_early(self):
        assets = [make_asset(i) for i in range(1, N + 1)]
        self.path.write_text(json.dumps({"assets": assets}), encoding="utf-8")
        edited = dict(assets[2], name="Edited")

        self.assertIs(edit_asset(edited, self.path), True)
        self.assertEqual(self.read_assets(), assets[:2] + [edited] + assets[3:])

    # L9: Full n passes with no match -> loop ends without break
    def test_l9_n_passes_no_match(self):
        assets = [make_asset(i) for i in range(1, N + 1)]
        self.path.write_text(json.dumps({"assets": assets}), encoding="utf-8")

        self.assertIs(edit_asset(make_asset(99), self.path), False)
        self.assertEqual(self.read_assets(), assets)


if __name__ == "__main__":
    unittest.main()