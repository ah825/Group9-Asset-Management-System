# White-box testing: Concolic Testing
# Tool: unittest
# Start from one concrete input, record its path condition (PC), then negate one
# condition at a time (last first) and pick a new input that satisfies the new PC.
# Symbols: p = file_path, D = data in file, A = D["assets"], a0/a1 = A[0]/A[1], s0/s1 = their status,
# rec(s) = standardise_status recognises s
# Expected result is given by each test's assert. Actual result: all tests passed.

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.unrecognised_statuses import find_unrecognised_statuses


A0 = {"asset_id": 1, "status": "In Use"}
A1 = {"asset_id": 2, "status": "busy"}


class TestFindUnrecognisedStatusesConcolic(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_assets(self, assets):
        self.path.write_text(json.dumps({"assets": assets}), encoding="utf-8")

    # Run 1 (initial concrete input): p = text path, A = [A0 ("In Use"), A1 ("busy")]
    # PC: p ≠ None ∧ str(p) ∧ opens(p) ∧ json(D) ∧ dict(D) ∧ list(A) ∧ dict(a0) ∧ str(s0) ∧ rec(s0)
    #     ∧ dict(a1) ∧ str(s1) ∧ ¬rec(s1) -> [A1]
    def test_run1_initial(self):
        self.write_assets([A0, A1])
        self.assertEqual(find_unrecognised_statuses(str(self.path)), [A1])

    # Run 2: negate ¬rec(s1) -> s1 = "Retired" -> []
    def test_run2_second_recognised(self):
        self.write_assets([A0, {"asset_id": 2, "status": "Retired"}])
        self.assertEqual(find_unrecognised_statuses(str(self.path)), [])

    # Run 3: negate str(s1) -> s1 = None -> []
    def test_run3_second_status_not_text(self):
        self.write_assets([A0, {"asset_id": 2, "status": None}])
        self.assertEqual(find_unrecognised_statuses(str(self.path)), [])

    # Run 4: negate dict(a1) -> a1 = "junk" -> []
    def test_run4_second_not_dict(self):
        self.write_assets([A0, "junk"])
        self.assertEqual(find_unrecognised_statuses(str(self.path)), [])

    # Run 5: negate len(A) ≥ 2 -> A = [A0] -> []
    def test_run5_one_asset(self):
        self.write_assets([A0])
        self.assertEqual(find_unrecognised_statuses(str(self.path)), [])

    # Run 6: negate rec(s0) -> s0 = "brokn" -> [a0, A1]
    def test_run6_first_unrecognised(self):
        first = {"asset_id": 1, "status": "brokn"}
        self.write_assets([first, A1])
        self.assertEqual(find_unrecognised_statuses(str(self.path)), [first, A1])

    # Run 7: negate str(s0) -> a0 has no status -> [A1]
    def test_run7_first_no_status(self):
        self.write_assets([{"asset_id": 1}, A1])
        self.assertEqual(find_unrecognised_statuses(str(self.path)), [A1])

    # Run 8: negate dict(a0) -> a0 = 7 -> [A1]
    def test_run8_first_not_dict(self):
        self.write_assets([7, A1])
        self.assertEqual(find_unrecognised_statuses(str(self.path)), [A1])

    # Run 9: negate len(A) ≥ 1 -> A = [] -> []
    def test_run9_no_assets(self):
        self.write_assets([])
        self.assertEqual(find_unrecognised_statuses(str(self.path)), [])

    # Run 10: negate list(A) -> A = "assets" -> False
    def test_run10_assets_not_list(self):
        self.path.write_text(json.dumps({"assets": "assets"}), encoding="utf-8")
        self.assertIs(find_unrecognised_statuses(str(self.path)), False)

    # Run 11: negate dict(D) -> D = [A0, A1] -> False
    def test_run11_data_not_dict(self):
        self.path.write_text(json.dumps([A0, A1]), encoding="utf-8")
        self.assertIs(find_unrecognised_statuses(str(self.path)), False)

    # Run 12: negate json(D) -> file contains "{invalid json}" -> False
    def test_run12_invalid_json(self):
        self.path.write_text("{invalid json}", encoding="utf-8")
        self.assertIs(find_unrecognised_statuses(str(self.path)), False)

    # Run 13: negate opens(p) -> p is a missing file -> False
    def test_run13_missing_file(self):
        self.assertIs(find_unrecognised_statuses(str(Path(self.temp.name) / "missing.json")), False)

    # Run 14: negate str(p) -> p = 123 -> False
    def test_run14_wrong_path_type(self):
        self.assertIs(find_unrecognised_statuses(123), False)

    # Run 15: negate p ≠ None -> p = None (default path, PROJECT_ROOT patched to temp folder) -> [A1]
    def test_run15_default_path(self):
        data_folder = Path(self.temp.name) / "data"
        data_folder.mkdir()
        (data_folder / "assets.json").write_text(json.dumps({"assets": [A0, A1]}), encoding="utf-8")
        with patch("src.unrecognised_statuses.PROJECT_ROOT", Path(self.temp.name)):
            self.assertEqual(find_unrecognised_statuses(), [A1])


if __name__ == "__main__":
    unittest.main()