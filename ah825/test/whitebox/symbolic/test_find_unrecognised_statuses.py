# White-box testing: Symbolic Execution
# Tool: unittest
# One test per path in the symbolic tree. Each comment gives the path condition (PC).
# Symbols: p = file_path, D = data in file, A = D["assets"], a0 = A[0], s0 = its status,
# rec(s) = standardise_status recognises s
# The loop is unrolled to at most 1 pass.
# Expected result is given by each test's assert. Actual result: all tests passed.
#
# Symbolic tree:
# p ≠ None ∧ ¬pathtype(p)? ── T: False (P1)
# └── F: opens(p)? ── F: False (P2)
#     └── T: json(D)? ── F: False (P3)
#         └── T: dict(D)? ── F: False (P4)
#             └── T: list(A)? ── F: False (P5)
#                 └── T: len(A) = 0 ── [] (P6)
#                     len(A) = 1: dict(a0)? ── F: [] (P7)
#                                 └── T: str(s0)? ── F: [] (P8)
#                                     └── T: rec(s0)? ── T: [] (P9)
#                                                     └── F: [a0] (P10)
# p = None follows the same tree from the default path, shown once (P11).

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.unrecognised_statuses import find_unrecognised_statuses


class TestFindUnrecognisedStatusesSymbolic(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # P1: p ≠ None ∧ ¬pathtype(p) -> False
    def test_p1_wrong_path_type(self):
        self.assertIs(find_unrecognised_statuses(["assets.json"]), False)

    # P2: pathtype(p) ∧ ¬opens(p) -> False
    def test_p2_missing_file(self):
        self.assertIs(find_unrecognised_statuses(Path(self.temp.name) / "missing.json"), False)

    # P3: opens(p) ∧ ¬json(D) -> False
    def test_p3_invalid_json(self):
        self.path.write_text("{invalid json}", encoding="utf-8")
        self.assertIs(find_unrecognised_statuses(self.path), False)

    # P4: json(D) ∧ ¬dict(D) -> False
    def test_p4_data_not_dict(self):
        self.write_json([{"status": "busy"}])
        self.assertIs(find_unrecognised_statuses(self.path), False)

    # P5: dict(D) ∧ ¬list(A) -> False
    def test_p5_assets_not_list(self):
        self.write_json({"assets": None})
        self.assertIs(find_unrecognised_statuses(self.path), False)

    # P6: list(A) ∧ len(A) = 0 -> []
    def test_p6_no_assets(self):
        self.write_json({"assets": []})
        self.assertEqual(find_unrecognised_statuses(self.path), [])

    # P7: len(A) = 1 ∧ ¬dict(a0) -> []
    def test_p7_record_not_dict(self):
        self.write_json({"assets": ["junk"]})
        self.assertEqual(find_unrecognised_statuses(self.path), [])

    # P8: len(A) = 1 ∧ dict(a0) ∧ ¬str(s0) -> []
    def test_p8_status_not_text(self):
        self.write_json({"assets": [{"asset_id": 1, "status": ["busy"]}]})
        self.assertEqual(find_unrecognised_statuses(self.path), [])

    # P9: len(A) = 1 ∧ str(s0) ∧ rec(s0) -> []
    def test_p9_recognised(self):
        self.write_json({"assets": [{"asset_id": 1, "status": "in repair"}]})
        self.assertEqual(find_unrecognised_statuses(self.path), [])

    # P10: len(A) = 1 ∧ str(s0) ∧ ¬rec(s0) -> [a0]
    def test_p10_unrecognised(self):
        asset = {"asset_id": 1, "status": "Repairing"}
        self.write_json({"assets": [asset]})
        self.assertEqual(find_unrecognised_statuses(self.path), [asset])

    # P11: p = None ∧ (rest as P10) -> [a0] (default path, PROJECT_ROOT patched)
    def test_p11_default_path(self):
        asset = {"asset_id": 1, "status": "Repairing"}
        data_folder = Path(self.temp.name) / "data"
        data_folder.mkdir()
        (data_folder / "assets.json").write_text(json.dumps({"assets": [asset]}), encoding="utf-8")
        with patch("src.unrecognised_statuses.PROJECT_ROOT", Path(self.temp.name)):
            self.assertEqual(find_unrecognised_statuses(), [asset])


if __name__ == "__main__":
    unittest.main()