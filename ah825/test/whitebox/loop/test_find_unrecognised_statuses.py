# White-box testing: Loop Testing (simple loop)
# Tool: unittest
# Tests "for asset in assets" (line 40), passes = number of assets in the file.
# The loop is tested with 0, 1, 2, m, n-1, n and n+1 passes (n = 10, m = 5).
# (The loop inside standardise_status belongs to another function and is tested in its own files.)
# Expected result is given by each test's assert. Actual result: all tests passed.

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.unrecognised_statuses import find_unrecognised_statuses


N = 10


class TestFindUnrecognisedStatusesLoop(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    # `count` assets with different unrecognised statuses, so every asset must be read to return them all
    def check_passes(self, count):
        assets = [{"asset_id": i, "status": f"unknown {i}"} for i in range(1, count + 1)]
        self.path.write_text(json.dumps({"assets": assets}), encoding="utf-8")
        self.assertEqual(find_unrecognised_statuses(self.path), assets)

    # L1: Skip the loop entirely (0 passes)
    def test_l1_zero_passes(self):
        self.check_passes(0)

    # L2: One pass through the loop
    def test_l2_one_pass(self):
        self.check_passes(1)

    # L3: Two passes through the loop
    def test_l3_two_passes(self):
        self.check_passes(2)

    # L4: m passes (m = 5)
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

    # L8: loop with continue and recognised statuses (skipped records, the loop keeps going), default path
    def test_l8_continue(self):
        busy = {"asset_id": 3, "status": "busy"}
        assets = ["junk", {"asset_id": 2, "status": None}, busy, {"asset_id": 4, "status": "Retired"}]
        data_folder = Path(self.temp.name) / "data"
        data_folder.mkdir()
        (data_folder / "assets.json").write_text(json.dumps({"assets": assets}), encoding="utf-8")
        with patch("src.unrecognised_statuses.PROJECT_ROOT", Path(self.temp.name)):
            self.assertEqual(find_unrecognised_statuses(), [busy])

    # L9: loop never reached (the function returns False before line 40)
    def test_l9_loop_never_reached(self):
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
                self.assertIs(find_unrecognised_statuses(value), False)


if __name__ == "__main__":
    unittest.main()