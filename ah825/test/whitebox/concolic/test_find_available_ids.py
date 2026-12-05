# White-box testing: Concolic Testing
# Tool: unittest
# Start from one concrete input, record its path condition (PC), then negate one
# condition at a time (last first) and pick a new input that satisfies the new PC.
# Symbols: p = file_path, D = data in file, A = D["assets"], a0/a1 = A[0]/A[1],
# id0/id1 = their asset_id, U = set of used IDs, h = max(U)

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.available_ids import find_available_ids


class TestFindAvailableIdsConcolic(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    def write_ids(self, *ids):
        self.write_json({"assets": [{"asset_id": asset_id} for asset_id in ids]})

    # Run 1 (initial concrete input): p = text path, A = [{id 3}, {id 1}], so U = {1, 3}, h = 3
    # PC: p ≠ None ∧ str(p) ∧ opens(p) ∧ json(D) ∧ dict(D) ∧ list(A) ∧ dict(a0) ∧ int(id0) ∧ id0 > 0
    #     ∧ dict(a1) ∧ int(id1) ∧ id1 > 0 ∧ |U| ≠ 0 ∧ 1 ∈ U ∧ 2 ∉ U ∧ 3 ∈ U -> [2]
    def test_run1_initial_one_gap(self):
        self.write_ids(3, 1)
        self.assertEqual(find_available_ids(str(self.path)), [2])

    # Negating 3 ∈ U is infeasible: h = max(U) is always in U.

    # Run 2: negate 2 ∉ U -> 2 must be used as well, so a third asset is added -> []
    def test_run2_no_gap(self):
        self.write_ids(3, 1, 2)
        self.assertEqual(find_available_ids(str(self.path)), [])

    # Run 3: negate 1 ∈ U -> U = {2, 3} -> [1]
    def test_run3_gap_at_start(self):
        self.write_ids(3, 2)
        self.assertEqual(find_available_ids(str(self.path)), [1])

    # Negating |U| ≠ 0 is infeasible while id0 and id1 are both valid (U has at least one ID).

    # Run 4: negate id1 > 0 -> id1 = 0 -> U = {3} -> [1, 2]
    def test_run4_second_id_zero(self):
        self.write_ids(3, 0)
        self.assertEqual(find_available_ids(str(self.path)), [1, 2])

    # Run 5: negate int(id1) -> id1 = "1" -> U = {3} -> [1, 2]
    def test_run5_second_id_text(self):
        self.write_ids(3, "1")
        self.assertEqual(find_available_ids(str(self.path)), [1, 2])

    # Run 6: negate dict(a1) -> a1 = "junk" -> U = {3} -> [1, 2]
    def test_run6_second_not_dict(self):
        self.write_json({"assets": [{"asset_id": 3}, "junk"]})
        self.assertEqual(find_available_ids(str(self.path)), [1, 2])

    # Run 7: negate len(A) ≥ 2 -> A = [{id 3}] -> [1, 2]
    def test_run7_one_asset(self):
        self.write_ids(3)
        self.assertEqual(find_available_ids(str(self.path)), [1, 2])

    # Run 8: negate id0 > 0 -> id0 = -3 -> U = {1} -> []
    def test_run8_first_id_negative(self):
        self.write_ids(-3, 1)
        self.assertEqual(find_available_ids(str(self.path)), [])

    # Run 9: negate int(id0) -> id0 = True -> U = {2} -> [1]
    def test_run9_first_id_boolean(self):
        self.write_ids(True, 2)
        self.assertEqual(find_available_ids(str(self.path)), [1])

    # Run 10: negate dict(a0) -> a0 = None -> U = {2} -> [1]
    def test_run10_first_not_dict(self):
        self.write_json({"assets": [None, {"asset_id": 2}]})
        self.assertEqual(find_available_ids(str(self.path)), [1])

    # Run 11: negate len(A) ≥ 1 -> A = [] -> |U| = 0 -> []
    def test_run11_no_assets(self):
        self.write_json({"assets": []})
        self.assertEqual(find_available_ids(str(self.path)), [])

    # Run 12: negate list(A) -> A = "assets" -> False
    def test_run12_assets_not_list(self):
        self.write_json({"assets": "assets"})
        self.assertIs(find_available_ids(str(self.path)), False)

    # Run 13: negate dict(D) -> D = [1, 3] -> False
    def test_run13_data_not_dict(self):
        self.write_json([1, 3])
        self.assertIs(find_available_ids(str(self.path)), False)

    # Run 14: negate json(D) -> file contains "{invalid json}" -> False
    def test_run14_invalid_json(self):
        self.path.write_text("{invalid json}", encoding="utf-8")
        self.assertIs(find_available_ids(str(self.path)), False)

    # Run 15: negate opens(p) -> p is a missing file -> False
    def test_run15_missing_file(self):
        self.assertIs(find_available_ids(str(Path(self.temp.name) / "missing.json")), False)

    # Run 16: negate str(p) -> p = 123 -> False
    def test_run16_wrong_path_type(self):
        self.assertIs(find_available_ids(123), False)

    # Run 17: negate p ≠ None -> p = None (default path, PROJECT_ROOT patched to temp folder) -> [2]
    def test_run17_default_path(self):
        data_folder = Path(self.temp.name) / "data"
        data_folder.mkdir()
        (data_folder / "assets.json").write_text(json.dumps({"assets": [{"asset_id": 3}, {"asset_id": 1}]}), encoding="utf-8")
        with patch("src.available_ids.PROJECT_ROOT", Path(self.temp.name)):
            self.assertEqual(find_available_ids(), [2])


if __name__ == "__main__":
    unittest.main()