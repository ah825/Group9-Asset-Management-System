# white box testing - symbolic execution
# tool: unittest
# one test per path in the symbolic tree, each comment gives the path condition (PC)
# symbols: c = category, s = status, l = location, lo = min_value, hi = max_value, p = file_path,
#          D = data in the file, A = D["assets"], a = A[0], v = a["value"]
# ok(x) means x is a str that isnt blank, num(x) means x is an int or float (not bool), finite and >= 0
# norm(x) = x with extra spaces removed and lowercased
# the main loop is unrolled to at most 1 pass

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.filter_assets import filter_assets

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}


class TestFilterAssetsSymbolic(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_json({"assets": [LAPTOP]})

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # P1, c ≠ None ∧ ¬ok(c) -> False
    def test_p1_bad_category(self):
        self.assertIs(filter_assets(category=" ", file_path=self.path), False)

    # P2, (c = None ∨ ok(c)) ∧ s ≠ None ∧ ¬ok(s) -> False
    def test_p2_bad_status(self):
        self.assertIs(filter_assets(status=1, file_path=self.path), False)

    # P3, ok text so far ∧ l ≠ None ∧ ¬ok(l) -> False
    def test_p3_bad_location(self):
        self.assertIs(filter_assets(location="", file_path=self.path), False)

    # P4, ok text ∧ lo ≠ None ∧ ¬num(lo) -> False
    def test_p4_bad_min(self):
        self.assertIs(filter_assets(min_value=float("nan"), file_path=self.path), False)

    # P5, ok text ∧ (lo = None ∨ num(lo)) ∧ hi ≠ None ∧ ¬num(hi) -> False
    def test_p5_bad_max(self):
        self.assertIs(filter_assets(max_value=False, file_path=self.path), False)

    # P6, ok text ∧ num(lo) ∧ num(hi) ∧ lo > hi -> False
    def test_p6_min_more_than_max(self):
        self.assertIs(filter_assets(min_value=2, max_value=1, file_path=self.path), False)

    # P7, ok inputs ∧ p ≠ None ∧ ¬(str(p) ∨ Path(p)) -> False
    def test_p7_bad_path_type(self):
        self.assertIs(filter_assets(file_path=b"assets.json"), False)

    # P8, ok inputs ∧ valid(p) ∧ ¬opens(p) -> False
    def test_p8_file_does_not_open(self):
        self.assertIs(filter_assets(file_path=Path(self.temp.name) / "missing.json"), False)

    # P9, ok inputs ∧ opens(p) ∧ ¬json(D) -> False
    def test_p9_not_json(self):
        self.path.write_text("assets", encoding="utf-8")
        self.assertIs(filter_assets(file_path=self.path), False)

    # P10, ... ∧ json(D) ∧ ¬dict(D) -> False
    def test_p10_data_not_dict(self):
        self.write_json("assets")
        self.assertIs(filter_assets(file_path=self.path), False)

    # P11, ... ∧ dict(D) ∧ ¬list(A) -> False
    def test_p11_assets_not_list(self):
        self.write_json({"assets": None})
        self.assertIs(filter_assets(file_path=self.path), False)

    # P12, ... ∧ list(A) ∧ len(A) = 0 -> []
    def test_p12_no_assets(self):
        self.write_json({"assets": []})
        self.assertEqual(filter_assets(file_path=self.path), [])

    # P13, ... ∧ len(A) = 1 ∧ ¬dict(a) -> []
    def test_p13_asset_not_dict(self):
        self.write_json({"assets": [42]})
        self.assertEqual(filter_assets(file_path=self.path), [])

    # P14, ... ∧ dict(a) ∧ c ≠ None ∧ ¬str(a.category) -> []
    def test_p14_asset_text_not_string(self):
        self.write_json({"assets": [dict(LAPTOP, category=["Electronics"])]})
        self.assertEqual(filter_assets(category="Electronics", file_path=self.path), [])

    # P15, ... ∧ dict(a) ∧ c ≠ None ∧ str(a.category) ∧ norm(a.category) ≠ norm(c) -> []
    def test_p15_text_no_match(self):
        self.assertEqual(filter_assets(category="Furniture", file_path=self.path), [])

    # P16, ... ∧ dict(a) ∧ text matches ∧ (lo ≠ None ∨ hi ≠ None) ∧ ¬num(v) -> []
    def test_p16_asset_value_not_number(self):
        self.write_json({"assets": [dict(LAPTOP, value=None)]})
        self.assertEqual(filter_assets(max_value=1000, file_path=self.path), [])

    # P17, ... ∧ num(v) ∧ lo ≠ None ∧ v < lo -> []
    def test_p17_below_min(self):
        self.assertEqual(filter_assets(min_value=751, file_path=self.path), [])

    # P18, ... ∧ num(v) ∧ (lo = None ∨ v ≥ lo) ∧ hi ≠ None ∧ v > hi -> []
    def test_p18_above_max(self):
        self.assertEqual(filter_assets(min_value=1, max_value=749, file_path=self.path), [])

    # P19, ... ∧ num(v) ∧ lo ≤ v ≤ hi -> [a]
    def test_p19_inside_range(self):
        self.assertEqual(filter_assets(min_value=750, max_value=750, file_path=self.path), [LAPTOP])

    # P20, ... ∧ dict(a) ∧ c = s = l = None ∧ lo = hi = None -> [a]  (no filters at all)
    def test_p20_no_filters(self):
        self.assertEqual(filter_assets(file_path=self.path), [LAPTOP])

    # P21, ... ∧ dict(a) ∧ norm(a.category) = norm(c) ∧ norm(a.status) = norm(s) ∧ norm(a.location) = norm(l)
    #      ∧ lo = hi = None -> [a]
    def test_p21_all_text_match(self):
        result = filter_assets(category="electronics", status="AVAILABLE", location=" office ", file_path=self.path)
        self.assertEqual(result, [LAPTOP])

    # P22, ok inputs ∧ p = None ∧ (rest as P20) -> [a]  (default path, PROJECT_ROOT patched)
    def test_p22_default_path(self):
        root = Path(self.temp.name)
        (root / "data").mkdir()
        (root / "data" / "assets.json").write_text(json.dumps({"assets": [LAPTOP]}), encoding="utf-8")
        with patch("src.filter_assets.PROJECT_ROOT", root):
            self.assertEqual(filter_assets(), [LAPTOP])


if __name__ == "__main__":
    unittest.main()