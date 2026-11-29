# White-box testing: Concolic Testing
# Tool: unittest
# Start from one concrete input, record its path condition (PC), then negate one
# condition at a time (last first) and pick a new input that satisfies the new PC.
# Symbols: c = category, p = file_path, D = data in file, A = D["assets"], a = A[0]

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.organise_categories import organise_categories


LAPTOP = {"asset_id": 1, "name": "Laptop", "category": "Electronics"}
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture"}


class TestOrganiseCategoriesConcolic(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # Run 1 (initial concrete input): c = "Electronics", A = [LAPTOP]
    # PC: str(c) ∧ strip(c) ≠ "" ∧ p is str ∧ p ≠ None ∧ file opens ∧ valid JSON ∧ dict(D)
    #     ∧ list(A) ∧ len(A) = 1 ∧ dict(a) ∧ str(a.category) ∧ norm(a.category) = norm(c)
    def test_run1_initial_match(self):
        self.write_json({"assets": [LAPTOP]})
        self.assertEqual(organise_categories("Electronics", self.path), [LAPTOP])

    # Run 2: negate norm(a.category) = norm(c) -> a.category = "Furniture"
    def test_run2_no_match(self):
        self.write_json({"assets": [DESK]})
        self.assertEqual(organise_categories("Electronics", self.path), [])

    # Run 3: negate str(a.category) -> a.category = None
    def test_run3_category_not_string(self):
        self.write_json({"assets": [{"name": "Chair", "category": None}]})
        self.assertEqual(organise_categories("Electronics", self.path), [])

    # Run 4: negate dict(a) -> a = "junk"
    def test_run4_asset_not_dict(self):
        self.write_json({"assets": ["junk"]})
        self.assertEqual(organise_categories("Electronics", self.path), [])

    # Run 5: negate len(A) = 1 -> A = [] (loop never runs)
    def test_run5_empty_assets(self):
        self.write_json({"assets": []})
        self.assertEqual(organise_categories("Electronics", self.path), [])

    # Run 6: negate list(A) -> A = "Laptop"
    def test_run6_assets_not_list(self):
        self.write_json({"assets": "Laptop"})
        self.assertIs(organise_categories("Electronics", self.path), False)

    # Run 7: negate dict(D) -> D = [LAPTOP]
    def test_run7_data_not_dict(self):
        self.write_json([LAPTOP])
        self.assertIs(organise_categories("Electronics", self.path), False)

    # Run 8: negate valid JSON -> file contains "{invalid json}"
    def test_run8_invalid_json(self):
        self.path.write_text("{invalid json}", encoding="utf-8")
        self.assertIs(organise_categories("Electronics", self.path), False)

    # Run 9: negate file opens -> p points to a missing file
    def test_run9_missing_file(self):
        missing = Path(self.temp.name) / "missing.json"
        self.assertIs(organise_categories("Electronics", missing), False)

    # Run 10: negate p ≠ None -> p = None (default path, PROJECT_ROOT patched to temp folder)
    def test_run10_default_path(self):
        data_folder = Path(self.temp.name) / "data"
        data_folder.mkdir()
        (data_folder / "assets.json").write_text(json.dumps({"assets": [LAPTOP]}))
        with patch("src.organise_categories.PROJECT_ROOT", Path(self.temp.name)):
            self.assertEqual(organise_categories("Electronics"), [LAPTOP])

    # Run 11: negate p is str -> p = 42
    def test_run11_path_wrong_type(self):
        self.assertIs(organise_categories("Electronics", 42), False)

    # Run 12: negate strip(c) ≠ "" -> c = "   "
    def test_run12_blank_category(self):
        self.write_json({"assets": [LAPTOP]})
        self.assertIs(organise_categories("   ", self.path), False)

    # Run 13: negate str(c) -> c = 5
    def test_run13_category_not_string(self):
        self.assertIs(organise_categories(5, self.path), False)


if __name__ == "__main__":
    unittest.main()