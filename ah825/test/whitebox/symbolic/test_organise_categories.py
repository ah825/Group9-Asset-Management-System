# White-box testing: Symbolic Execution
# Tool: unittest
# One test per path in the symbolic tree. Each comment gives the path condition (PC).
# Symbols: c = category, p = file_path, D = data in file, A = D["assets"], a = A[0]
# norm(x) = x with spaces removed and lowercased. Loop unrolled to at most 1 pass.

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.organise_categories import organise_categories


LAPTOP = {"asset_id": 1, "name": "Laptop", "category": "Electronics"}
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture"}


class TestOrganiseCategoriesSymbolic(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # P1: ¬str(c) -> False
    def test_p1_category_not_string(self):
        self.assertIs(organise_categories(5, self.path), False)

    # P2: str(c) ∧ strip(c) = "" -> False
    def test_p2_category_blank(self):
        self.assertIs(organise_categories("   ", self.path), False)

    # P3: valid(c) ∧ p ≠ None ∧ ¬(str(p) ∨ Path(p)) -> False
    def test_p3_path_wrong_type(self):
        self.assertIs(organise_categories("Electronics", 42), False)

    # P4: valid(c) ∧ valid(p) ∧ ¬exists(p) -> False
    def test_p4_file_missing(self):
        missing = Path(self.temp.name) / "missing.json"
        self.assertIs(organise_categories("Electronics", missing), False)

    # P5: valid(c) ∧ valid(p) ∧ exists(p) ∧ ¬json(D) -> False
    def test_p5_invalid_json(self):
        self.path.write_text("{invalid json}", encoding="utf-8")
        self.assertIs(organise_categories("Electronics", self.path), False)

    # P6: ... ∧ json(D) ∧ ¬dict(D) -> False
    def test_p6_data_not_dict(self):
        self.write_json([LAPTOP])
        self.assertIs(organise_categories("Electronics", self.path), False)

    # P7: ... ∧ dict(D) ∧ ¬list(A) -> False
    def test_p7_assets_not_list(self):
        self.write_json({"assets": "Laptop"})
        self.assertIs(organise_categories("Electronics", self.path), False)

    # P8: ... ∧ list(A) ∧ len(A) = 0 -> []
    def test_p8_no_assets(self):
        self.write_json({"assets": []})
        self.assertEqual(organise_categories("Electronics", self.path), [])

    # P9: ... ∧ len(A) = 1 ∧ ¬dict(a) -> []
    def test_p9_asset_not_dict(self):
        self.write_json({"assets": ["junk"]})
        self.assertEqual(organise_categories("Electronics", self.path), [])

    # P10: ... ∧ dict(a) ∧ ¬str(a.category) -> []
    def test_p10_asset_category_not_string(self):
        self.write_json({"assets": [{"name": "Chair", "category": None}]})
        self.assertEqual(organise_categories("Electronics", self.path), [])

    # P11: ... ∧ str(a.category) ∧ norm(a.category) ≠ norm(c) -> []
    def test_p11_no_match(self):
        self.write_json({"assets": [DESK]})
        self.assertEqual(organise_categories("Electronics", self.path), [])

    # P12: ... ∧ str(a.category) ∧ norm(a.category) = norm(c) -> [a]
    def test_p12_match(self):
        self.write_json({"assets": [LAPTOP]})
        self.assertEqual(organise_categories(" electronics ", self.path), [LAPTOP])

    # P13: valid(c) ∧ p = None ∧ (rest as P12) -> [a]  (default path, PROJECT_ROOT patched)
    def test_p13_default_path_match(self):
        data_folder = Path(self.temp.name) / "data"
        data_folder.mkdir()
        (data_folder / "assets.json").write_text(json.dumps({"assets": [LAPTOP]}))
        with patch("src.organise_categories.PROJECT_ROOT", Path(self.temp.name)):
            self.assertEqual(organise_categories("Electronics"), [LAPTOP])


if __name__ == "__main__":
    unittest.main()