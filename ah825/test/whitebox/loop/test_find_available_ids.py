# White-box testing: Loop Testing (two simple loops)
# Tool: unittest
# Loop 1: "for asset in assets" (line 39), passes = number of assets in the file.
# Loop 2: "for number in range(1, max(used_ids) + 1)" (line 57), passes = the highest ID.
# Each loop is tested with 0, 1, 2, m, n-1, n and n+1 passes (n = 10, m = 5).
# Loop 2 can never run 0 times: with no valid IDs the function returns [] on line 53 before reaching it.

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.available_ids import find_available_ids


N = 10


class TestFindAvailableIdsLoop(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_ids(self, ids):
        self.path.write_text(json.dumps({"assets": [{"asset_id": asset_id} for asset_id in ids]}), encoding="utf-8")

    # Loop 1: `count` assets with even IDs 2, 4, 6... so every asset must be read to get the odd IDs back
    def check_loop_one(self, count):
        self.write_ids([2 * i for i in range(1, count + 1)])
        self.assertEqual(find_available_ids(self.path), [2 * i - 1 for i in range(1, count + 1)])

    # Loop 2: one asset with ID `highest`, so the loop runs `highest` times and every lower ID is free
    def check_loop_two(self, highest):
        self.write_ids([highest])
        self.assertEqual(find_available_ids(self.path), list(range(1, highest)))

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

    # L8: Loop 2 one pass (highest ID 1)
    def test_l8_loop_two_one_pass(self):
        self.check_loop_two(1)

    # L9: Loop 2 two passes
    def test_l9_loop_two_two_passes(self):
        self.check_loop_two(2)

    # L10: Loop 2 m passes (m = 5)
    def test_l10_loop_two_m_passes(self):
        self.check_loop_two(5)

    # L11: Loop 2 n - 1 passes
    def test_l11_loop_two_n_minus_one_passes(self):
        self.check_loop_two(N - 1)

    # L12: Loop 2 n passes
    def test_l12_loop_two_n_passes(self):
        self.check_loop_two(N)

    # L13: Loop 2 n + 1 passes
    def test_l13_loop_two_n_plus_one_passes(self):
        self.check_loop_two(N + 1)

    # L14: Loop 1 with continue (records skipped inside the loop, the loop keeps going), default path
    def test_l14_loop_one_continue(self):
        assets = ["junk", {"asset_id": 1}, {"asset_id": "x"}, {"asset_id": 0}, {"asset_id": 4}]
        data_folder = Path(self.temp.name) / "data"
        data_folder.mkdir()
        (data_folder / "assets.json").write_text(json.dumps({"assets": assets}), encoding="utf-8")
        with patch("src.available_ids.PROJECT_ROOT", Path(self.temp.name)):
            self.assertEqual(find_available_ids(), [2, 3])

    # L15: Neither loop is reached (the function returns False before line 39)
    def test_l15_loops_never_reached(self):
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
                self.assertIs(find_available_ids(value), False)


if __name__ == "__main__":
    unittest.main()