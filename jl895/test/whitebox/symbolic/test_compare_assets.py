# white box testing - symbolic execution
# tool: unittest
# one test per path in the symbolic tree, each comment gives the path condition (PC)
# symbols: i = first_id, j = second_id, p = file_path, D = data in the file, A = D["assets"],
#          a = A[0], b = A[1], x = a["asset_id"], y = b["asset_id"],
#          f = the name of the first asset, g = the name of the second asset,
#          v = the value of the first asset, w = the value of the second asset,
#          norm(z) = z with all spaces removed and lowercased
# int(z) means z is an int (not bool), num(z) means z is an int or float (not bool)
# valid(z) means num(z) and finite(z) and z >= 0
# the main loop is unrolled to at most 2 passes, 2 are needed to find both assets
# the details loop always does 5 passes and each one works the same way, so only the name is followed

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.compare_assets import compare_assets

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "status": "Available", "location": "Office", "value": 750.0}
MONITOR = {"asset_id": 2, "name": "Dell Monitor", "category": "Electronics",
           "status": "In Use", "location": "Warehouse", "value": 200.55}


class TestCompareAssetsSymbolic(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_assets(LAPTOP, MONITOR)

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    def write_assets(self, *assets):
        self.write_json({"assets": list(assets)})

    # compares assets 1 and 2 and returns the row for the name
    def compare_names(self, first_name, second_name):
        self.write_assets(dict(LAPTOP, name=first_name), dict(MONITOR, name=second_name))
        return compare_assets(1, 2, self.path)[1][0]

    # compares assets 1 and 2 and returns the difference
    def compare_values(self, first_value, second_value):
        self.write_assets(dict(LAPTOP, value=first_value), dict(MONITOR, value=second_value))
        return compare_assets(1, 2, self.path)[2]

    # P1, not int(i) -> False
    def test_p1_first_id_not_int(self):
        self.assertIs(compare_assets(1.0, 2, self.path), False)

    # P2, int(i) and i <= 0 -> False
    def test_p2_first_id_not_positive(self):
        self.assertIs(compare_assets(-1, 2, self.path), False)

    # P3, ok i and not int(j) -> False
    def test_p3_second_id_not_int(self):
        self.assertIs(compare_assets(1, None, self.path), False)

    # P4, ok i and int(j) and j <= 0 -> False
    def test_p4_second_id_not_positive(self):
        self.assertIs(compare_assets(1, 0, self.path), False)

    # P5, ok i and ok j and i = j -> False
    def test_p5_same_id(self):
        self.assertIs(compare_assets(2, 2, self.path), False)

    # P6, ok ids and p != None and not (str(p) or Path(p)) -> False
    def test_p6_bad_path_type(self):
        self.assertIs(compare_assets(1, 2, b"assets.json"), False)

    # P7, ok ids and ok p and not opens(p) -> False
    def test_p7_file_does_not_open(self):
        self.assertIs(compare_assets(1, 2, Path(self.temp.name) / "missing.json"), False)

    # P8, ok ids and opens(p) and not json(D) -> False
    def test_p8_not_json(self):
        self.path.write_text("assets", encoding="utf-8")
        self.assertIs(compare_assets(1, 2, self.path), False)

    # P9, ... and json(D) and not dict(D) -> False
    def test_p9_data_not_dict(self):
        self.write_json("assets")
        self.assertIs(compare_assets(1, 2, self.path), False)

    # P10, ... and dict(D) and not list(A) -> False
    def test_p10_assets_not_list(self):
        self.write_json({"assets": None})
        self.assertIs(compare_assets(1, 2, self.path), False)

    # P11, ... and list(A) and len(A) = 0 -> ([i, j], [], None)
    def test_p11_no_assets(self):
        self.write_assets()
        self.assertEqual(compare_assets(1, 2, self.path), ([1, 2], [], None))

    # P12, ... and len(A) = 1 and not dict(a) -> ([i, j], [], None)
    def test_p12_asset_not_dict(self):
        self.write_assets(42)
        self.assertEqual(compare_assets(1, 2, self.path), ([1, 2], [], None))

    # P13, ... and len(A) = 1 and dict(a) and not int(x) -> ([i, j], [], None)
    def test_p13_asset_id_not_int(self):
        self.write_assets(dict(LAPTOP, asset_id=True))
        self.assertEqual(compare_assets(1, 2, self.path), ([1, 2], [], None))

    # P14, ... and len(A) = 1 and int(x) and x = i -> ([j], [], None)
    def test_p14_only_first_found(self):
        self.write_assets(LAPTOP)
        self.assertEqual(compare_assets(1, 2, self.path), ([2], [], None))

    # P15, ... and len(A) = 1 and int(x) and x != i and x = j -> ([i], [], None)
    def test_p15_only_second_found(self):
        self.write_assets(MONITOR)
        self.assertEqual(compare_assets(1, 2, self.path), ([1], [], None))

    # P16, ... and len(A) = 1 and int(x) and x != i and x != j -> ([i, j], [], None)
    def test_p16_neither_found(self):
        self.write_assets(LAPTOP)
        self.assertEqual(compare_assets(3, 4, self.path), ([3, 4], [], None))

    # P17, ... and len(A) = 2 and x = i and y = i -> ([j], [], None)
    def test_p17_first_repeated(self):
        self.write_assets(LAPTOP, LAPTOP)
        self.assertEqual(compare_assets(1, 2, self.path), ([2], [], None))

    # P18, ... and len(A) = 2 and x = j and y = j -> ([i], [], None)
    def test_p18_second_repeated(self):
        self.write_assets(MONITOR, MONITOR)
        self.assertEqual(compare_assets(1, 2, self.path), ([1], [], None))

    # P19, ... and len(A) = 2 and x = i and y = j and str(f) and str(g) and norm(f) = norm(g) -> same is True
    def test_p19_same_text(self):
        self.assertEqual(self.compare_names("Dell Laptop", "DELL  laptop "),
                         ("name", "Dell Laptop", "DELL  laptop ", True))

    # P20, ... and x = i and y = j and not str(f) and f = g -> same is True
    def test_p20_not_text_same(self):
        self.assertEqual(self.compare_names(None, None), ("name", None, None, True))

    # P21, ... and x = i and y = j and not str(f) and f != g -> same is False
    def test_p21_first_not_text(self):
        self.assertEqual(self.compare_names(5, "5"), ("name", 5, "5", False))

    # P22, ... and x = i and y = j and str(f) and not str(g) -> same is False
    def test_p22_second_not_text(self):
        self.assertEqual(self.compare_names("5", 5), ("name", "5", 5, False))

    # P23, ... and x = i and y = j and not num(v) -> difference is None
    def test_p23_first_value_not_number(self):
        self.assertIsNone(self.compare_values("750", 200))

    # P24, ... and x = i and y = j and num(v) and not finite(v) -> difference is None
    def test_p24_first_value_not_finite(self):
        self.assertIsNone(self.compare_values(float("inf"), 200))

    # P25, ... and x = i and y = j and num(v) and finite(v) and v < 0 -> difference is None
    def test_p25_first_value_negative(self):
        self.assertIsNone(self.compare_values(-0.01, 200))

    # P26, ... and x = i and y = j and valid(v) and not num(w) -> difference is None
    def test_p26_second_value_not_number(self):
        self.assertIsNone(self.compare_values(750, None))

    # P27, ... and x = i and y = j and valid(v) and num(w) and not finite(w) -> difference is None
    def test_p27_second_value_not_finite(self):
        self.assertIsNone(self.compare_values(750, float("nan")))

    # P28, ... and x = i and y = j and valid(v) and num(w) and finite(w) and w < 0 -> difference is None
    def test_p28_second_value_negative(self):
        self.assertIsNone(self.compare_values(750, -200))

    # P29, ... and x = i and y = j and str(f) and str(g) and norm(f) != norm(g) and valid(v) and valid(w)
    #      -> same is False and difference is round(abs(v - w), 2)
    def test_p29_first_then_second(self):
        missing, details, difference = compare_assets(1, 2, self.path)
        self.assertEqual(missing, [])
        self.assertEqual(details, [
            ("name", "Dell Laptop", "Dell Monitor", False),
            ("category", "Electronics", "Electronics", True),
            ("status", "Available", "In Use", False),
            ("location", "Office", "Warehouse", False),
            ("value", 750.0, 200.55, False),
        ])
        self.assertEqual(difference, 549.45)

    # P30, ... and x = j and y = i and valid(v) and valid(w) -> difference is round(abs(v - w), 2)
    def test_p30_second_then_first(self):
        missing, details, difference = compare_assets(2, 1, self.path)
        self.assertEqual(missing, [])
        self.assertEqual(details[0], ("name", "Dell Monitor", "Dell Laptop", False))
        self.assertEqual(difference, 549.45)

    # P31, ok ids and p = None and (rest as P29) -> same as P29  (default path, PROJECT_ROOT patched)
    def test_p31_default_path(self):
        root = Path(self.temp.name)
        (root / "data").mkdir()
        (root / "data" / "assets.json").write_text(json.dumps({"assets": [LAPTOP, MONITOR]}), encoding="utf-8")
        with patch("src.compare_assets.PROJECT_ROOT", root):
            self.assertEqual(compare_assets(1, 2)[2], 549.45)


if __name__ == "__main__":
    unittest.main()