# White-box testing: Symbolic Execution
# Tool: unittest
# One test per path in the symbolic tree. Each comment gives the path condition (PC).
# Symbols: p = file_path, D = data in file, A = D["assets"], a0 = A[0], id0 = its asset_id, U = used IDs
# Loop 1 is unrolled to at most 1 pass and loop 2 to at most 2 passes.
#
# Symbolic tree:
# p ≠ None ∧ ¬pathtype(p)? ── T: False (P1)
# └── F: opens(p)? ── F: False (P2)
#     └── T: json(D)? ── F: False (P3)
#         └── T: dict(D)? ── F: False (P4)
#             └── T: list(A)? ── F: False (P5)
#                 └── T: len(A) = 0 ── |U| = 0 ── [] (P6)
#                     len(A) = 1: dict(a0)? ── F: |U| = 0 ── [] (P7)
#                                 └── T: int(id0)? ── F: |U| = 0 ── [] (P8)
#                                     └── T: id0 > 0? ── F: |U| = 0 ── [] (P9)
#                                         └── T: U = {id0}, loop 2: 1 ∉ U?
#                                             ├── F (id0 = 1): [] (P10)
#                                             └── T: 2 ∉ U? ── F (id0 = 2): [1] (P11)
# p = None follows the same tree from the default path, shown once (P12).

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.available_ids import find_available_ids


class TestFindAvailableIdsSymbolic(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # P1: p ≠ None ∧ ¬pathtype(p) -> False
    def test_p1_wrong_path_type(self):
        self.assertIs(find_available_ids(["assets.json"]), False)

    # P2: pathtype(p) ∧ ¬opens(p) -> False
    def test_p2_missing_file(self):
        self.assertIs(find_available_ids(Path(self.temp.name) / "missing.json"), False)

    # P3: opens(p) ∧ ¬json(D) -> False
    def test_p3_invalid_json(self):
        self.path.write_text("{invalid json}", encoding="utf-8")
        self.assertIs(find_available_ids(self.path), False)

    # P4: json(D) ∧ ¬dict(D) -> False
    def test_p4_data_not_dict(self):
        self.write_json([{"asset_id": 1}])
        self.assertIs(find_available_ids(self.path), False)

    # P5: dict(D) ∧ ¬list(A) -> False
    def test_p5_assets_not_list(self):
        self.write_json({"assets": None})
        self.assertIs(find_available_ids(self.path), False)

    # P6: list(A) ∧ len(A) = 0 -> |U| = 0 -> []
    def test_p6_no_assets(self):
        self.write_json({"assets": []})
        self.assertEqual(find_available_ids(self.path), [])

    # P7: len(A) = 1 ∧ ¬dict(a0) -> |U| = 0 -> []
    def test_p7_record_not_dict(self):
        self.write_json({"assets": ["junk"]})
        self.assertEqual(find_available_ids(self.path), [])

    # P8: len(A) = 1 ∧ dict(a0) ∧ ¬int(id0) -> |U| = 0 -> []
    def test_p8_id_not_int(self):
        self.write_json({"assets": [{"asset_id": "2"}]})
        self.assertEqual(find_available_ids(self.path), [])

    # P9: len(A) = 1 ∧ int(id0) ∧ id0 ≤ 0 -> |U| = 0 -> []
    def test_p9_id_not_positive(self):
        self.write_json({"assets": [{"asset_id": -1}]})
        self.assertEqual(find_available_ids(self.path), [])

    # P10: len(A) = 1 ∧ id0 > 0 ∧ id0 = 1 -> loop 2 runs once, 1 ∈ U -> []
    def test_p10_only_id_one(self):
        self.write_json({"assets": [{"asset_id": 1}]})
        self.assertEqual(find_available_ids(self.path), [])

    # P11: len(A) = 1 ∧ id0 > 0 ∧ id0 = 2 -> loop 2 runs twice, 1 ∉ U, 2 ∈ U -> [1]
    def test_p11_only_id_two(self):
        self.write_json({"assets": [{"asset_id": 2}]})
        self.assertEqual(find_available_ids(self.path), [1])

    # P12: p = None ∧ (rest as P11) -> [1] (default path, PROJECT_ROOT patched)
    def test_p12_default_path(self):
        data_folder = Path(self.temp.name) / "data"
        data_folder.mkdir()
        (data_folder / "assets.json").write_text(json.dumps({"assets": [{"asset_id": 2}]}), encoding="utf-8")
        with patch("src.available_ids.PROJECT_ROOT", Path(self.temp.name)):
            self.assertEqual(find_available_ids(), [1])


if __name__ == "__main__":
    unittest.main()