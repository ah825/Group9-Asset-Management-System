# white box testing - symbolic execution
# tool: unittest
# one test per path in the symbolic tree, each comment gives the path condition (PC)
# symbols: c = count, l = location, p = file_path, D = data in the file, A = D["assets"],
#          a = A[0], b = A[1], s = a["status"], t = b["status"], k = a["location"],
#          norm(x) = x with all spaces removed and lowercased
# retired(x) means str(x) and norm(x) = "retired"
# the main loop is unrolled to at most 2 passes, 2 are needed to pick fewer than there are
# ... means the same as the path before it up to that point

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.pick_assets import pick_assets

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
MONITOR = {"asset_id": 2, "name": "Dell Monitor", "category": "Electronics",
           "value": 200.0, "status": "In Use", "location": "Warehouse"}


class TestPickAssetsSymbolic(unittest.TestCase):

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

    # P1, not int(c) -> False
    def test_p1_count_not_int(self):
        self.assertIs(pick_assets(1.0, None, self.path), False)

    # P2, int(c) and c < 1 -> False
    def test_p2_count_too_small(self):
        self.assertIs(pick_assets(0, None, self.path), False)

    # P3, ok c and l != None and not str(l) -> False
    def test_p3_location_not_string(self):
        self.assertIs(pick_assets(1, 1, self.path), False)

    # P4, ok c and l != None and str(l) and l is blank -> False
    def test_p4_location_blank(self):
        self.assertIs(pick_assets(1, "  ", self.path), False)

    # P5, ok c and ok l and p != None and not (str(p) or Path(p)) -> False
    def test_p5_bad_path_type(self):
        self.assertIs(pick_assets(1, None, b"assets.json"), False)

    # P6, ok c and ok l and ok p and not opens(p) -> False
    def test_p6_file_does_not_open(self):
        self.assertIs(pick_assets(1, None, Path(self.temp.name) / "missing.json"), False)

    # P7, ok c and ok l and opens(p) and not json(D) -> False
    def test_p7_not_json(self):
        self.path.write_text("assets", encoding="utf-8")
        self.assertIs(pick_assets(1, None, self.path), False)

    # P8, ... and json(D) and not dict(D) -> False
    def test_p8_data_not_dict(self):
        self.write_json("assets")
        self.assertIs(pick_assets(1, None, self.path), False)

    # P9, ... and dict(D) and not list(A) -> False
    def test_p9_assets_not_list(self):
        self.write_json({"assets": None})
        self.assertIs(pick_assets(1, None, self.path), False)

    # P10, ... and list(A) and len(A) = 0 -> []
    def test_p10_no_assets(self):
        self.write_assets()
        self.assertEqual(pick_assets(1, None, self.path), [])

    # P11, ... and len(A) = 1 and not dict(a) -> []
    def test_p11_asset_not_dict(self):
        self.write_assets(42)
        self.assertEqual(pick_assets(1, None, self.path), [])

    # P12, ... and len(A) = 1 and dict(a) and retired(s) -> []
    def test_p12_asset_retired(self):
        self.write_assets(dict(LAPTOP, status="Retired"))
        self.assertEqual(pick_assets(1, None, self.path), [])

    # P13, ... and len(A) = 1 and dict(a) and not str(s) and l = None -> [a]
    def test_p13_status_not_string(self):
        laptop = dict(LAPTOP, status=None)
        self.write_assets(laptop)
        self.assertEqual(pick_assets(1, None, self.path), [laptop])

    # P14, ... and len(A) = 1 and dict(a) and str(s) and not retired(s) and l = None -> [a]
    def test_p14_one_allowed_asset(self):
        self.assertEqual(pick_assets(1, None, self.path), [LAPTOP])

    # P15 to P17, ... and len(A) = 1 and dict(a) and str(s) and not retired(s) and l != None and

    # P15, not str(k) -> []
    def test_p15_asset_location_not_string(self):
        self.write_assets(dict(LAPTOP, location=None))
        self.assertEqual(pick_assets(1, "Office", self.path), [])

    # P16, str(k) and norm(k) != norm(l) -> []
    def test_p16_location_different(self):
        self.assertEqual(pick_assets(1, "Warehouse", self.path), [])

    # P17, str(k) and norm(k) = norm(l) -> [a]
    def test_p17_location_same(self):
        self.assertEqual(pick_assets(1, " OFF ice", self.path), [LAPTOP])

    # P18 to P20, ... and len(A) = 1 and dict(a) and not str(s) and l != None and

    # P18, not str(k) -> []
    def test_p18_no_status_location_not_string(self):
        self.write_assets({"asset_id": 1})
        self.assertEqual(pick_assets(1, "Office", self.path), [])

    # P19, str(k) and norm(k) != norm(l) -> []
    def test_p19_no_status_location_different(self):
        self.write_assets({"asset_id": 1, "location": "Office"})
        self.assertEqual(pick_assets(1, "Warehouse", self.path), [])

    # P20, str(k) and norm(k) = norm(l) -> [a]
    def test_p20_no_status_location_same(self):
        self.write_assets({"asset_id": 1, "location": "Office"})
        self.assertEqual(pick_assets(1, "office", self.path), [{"asset_id": 1, "location": "Office"}])

    # P21, ... and len(A) = 2 and l = None and not retired(s) and not retired(t) and c < 2 -> [a] or [b]
    def test_p21_two_allowed_one_picked(self):
        self.write_assets(LAPTOP, MONITOR)
        self.assertIn(pick_assets(1, None, self.path), ([LAPTOP], [MONITOR]))

    # P22, ... and len(A) = 2 and l = None and not retired(s) and not retired(t) and c >= 2 -> [a, b] or [b, a]
    def test_p22_two_allowed_both_picked(self):
        self.write_assets(LAPTOP, MONITOR)
        self.assertIn(pick_assets(3, None, self.path), ([LAPTOP, MONITOR], [MONITOR, LAPTOP]))

    # P23, ... and len(A) = 2 and l = None and retired(s) and not retired(t) -> [b]
    def test_p23_first_is_skipped(self):
        self.write_assets(dict(LAPTOP, status="retired"), MONITOR)
        self.assertEqual(pick_assets(2, None, self.path), [MONITOR])

    # P24, ... and len(A) = 2 and l = None and not retired(s) and retired(t) -> [a]
    def test_p24_second_is_skipped(self):
        self.write_assets(LAPTOP, dict(MONITOR, status="retired"))
        self.assertEqual(pick_assets(2, None, self.path), [LAPTOP])

    # P25, ok c and l = None and p = None and (rest as P14) -> [a]  (default path, PROJECT_ROOT patched)
    def test_p25_default_path(self):
        root = Path(self.temp.name)
        (root / "data").mkdir()
        (root / "data" / "assets.json").write_text(json.dumps({"assets": [MONITOR]}), encoding="utf-8")
        with patch("src.pick_assets.PROJECT_ROOT", root):
            self.assertEqual(pick_assets(1), [MONITOR])


if __name__ == "__main__":
    unittest.main()