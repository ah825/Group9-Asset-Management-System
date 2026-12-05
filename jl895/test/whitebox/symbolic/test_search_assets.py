# white box testing - symbolic execution
# tool: unittest
# one test per path in the symbolic tree, each comment gives the path condition (PC)
# symbols: q = query, s = search_by, p = file_path, D = data in the file, A = D["assets"],
#          a = A[0], b = A[1], v = a[s], norm(x) = x with extra spaces removed and lowercased
# whole(x) means x.strip() is all digits, int(x) means x is an int and not a bool
# the main loop is unrolled to at most 2 passes, 2 are only needed to see the order

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.search_assets import search_assets

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
MONITOR = {"asset_id": 2, "name": "Dell Monitor", "category": "Electronics",
           "value": 200.0, "status": "In Use", "location": "Warehouse"}


class TestSearchAssetsSymbolic(unittest.TestCase):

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
        self.assertIs(search_assets("dell", "category", self.path), False)

    # P2, s in FIELDS and not str(q) -> False
    def test_p2_query_not_string(self):
        self.assertIs(search_assets(1, "asset_id", self.path), False)

    # P3, s in FIELDS and str(q) and q is blank -> False
    def test_p3_query_blank(self):
        self.assertIs(search_assets("  ", "name", self.path), False)

    # P4, q not blank and s = asset_id and not whole(q) -> False
    def test_p4_id_not_whole(self):
        self.assertIs(search_assets("1.5", "asset_id", self.path), False)

    # P5, q not blank and s = asset_id and whole(q) and int(q) <= 0 -> False
    def test_p5_id_zero(self):
        self.assertIs(search_assets("0", "asset_id", self.path), False)

    # P6, ok inputs and p != None and not (str(p) or Path(p)) -> False
    def test_p6_bad_path_type(self):
        self.assertIs(search_assets("dell", "name", b"assets.json"), False)

    # P7, ok inputs and valid(p) and not opens(p) -> False
    def test_p7_file_does_not_open(self):
        self.assertIs(search_assets("dell", "name", Path(self.temp.name) / "missing.json"), False)

    # P8, ok inputs and opens(p) and not json(D) -> False
    def test_p8_not_json(self):
        self.path.write_text("assets", encoding="utf-8")
        self.assertIs(search_assets("dell", "name", self.path), False)

    # P9, ... and json(D) and not dict(D) -> False
    def test_p9_data_not_dict(self):
        self.write_json("assets")
        self.assertIs(search_assets("dell", "name", self.path), False)

    # P10, ... and dict(D) and not list(A) -> False
    def test_p10_assets_not_list(self):
        self.write_json({"assets": None})
        self.assertIs(search_assets("dell", "name", self.path), False)

    # P11, ... and list(A) and len(A) = 0 -> []
    def test_p11_no_assets(self):
        self.write_json({"assets": []})
        self.assertEqual(search_assets("dell", "name", self.path), [])

    # P12, ... and len(A) = 1 and not dict(a) -> []
    def test_p12_asset_not_dict(self):
        self.write_json({"assets": [42]})
        self.assertEqual(search_assets("dell", "name", self.path), [])

    # P13, ... and len(A) = 1 and dict(a) and s = asset_id and int(v) and v = int(q) -> [a]
    def test_p13_id_match(self):
        self.assertEqual(search_assets(" 1 ", "asset_id", self.path), [LAPTOP])

    # P14, ... and len(A) = 1 and dict(a) and s = asset_id and int(v) and v != int(q) -> []
    def test_p14_id_no_match(self):
        self.assertEqual(search_assets("2", "asset_id", self.path), [])

    # P15, ... and len(A) = 1 and dict(a) and s = asset_id and not int(v) -> []
    def test_p15_id_not_int(self):
        self.write_json({"assets": [dict(LAPTOP, asset_id="1")]})
        self.assertEqual(search_assets("1", "asset_id", self.path), [])

    # P16, ... and len(A) = 1 and dict(a) and s = name and str(v) and norm(q) in norm(v) -> [a]
    def test_p16_name_match(self):
        self.assertEqual(search_assets("  DELL   lap", "name", self.path), [LAPTOP])

    # P17, ... and len(A) = 1 and dict(a) and s = name and str(v) and norm(q) not in norm(v) -> []
    def test_p17_name_no_match(self):
        self.assertEqual(search_assets("desk", "name", self.path), [])

    # P18, ... and len(A) = 1 and dict(a) and s = name and not str(v) -> []
    def test_p18_name_not_string(self):
        self.write_json({"assets": [dict(LAPTOP, name=None)]})
        self.assertEqual(search_assets("dell", "name", self.path), [])

    # P19, ... and len(A) = 2 and a and b both match -> [a, b]  (same order as the file)
    def test_p19_both_match(self):
        self.write_json({"assets": [MONITOR, LAPTOP]})
        self.assertEqual(search_assets("dell", "name", self.path), [MONITOR, LAPTOP])

    # P20, ... and len(A) = 2 and only b matches -> [b]
    def test_p20_second_matches(self):
        self.write_json({"assets": [LAPTOP, MONITOR]})
        self.assertEqual(search_assets("monitor", "name", self.path), [MONITOR])

    # P21, ok inputs and p = None and (rest as P16) -> [a]  (default path, PROJECT_ROOT patched)
    def test_p21_default_path(self):
        root = Path(self.temp.name)
        (root / "data").mkdir()
        (root / "data" / "assets.json").write_text(json.dumps({"assets": [LAPTOP]}), encoding="utf-8")
        with patch("src.search_assets.PROJECT_ROOT", root):
            self.assertEqual(search_assets("dell"), [LAPTOP])


if __name__ == "__main__":
    unittest.main()