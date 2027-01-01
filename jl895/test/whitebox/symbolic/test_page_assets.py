# white box testing - symbolic execution
# tool: unittest
# one test per path in the symbolic tree, each comment gives the path condition (PC)
# symbols: g = page, s = page_size, p = file_path, D = data in the file, A = D["assets"],
#          a = A[0], b = A[1], n = the number of pages
# n is 1 when 1 asset is kept, when 2 are kept n is 2 if s = 1 and n is 1 if s >= 2
# the loop is unrolled to at most 2 passes, 2 are needed to have more than 1 page
# ... means the same as the path before it up to that point

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.page_assets import page_assets

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
MONITOR = {"asset_id": 2, "name": "Dell Monitor", "category": "Electronics",
           "value": 200.0, "status": "In Use", "location": "Warehouse"}


class TestPageAssetsSymbolic(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_assets(LAPTOP)

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    def write_assets(self, *assets):
        self.write_json({"assets": list(assets)})

    # P1, not int(g) -> False
    def test_p1_page_not_int(self):
        self.assertIs(page_assets(1.0, 1, self.path), False)

    # P2, int(g) and g < 1 -> False
    def test_p2_page_too_small(self):
        self.assertIs(page_assets(0, 1, self.path), False)

    # P3, ok g and not int(s) -> False
    def test_p3_page_size_not_int(self):
        self.assertIs(page_assets(1, "1", self.path), False)

    # P4, ok g and int(s) and s < 1 -> False
    def test_p4_page_size_too_small(self):
        self.assertIs(page_assets(1, 0, self.path), False)

    # P5, ok g and ok s and p != None and not (str(p) or Path(p)) -> False
    def test_p5_bad_path_type(self):
        self.assertIs(page_assets(1, 1, b"assets.json"), False)

    # P6, ok g and ok s and ok p and not opens(p) -> False
    def test_p6_file_does_not_open(self):
        self.assertIs(page_assets(1, 1, Path(self.temp.name) / "missing.json"), False)

    # P7, ok g and ok s and opens(p) and not json(D) -> False
    def test_p7_not_json(self):
        self.path.write_text("assets", encoding="utf-8")
        self.assertIs(page_assets(1, 1, self.path), False)

    # P8, ... and json(D) and not dict(D) -> False
    def test_p8_data_not_dict(self):
        self.write_json("assets")
        self.assertIs(page_assets(1, 1, self.path), False)

    # P9, ... and dict(D) and not list(A) -> False
    def test_p9_assets_not_list(self):
        self.write_json({"assets": None})
        self.assertIs(page_assets(1, 1, self.path), False)

    # P10, ... and list(A) and len(A) = 0 -> [], 0
    def test_p10_no_assets(self):
        self.write_assets()
        self.assertEqual(page_assets(1, 1, self.path), ([], 0))

    # P11 to P13, ... and list(A) and len(A) = 1 and

    # P11, not dict(a) -> [], 0
    def test_p11_asset_not_dict(self):
        self.write_assets(42)
        self.assertEqual(page_assets(1, 1, self.path), ([], 0))

    # P12, dict(a) and g > n -> None
    def test_p12_one_asset_page_not_there(self):
        self.assertIsNone(page_assets(2, 1, self.path))

    # P13, dict(a) and g <= n -> [a], 1
    def test_p13_one_asset(self):
        self.assertEqual(page_assets(1, 1, self.path), ([LAPTOP], 1))

    # P14 to P22, ... and list(A) and len(A) = 2 and

    # P14, not dict(a) and not dict(b) -> [], 0
    def test_p14_both_not_dict(self):
        self.write_assets(42, None)
        self.assertEqual(page_assets(1, 1, self.path), ([], 0))

    # P15, dict(a) and not dict(b) and g > n -> None
    def test_p15_second_not_dict_page_not_there(self):
        self.write_assets(LAPTOP, None)
        self.assertIsNone(page_assets(2, 1, self.path))

    # P16, dict(a) and not dict(b) and g <= n -> [a], 1
    def test_p16_second_not_dict(self):
        self.write_assets(LAPTOP, None)
        self.assertEqual(page_assets(1, 1, self.path), ([LAPTOP], 1))

    # P17, not dict(a) and dict(b) and g > n -> None
    def test_p17_first_not_dict_page_not_there(self):
        self.write_assets(42, MONITOR)
        self.assertIsNone(page_assets(2, 1, self.path))

    # P18, not dict(a) and dict(b) and g <= n -> [b], 1
    def test_p18_first_not_dict(self):
        self.write_assets(42, MONITOR)
        self.assertEqual(page_assets(1, 1, self.path), ([MONITOR], 1))

    # P19, dict(a) and dict(b) and g > n -> None
    def test_p19_two_assets_page_not_there(self):
        self.write_assets(LAPTOP, MONITOR)
        self.assertIsNone(page_assets(3, 1, self.path))

    # P20 to P22 take the same path, dict(a) and dict(b) and g <= n
    # it is split up because the result depends on s and g

    # P20, s = 1 and g = 1 -> [a], 2
    def test_p20_two_pages_first(self):
        self.write_assets(LAPTOP, MONITOR)
        self.assertEqual(page_assets(1, 1, self.path), ([LAPTOP], 2))

    # P21, s = 1 and g = 2 -> [b], 2
    def test_p21_two_pages_second(self):
        self.write_assets(LAPTOP, MONITOR)
        self.assertEqual(page_assets(2, 1, self.path), ([MONITOR], 2))

    # P22, s >= 2 and g = 1 -> [a, b], 1
    def test_p22_both_on_one_page(self):
        self.write_assets(LAPTOP, MONITOR)
        self.assertEqual(page_assets(1, 2, self.path), ([LAPTOP, MONITOR], 1))

    # P23, ok g and ok s and p = None and (rest as P13) -> [a], 1  (default path, PROJECT_ROOT patched)
    def test_p23_default_path(self):
        root = Path(self.temp.name)
        (root / "data").mkdir()
        (root / "data" / "assets.json").write_text(json.dumps({"assets": [MONITOR]}), encoding="utf-8")
        with patch("src.page_assets.PROJECT_ROOT", root):
            self.assertEqual(page_assets(1, 1), ([MONITOR], 1))


if __name__ == "__main__":
    unittest.main()