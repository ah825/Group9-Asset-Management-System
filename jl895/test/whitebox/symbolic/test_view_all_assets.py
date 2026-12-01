# white box testing - symbolic execution
# tool: unittest
# one test per path in the symbolic tree, each comment gives the path condition (PC)
# symbols: s = sort_by, d = descending, p = file_path, D = data in the file, A = D["assets"],
#          a = A[0], b = A[1], v = a[s], w = b[s]
# num(x) means x is an int or float (not bool) and finite, ok(x) means x is a str that isnt blank
# norm(x) = x with the spaces at the ends removed and lowercased
# the main loop is unrolled to at most 2 passes, 2 are only needed to see the order

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.view_all_assets import view_all_assets

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture",
        "value": 120.0, "status": "In Use", "location": "Office"}


class TestViewAllAssetsSymbolic(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_json({"assets": [LAPTOP]})

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # P1, s not in FIELDS -> False
    def test_p1_unknown_field(self):
        self.assertIs(view_all_assets("owner", False, self.path), False)

    # P2, s in FIELDS and not bool(d) -> False
    def test_p2_descending_not_bool(self):
        self.assertIs(view_all_assets("name", None, self.path), False)

    # P3, ok inputs and p != None and not (str(p) or Path(p)) -> False
    def test_p3_bad_path_type(self):
        self.assertIs(view_all_assets(file_path=b"assets.json"), False)

    # P4, ok inputs and valid(p) and not opens(p) -> False
    def test_p4_file_does_not_open(self):
        self.assertIs(view_all_assets(file_path=Path(self.temp.name) / "missing.json"), False)

    # P5, ok inputs and opens(p) and not json(D) -> False
    def test_p5_not_json(self):
        self.path.write_text("assets", encoding="utf-8")
        self.assertIs(view_all_assets(file_path=self.path), False)

    # P6, ... and json(D) and not dict(D) -> False
    def test_p6_data_not_dict(self):
        self.write_json("assets")
        self.assertIs(view_all_assets(file_path=self.path), False)

    # P7, ... and dict(D) and not list(A) -> False
    def test_p7_assets_not_list(self):
        self.write_json({"assets": None})
        self.assertIs(view_all_assets(file_path=self.path), False)

    # P8, ... and list(A) and len(A) = 0 -> []
    def test_p8_no_assets(self):
        self.write_json({"assets": []})
        self.assertEqual(view_all_assets(file_path=self.path), [])

    # P9, ... and len(A) = 1 and not dict(a) -> []
    def test_p9_asset_not_dict(self):
        self.write_json({"assets": [42]})
        self.assertEqual(view_all_assets(file_path=self.path), [])

    # P10, ... and len(A) = 1 and dict(a) and s in {asset_id, value} and num(v) -> [a]
    def test_p10_number_field_ok(self):
        self.assertEqual(view_all_assets("value", False, self.path), [LAPTOP])

    # P11, ... and len(A) = 1 and dict(a) and s in {asset_id, value} and not num(v) -> [a]
    def test_p11_number_field_bad(self):
        bad = dict(LAPTOP, value="750")
        self.write_json({"assets": [bad]})
        self.assertEqual(view_all_assets("value", False, self.path), [bad])

    # P12, ... and len(A) = 1 and dict(a) and s not in {asset_id, value} and ok(v) -> [a]
    def test_p12_text_field_ok(self):
        self.assertEqual(view_all_assets("status", False, self.path), [LAPTOP])

    # P13, ... and len(A) = 1 and dict(a) and s not in {asset_id, value} and not ok(v) -> [a]
    def test_p13_text_field_bad(self):
        bad = dict(LAPTOP, status=" ")
        self.write_json({"assets": [bad]})
        self.assertEqual(view_all_assets("status", False, self.path), [bad])

    # P14, ... and len(A) = 2 and num(v) and num(w) and v > w and not d -> [b, a]
    def test_p14_numbers_ascending(self):
        self.write_json({"assets": [LAPTOP, DESK]})
        self.assertEqual(view_all_assets("value", False, self.path), [DESK, LAPTOP])

    # P15, ... and len(A) = 2 and num(v) and num(w) and v > w and d -> [a, b]
    def test_p15_numbers_descending(self):
        self.write_json({"assets": [LAPTOP, DESK]})
        self.assertEqual(view_all_assets("value", True, self.path), [LAPTOP, DESK])

    # P16, ... and len(A) = 2 and ok(v) and ok(w) and norm(v) < norm(w) and not d -> [a, b]
    def test_p16_text_ascending(self):
        lower = dict(LAPTOP, name=" a laptop")
        self.write_json({"assets": [lower, DESK]})
        self.assertEqual(view_all_assets("name", False, self.path), [lower, DESK])

    # P17, ... and len(A) = 2 and ok(v) and ok(w) and norm(v) < norm(w) and d -> [b, a]
    def test_p17_text_descending(self):
        lower = dict(LAPTOP, name=" a laptop")
        self.write_json({"assets": [lower, DESK]})
        self.assertEqual(view_all_assets("name", True, self.path), [DESK, lower])

    # P18, ... and len(A) = 2 and v = w -> [a, b]  (same order as the file)
    def test_p18_same_value(self):
        self.write_json({"assets": [DESK, LAPTOP]})
        self.assertEqual(view_all_assets("location", True, self.path), [DESK, LAPTOP])

    # P19, ... and len(A) = 2 and not num(v) and num(w) -> [b, a]  (bad values go at the end)
    def test_p19_bad_value_at_end(self):
        bad = dict(LAPTOP, asset_id=None)
        self.write_json({"assets": [bad, DESK]})
        self.assertEqual(view_all_assets(file_path=self.path), [DESK, bad])

    # P20, ok inputs and p = None and (rest as P10) -> [a]  (default path, PROJECT_ROOT patched)
    def test_p20_default_path(self):
        root = Path(self.temp.name)
        (root / "data").mkdir()
        (root / "data" / "assets.json").write_text(json.dumps({"assets": [LAPTOP]}), encoding="utf-8")
        with patch("src.view_all_assets.PROJECT_ROOT", root):
            self.assertEqual(view_all_assets(), [LAPTOP])


if __name__ == "__main__":
    unittest.main()