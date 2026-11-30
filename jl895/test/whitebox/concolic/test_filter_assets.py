# white box testing - concolic testing
# tool: unittest
# start with one concrete input, write down its path condition (PC), then flip one condition
# at a time (last one first) and pick a new input that makes the new PC true
# symbols: c = category, s = status, l = location, lo = min_value, hi = max_value, p = file_path,
#          D = data in the file, A = D["assets"], a = A[0], v = a["value"]

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.filter_assets import filter_assets

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}


class TestFilterAssetsConcolic(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_json({"assets": [LAPTOP]})

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # run 1 (starting input), c = "Electronics", lo = 100, hi = 1000, A = [LAPTOP]
    # PC: str(c) ∧ c not blank ∧ s = None ∧ l = None ∧ num(lo) ∧ lo ≥ 0 ∧ num(hi) ∧ hi ≥ 0 ∧ lo ≤ hi
    #     ∧ p is str/Path ∧ file opens ∧ valid JSON ∧ dict(D) ∧ list(A) ∧ len(A) = 1 ∧ dict(a)
    #     ∧ str(a.category) ∧ norm(a.category) = norm(c) ∧ num(v) ∧ v ≥ lo ∧ v ≤ hi
    def test_run1_starting_input(self):
        result = filter_assets(category="Electronics", min_value=100, max_value=1000, file_path=self.path)
        self.assertEqual(result, [LAPTOP])

    # run 2, flip v ≤ hi -> hi = 500
    def test_run2_above_max(self):
        result = filter_assets(category="Electronics", min_value=100, max_value=500, file_path=self.path)
        self.assertEqual(result, [])

    # run 3, flip v ≥ lo -> lo = 800
    def test_run3_below_min(self):
        result = filter_assets(category="Electronics", min_value=800, max_value=1000, file_path=self.path)
        self.assertEqual(result, [])

    # run 4, flip num(v) -> v = "750"
    def test_run4_value_not_number(self):
        self.write_json({"assets": [dict(LAPTOP, value="750")]})
        result = filter_assets(category="Electronics", min_value=100, max_value=1000, file_path=self.path)
        self.assertEqual(result, [])

    # run 5, flip norm(a.category) = norm(c) -> c = "Furniture"
    def test_run5_category_no_match(self):
        result = filter_assets(category="Furniture", min_value=100, max_value=1000, file_path=self.path)
        self.assertEqual(result, [])

    # run 6, flip str(a.category) -> a.category = None
    def test_run6_asset_category_not_string(self):
        self.write_json({"assets": [dict(LAPTOP, category=None)]})
        result = filter_assets(category="Electronics", min_value=100, max_value=1000, file_path=self.path)
        self.assertEqual(result, [])

    # run 7, flip dict(a) -> a = "Laptop"
    def test_run7_asset_not_dict(self):
        self.write_json({"assets": ["Laptop"]})
        result = filter_assets(category="Electronics", min_value=100, max_value=1000, file_path=self.path)
        self.assertEqual(result, [])

    # run 8, flip len(A) = 1 -> A = [] (loop never runs)
    def test_run8_no_assets(self):
        self.write_json({"assets": []})
        result = filter_assets(category="Electronics", min_value=100, max_value=1000, file_path=self.path)
        self.assertEqual(result, [])

    # run 9, flip list(A) -> A = 5
    def test_run9_assets_not_list(self):
        self.write_json({"assets": 5})
        self.assertIs(filter_assets(category="Electronics", min_value=100, max_value=1000, file_path=self.path), False)

    # run 10, flip dict(D) -> D = [LAPTOP]
    def test_run10_data_not_dict(self):
        self.write_json([LAPTOP])
        self.assertIs(filter_assets(category="Electronics", min_value=100, max_value=1000, file_path=self.path), False)

    # run 11, flip valid JSON -> file holds "{assets"
    def test_run11_invalid_json(self):
        self.path.write_text("{assets", encoding="utf-8")
        self.assertIs(filter_assets(category="Electronics", min_value=100, max_value=1000, file_path=self.path), False)

    # run 12, flip file opens -> p is a missing file
    def test_run12_missing_file(self):
        missing = Path(self.temp.name) / "missing.json"
        self.assertIs(filter_assets(category="Electronics", min_value=100, max_value=1000, file_path=missing), False)

    # run 13, flip p is str/Path -> p = 404
    def test_run13_path_wrong_type(self):
        self.assertIs(filter_assets(category="Electronics", min_value=100, max_value=1000, file_path=404), False)

    # run 14, flip p ≠ None -> p = None (default path, PROJECT_ROOT patched to the temp folder)
    def test_run14_default_path(self):
        root = Path(self.temp.name)
        (root / "data").mkdir()
        (root / "data" / "assets.json").write_text(json.dumps({"assets": [LAPTOP]}), encoding="utf-8")
        with patch("src.filter_assets.PROJECT_ROOT", root):
            self.assertEqual(filter_assets(category="Electronics", min_value=100, max_value=1000), [LAPTOP])

    # run 15, flip lo ≤ hi -> lo = 1000, hi = 100
    def test_run15_min_more_than_max(self):
        self.assertIs(filter_assets(category="Electronics", min_value=1000, max_value=100, file_path=self.path), False)

    # run 16, flip hi ≥ 0 -> hi = -1
    def test_run16_max_negative(self):
        self.assertIs(filter_assets(category="Electronics", min_value=100, max_value=-1, file_path=self.path), False)

    # run 17, flip num(hi) -> hi = "1000"
    def test_run17_max_not_number(self):
        self.assertIs(filter_assets(category="Electronics", min_value=100, max_value="1000", file_path=self.path), False)

    # run 18, flip lo ≥ 0 -> lo = -100
    def test_run18_min_negative(self):
        self.assertIs(filter_assets(category="Electronics", min_value=-100, max_value=1000, file_path=self.path), False)

    # run 19, flip num(lo) -> lo = float("inf")
    def test_run19_min_not_finite(self):
        self.assertIs(filter_assets(category="Electronics", min_value=float("inf"), max_value=1000,
                                    file_path=self.path), False)

    # run 20, flip l = None -> l = "Office" (now the location is checked too)
    def test_run20_location_given(self):
        result = filter_assets(category="Electronics", location="Office", min_value=100, max_value=1000,
                               file_path=self.path)
        self.assertEqual(result, [LAPTOP])

    # run 21, flip s = None -> s = "Available" (now the status is checked too)
    def test_run21_status_given(self):
        result = filter_assets(category="Electronics", status="Available", min_value=100, max_value=1000,
                               file_path=self.path)
        self.assertEqual(result, [LAPTOP])

    # run 22, flip c not blank -> c = "   "
    def test_run22_category_blank(self):
        self.assertIs(filter_assets(category="   ", min_value=100, max_value=1000, file_path=self.path), False)

    # run 23, flip str(c) -> c = 3
    def test_run23_category_not_string(self):
        self.assertIs(filter_assets(category=3, min_value=100, max_value=1000, file_path=self.path), False)


if __name__ == "__main__":
    unittest.main()