# white box testing - symbolic execution
# tool: unittest
# one test per path in the symbolic tree, each comment gives the path condition (PC)
# symbols: c = category, p = file_path, D = data in the file, A = D["assets"],
#          a = A[0], b = A[1], k = a["category"], v = a["value"], w = b["value"],
#          norm(x) = x with all spaces removed and lowercased
# num(x) means x is an int or float (not bool), valid(x) means num(x) and finite(x) and x >= 0
# the main loop is unrolled to at most 2 passes, 2 are needed to compare the values

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.highest_lowest_assets import highest_lowest_assets

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
MONITOR = {"asset_id": 2, "name": "Dell Monitor", "category": "Electronics",
           "value": 200.0, "status": "In Use", "location": "Warehouse"}


class TestHighestLowestAssetsSymbolic(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_json({"assets": [LAPTOP]})

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # P1, c != None and not str(c) -> False
    def test_p1_category_not_string(self):
        self.assertIs(highest_lowest_assets(1, self.path), False)

    # P2, c != None and str(c) and c is blank -> False
    def test_p2_category_blank(self):
        self.assertIs(highest_lowest_assets("  ", self.path), False)

    # P3, ok c and p != None and not (str(p) or Path(p)) -> False
    def test_p3_bad_path_type(self):
        self.assertIs(highest_lowest_assets(None, b"assets.json"), False)

    # P4, ok c and ok p and not opens(p) -> False
    def test_p4_file_does_not_open(self):
        self.assertIs(highest_lowest_assets(None, Path(self.temp.name) / "missing.json"), False)

    # P5, ok c and opens(p) and not json(D) -> False
    def test_p5_not_json(self):
        self.path.write_text("assets", encoding="utf-8")
        self.assertIs(highest_lowest_assets(None, self.path), False)

    # P6, ... and json(D) and not dict(D) -> False
    def test_p6_data_not_dict(self):
        self.write_json("assets")
        self.assertIs(highest_lowest_assets(None, self.path), False)

    # P7, ... and dict(D) and not list(A) -> False
    def test_p7_assets_not_list(self):
        self.write_json({"assets": None})
        self.assertIs(highest_lowest_assets(None, self.path), False)

    # P8, ... and list(A) and len(A) = 0 -> ([], [])
    def test_p8_no_assets(self):
        self.write_json({"assets": []})
        self.assertEqual(highest_lowest_assets(None, self.path), ([], []))

    # P9, ... and len(A) = 1 and not dict(a) -> ([], [])
    def test_p9_asset_not_dict(self):
        self.write_json({"assets": [42]})
        self.assertEqual(highest_lowest_assets(None, self.path), ([], []))

    # P10, ... and len(A) = 1 and dict(a) and c != None and not str(k) -> ([], [])
    def test_p10_asset_category_not_string(self):
        self.write_json({"assets": [dict(LAPTOP, category=None)]})
        self.assertEqual(highest_lowest_assets("Electronics", self.path), ([], []))

    # P11, ... and len(A) = 1 and dict(a) and str(k) and norm(k) != norm(c) -> ([], [])
    def test_p11_category_different(self):
        self.assertEqual(highest_lowest_assets("Furniture", self.path), ([], []))

    # P12, ... and len(A) = 1 and dict(a) and str(k) and norm(k) = norm(c) and valid(v) -> ([a], [a])
    def test_p12_category_same(self):
        self.assertEqual(highest_lowest_assets(" ELEC tronics", self.path), ([LAPTOP], [LAPTOP]))

    # P13, ... and len(A) = 1 and dict(a) and c = None and not num(v) -> ([], [])
    def test_p13_value_not_number(self):
        self.write_json({"assets": [dict(LAPTOP, value="750")]})
        self.assertEqual(highest_lowest_assets(None, self.path), ([], []))

    # P14, ... and len(A) = 1 and dict(a) and c = None and num(v) and not finite(v) -> ([], [])
    def test_p14_value_not_finite(self):
        self.write_json({"assets": [dict(LAPTOP, value=float("inf"))]})
        self.assertEqual(highest_lowest_assets(None, self.path), ([], []))

    # P15, ... and len(A) = 1 and dict(a) and c = None and num(v) and finite(v) and v < 0 -> ([], [])
    def test_p15_value_negative(self):
        self.write_json({"assets": [dict(LAPTOP, value=-0.01)]})
        self.assertEqual(highest_lowest_assets(None, self.path), ([], []))

    # P16, ... and len(A) = 1 and dict(a) and c = None and valid(v) -> ([a], [a])
    def test_p16_one_valid_asset(self):
        self.assertEqual(highest_lowest_assets(None, self.path), ([LAPTOP], [LAPTOP]))

    # P17, ... and len(A) = 2 and valid(v) and valid(w) and w > v -> ([b], [a])
    def test_p17_second_is_higher(self):
        self.write_json({"assets": [MONITOR, LAPTOP]})
        self.assertEqual(highest_lowest_assets(None, self.path), ([LAPTOP], [MONITOR]))

    # P18, ... and len(A) = 2 and valid(v) and valid(w) and w < v -> ([a], [b])
    def test_p18_second_is_lower(self):
        self.write_json({"assets": [LAPTOP, MONITOR]})
        self.assertEqual(highest_lowest_assets(None, self.path), ([LAPTOP], [MONITOR]))

    # P19, ... and len(A) = 2 and valid(v) and valid(w) and w = v -> ([a, b], [a, b])
    def test_p19_same_value(self):
        same = dict(MONITOR, value=750)
        self.write_json({"assets": [LAPTOP, same]})
        self.assertEqual(highest_lowest_assets(None, self.path), ([LAPTOP, same], [LAPTOP, same]))

    # P20, ... and len(A) = 2 and not valid(v) and valid(w) -> ([b], [b])
    def test_p20_first_is_skipped(self):
        self.write_json({"assets": [dict(LAPTOP, value=None), MONITOR]})
        self.assertEqual(highest_lowest_assets(None, self.path), ([MONITOR], [MONITOR]))

    # P21, c = None and p = None and (rest as P16) -> ([a], [a])  (default path, PROJECT_ROOT patched)
    def test_p21_default_path(self):
        root = Path(self.temp.name)
        (root / "data").mkdir()
        (root / "data" / "assets.json").write_text(json.dumps({"assets": [MONITOR]}), encoding="utf-8")
        with patch("src.highest_lowest_assets.PROJECT_ROOT", root):
            self.assertEqual(highest_lowest_assets(), ([MONITOR], [MONITOR]))


if __name__ == "__main__":
    unittest.main()