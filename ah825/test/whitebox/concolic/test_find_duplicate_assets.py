# White-box testing: Concolic Testing
# Tool: unittest
# Start from one concrete input, record its path condition (PC), then negate one
# condition at a time (last first) and pick a new input that satisfies the new PC.
# Symbols: p = file_path, D = data in file, A = D["assets"], a0/a1 = A[0]/A[1], k0/k1 = their cleaned keys,
# G = groups found so far, text(a) = name, category and location are all text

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
A1 = make_asset(2, " dell  LAPTOP ", "electronics", "OFFICE")


class TestFindDuplicateAssetsConcolic(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # Run 1 (initial concrete input): p = text path, A = [A0, A1]
    # PC: p ≠ None ∧ str(p) ∧ opens(p) ∧ json(D) ∧ dict(D) ∧ list(A) ∧ dict(a0) ∧ text(a0) ∧ '' ∉ k0
    #     ∧ k0 ∉ G ∧ dict(a1) ∧ text(a1) ∧ '' ∉ k1 ∧ k1 ∈ G ∧ len(G[k0]) > 1 -> [[A0, A1]]
    def test_run1_initial_pair(self):
        self.write_json({"assets": [A0, A1]})
        self.assertEqual(find_duplicate_assets(str(self.path)), [[A0, A1]])

    # Run 2: negate k1 ∈ G (and so len(G[k0]) > 1 becomes False) -> a1 has a different location -> []
    def test_run2_second_key_different(self):
        self.write_json({"assets": [A0, make_asset(2, "Dell Laptop", "Electronics", "Lab")]})
        self.assertEqual(find_duplicate_assets(str(self.path)), [])

    # Run 3: negate '' ∉ k1 -> a1 has a blank name -> []
    def test_run3_second_blank(self):
        self.write_json({"assets": [A0, make_asset(2, "   ")]})
        self.assertEqual(find_duplicate_assets(str(self.path)), [])

    # Run 4: negate text(a1) -> a1 category = 5 -> []
    def test_run4_second_not_text(self):
        self.write_json({"assets": [A0, make_asset(2, "Dell Laptop", 5)]})
        self.assertEqual(find_duplicate_assets(str(self.path)), [])

    # Run 5: negate dict(a1) -> a1 = "junk" -> []
    def test_run5_second_not_dict(self):
        self.write_json({"assets": [A0, "junk"]})
        self.assertEqual(find_duplicate_assets(str(self.path)), [])

    # Run 6: negate len(A) ≥ 2 -> A = [A0] -> []
    def test_run6_one_asset(self):
        self.write_json({"assets": [A0]})
        self.assertEqual(find_duplicate_assets(str(self.path)), [])

    # Negating k0 ∉ G is infeasible: G is always empty for the first asset, so no input exists.

    # Run 7: negate '' ∉ k0 -> a0 has a blank location -> []
    def test_run7_first_blank(self):
        self.write_json({"assets": [make_asset(1, "Dell Laptop", "Electronics", ""), A1]})
        self.assertEqual(find_duplicate_assets(str(self.path)), [])

    # Run 8: negate text(a0) -> a0 has no name -> []
    def test_run8_first_not_text(self):
        self.write_json({"assets": [{"asset_id": 1, "category": "Electronics", "location": "Office"}, A1]})
        self.assertEqual(find_duplicate_assets(str(self.path)), [])

    # Run 9: negate dict(a0) -> a0 = 7 -> []
    def test_run9_first_not_dict(self):
        self.write_json({"assets": [7, A1]})
        self.assertEqual(find_duplicate_assets(str(self.path)), [])

    # Run 10: negate len(A) ≥ 1 -> A = [] -> []
    def test_run10_no_assets(self):
        self.write_json({"assets": []})
        self.assertEqual(find_duplicate_assets(str(self.path)), [])

    # Run 11: negate list(A) -> A = "assets" -> False
    def test_run11_assets_not_list(self):
        self.write_json({"assets": "assets"})
        self.assertIs(find_duplicate_assets(str(self.path)), False)

    # Run 12: negate dict(D) -> D = [A0, A1] -> False
    def test_run12_data_not_dict(self):
        self.write_json([A0, A1])
        self.assertIs(find_duplicate_assets(str(self.path)), False)

    # Run 13: negate json(D) -> file contains "{invalid json}" -> False
    def test_run13_invalid_json(self):
        self.path.write_text("{invalid json}", encoding="utf-8")
        self.assertIs(find_duplicate_assets(str(self.path)), False)

    # Run 14: negate opens(p) -> p is a missing file -> False
    def test_run14_missing_file(self):
        self.assertIs(find_duplicate_assets(str(Path(self.temp.name) / "missing.json")), False)

    # Run 15: negate str(p) -> p = 123 -> False
    def test_run15_wrong_path_type(self):
        self.assertIs(find_duplicate_assets(123), False)

    # Run 16: negate p ≠ None -> p = None (default path, PROJECT_ROOT patched to temp folder) -> [[A0, A1]]
    def test_run16_default_path(self):
        data_folder = Path(self.temp.name) / "data"
        data_folder.mkdir()
        (data_folder / "assets.json").write_text(json.dumps({"assets": [A0, A1]}), encoding="utf-8")
        with patch("src.find_duplicates.PROJECT_ROOT", Path(self.temp.name)):
            self.assertEqual(find_duplicate_assets(), [[A0, A1]])


if __name__ == "__main__":
    unittest.main()