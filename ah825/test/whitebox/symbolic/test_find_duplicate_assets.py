# White-box testing: Symbolic Execution
# Tool: unittest
# One test per path in the symbolic tree. Each comment gives the path condition (PC).
# Symbols: p = file_path, D = data in file, A = D["assets"], a0/a1 = A[0]/A[1], k0/k1 = their cleaned keys,
# text(a) = name, category and location are all text
# Loop 1 is unrolled to at most 2 passes (2 assets are needed to make a duplicate).
#
# Symbolic tree:
# p ≠ None ∧ ¬pathtype(p)? ── T: False (P1)
# └── F: opens(p)? ── F: False (P2)
#     └── T: json(D)? ── F: False (P3)
#         └── T: dict(D)? ── F: False (P4)
#             └── T: list(A)? ── F: False (P5)
#                 └── T: len(A) = 0 ── [] (P6)
#                     len(A) = 1: dict(a0)? ── F: [] (P7)
#                                 └── T: text(a0)? ── F: [] (P8)
#                                     └── T: '' ∈ k0? ── T: [] (P9)
#                                         └── F: one group of 1 ── [] (P10)
#                     len(A) = 2, a0 valid: dict(a1)? ── F: [] (P11)
#                                 └── T: text(a1) ∧ '' ∉ k1: k1 = k0? ── T: [[a0, a1]] (P12)
#                                                                    └── F: [] (P13)
# p = None follows the same tree from the default path, shown once (P14).

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.find_duplicates import find_duplicate_assets


def make_asset(asset_id, name, category="Electronics", location="Office"):
    return {"asset_id": asset_id, "name": name, "category": category,
            "value": 100.0, "status": "Available", "location": location}


A0 = make_asset(1, "Dell Laptop")
A1 = make_asset(2, "DELL LAPTOP")


class TestFindDuplicateAssetsSymbolic(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # P1: p ≠ None ∧ ¬pathtype(p) -> False
    def test_p1_wrong_path_type(self):
        self.assertIs(find_duplicate_assets(["assets.json"]), False)

    # P2: pathtype(p) ∧ ¬opens(p) -> False
    def test_p2_missing_file(self):
        self.assertIs(find_duplicate_assets(Path(self.temp.name) / "missing.json"), False)

    # P3: opens(p) ∧ ¬json(D) -> False
    def test_p3_invalid_json(self):
        self.path.write_text("{invalid json}", encoding="utf-8")
        self.assertIs(find_duplicate_assets(self.path), False)

    # P4: json(D) ∧ ¬dict(D) -> False
    def test_p4_data_not_dict(self):
        self.write_json([A0])
        self.assertIs(find_duplicate_assets(self.path), False)

    # P5: dict(D) ∧ ¬list(A) -> False
    def test_p5_assets_not_list(self):
        self.write_json({"assets": None})
        self.assertIs(find_duplicate_assets(self.path), False)

    # P6: list(A) ∧ len(A) = 0 -> []
    def test_p6_no_assets(self):
        self.write_json({"assets": []})
        self.assertEqual(find_duplicate_assets(self.path), [])

    # P7: len(A) = 1 ∧ ¬dict(a0) -> []
    def test_p7_record_not_dict(self):
        self.write_json({"assets": ["junk"]})
        self.assertEqual(find_duplicate_assets(self.path), [])

    # P8: len(A) = 1 ∧ dict(a0) ∧ ¬text(a0) -> []
    def test_p8_field_not_text(self):
        self.write_json({"assets": [make_asset(1, "Dell Laptop", "Electronics", 3)]})
        self.assertEqual(find_duplicate_assets(self.path), [])

    # P9: len(A) = 1 ∧ text(a0) ∧ '' ∈ k0 -> []
    def test_p9_field_blank(self):
        self.write_json({"assets": [make_asset(1, "Dell Laptop", "")]})
        self.assertEqual(find_duplicate_assets(self.path), [])

    # P10: len(A) = 1 ∧ a0 valid -> one group of 1 -> []
    def test_p10_single_valid_asset(self):
        self.write_json({"assets": [A0]})
        self.assertEqual(find_duplicate_assets(self.path), [])

    # P11: len(A) = 2 ∧ a0 valid ∧ ¬dict(a1) -> []
    def test_p11_second_not_dict(self):
        self.write_json({"assets": [A0, None]})
        self.assertEqual(find_duplicate_assets(self.path), [])

    # P12: len(A) = 2 ∧ a0, a1 valid ∧ k1 = k0 -> [[a0, a1]]
    def test_p12_pair_found(self):
        self.write_json({"assets": [A0, A1]})
        self.assertEqual(find_duplicate_assets(self.path), [[A0, A1]])

    # P13: len(A) = 2 ∧ a0, a1 valid ∧ k1 ≠ k0 -> []
    def test_p13_pair_different(self):
        self.write_json({"assets": [A0, make_asset(2, "Desk", "Furniture")]})
        self.assertEqual(find_duplicate_assets(self.path), [])

    # P14: p = None ∧ (rest as P12) -> [[a0, a1]] (default path, PROJECT_ROOT patched)
    def test_p14_default_path(self):
        data_folder = Path(self.temp.name) / "data"
        data_folder.mkdir()
        (data_folder / "assets.json").write_text(json.dumps({"assets": [A0, A1]}), encoding="utf-8")
        with patch("src.find_duplicates.PROJECT_ROOT", Path(self.temp.name)):
            self.assertEqual(find_duplicate_assets(), [[A0, A1]])


if __name__ == "__main__":
    unittest.main()