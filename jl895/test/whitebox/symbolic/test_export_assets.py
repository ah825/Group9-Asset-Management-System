# white box testing - symbolic execution
# tool: unittest
# one test per path in the symbolic tree, each comment gives the path condition (PC)
# symbols: n = file_name, F = fields, r = replace, p = file_path, E = EXPORT_FIELDS,
#          t = n with the spaces and .csv taken off, o = the csv path made from t,
#          D = data in the file, A = D["assets"], a = A[0], b = A[1],
#          f = F[0], g = F[1], v = a[f] the first detail of the first asset
# allowed(n) means n has none of the characters that cant be in a file name, csv(n) means n ends with .csv
# both loops are unrolled to at most 2 passes, 2 are needed to repeat a detail
# ... means the same as the path before it up to that point

import csv
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.export_assets import export_assets

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
MONITOR = {"asset_id": 2, "name": "Dell Monitor", "category": "Electronics",
           "value": 200.55, "status": "In Use", "location": "Warehouse"}


class TestExportAssetsSymbolic(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.folder = Path(self.temp.name)
        self.path = self.folder / "assets.json"
        self.csv_path = self.folder / "report.csv"
        self.write_assets(LAPTOP)

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    def write_assets(self, *assets):
        self.write_json({"assets": list(assets)})

    # checks what was returned and the rows in report.csv
    def check_csv(self, result, rows):
        self.assertEqual(result, (len(rows) - 1, self.csv_path))
        with self.csv_path.open(newline="", encoding="utf-8-sig") as file:
            self.assertEqual(list(csv.reader(file)), rows)

    # P1, not str(n) -> False
    def test_p1_name_not_string(self):
        self.assertIs(export_assets(None, ["name"], False, self.path), False)

    # P2, str(n) and not allowed(n) -> False
    def test_p2_name_not_allowed(self):
        self.assertIs(export_assets("reports/june", ["name"], False, self.path), False)

    # P3, str(n) and allowed(n) and not csv(n) and t = "" -> False
    def test_p3_name_blank(self):
        self.assertIs(export_assets(" ", ["name"], False, self.path), False)

    # P4, str(n) and allowed(n) and csv(n) and t = "" -> False
    def test_p4_name_only_csv(self):
        self.assertIs(export_assets(" .csv", ["name"], False, self.path), False)

    # P5, ok n and F != None and not (list(F) or tuple(F)) -> False
    def test_p5_fields_not_list(self):
        self.assertIs(export_assets("report", {"name"}, False, self.path), False)

    # P6, ok n and list(F) and len(F) = 0 -> False
    def test_p6_fields_empty(self):
        self.assertIs(export_assets("report", [], False, self.path), False)

    # P7, ok n and list(F) and len(F) = 1 and f not in E -> False
    def test_p7_first_field_unknown(self):
        self.assertIs(export_assets("report", ["colour"], False, self.path), False)

    # P8, ok n and list(F) and len(F) = 2 and f in E and g not in E -> False
    def test_p8_second_field_unknown(self):
        self.assertIs(export_assets("report", ["name", "colour"], False, self.path), False)

    # P9, ok n and list(F) and len(F) = 2 and f in E and g in E and g = f -> False
    def test_p9_second_field_repeated(self):
        self.assertIs(export_assets("report", ["name", "name"], False, self.path), False)

    # P10, ok n and ok F and p != None and not (str(p) or Path(p)) -> False
    def test_p10_bad_path_type(self):
        self.assertIs(export_assets("report", ["name"], False, b"assets.json"), False)

    # P11, ok n and ok F and ok p and not opens(p) -> False
    def test_p11_file_does_not_open(self):
        self.assertIs(export_assets("report", ["name"], False, self.folder / "missing.json"), False)

    # P12, ok n and ok F and opens(p) and not json(D) -> False
    def test_p12_not_json(self):
        self.path.write_text("assets", encoding="utf-8")
        self.assertIs(export_assets("report", ["name"], False, self.path), False)

    # P13, ... and json(D) and not dict(D) -> False
    def test_p13_data_not_dict(self):
        self.write_json("assets")
        self.assertIs(export_assets("report", ["name"], False, self.path), False)

    # P14, ... and dict(D) and not list(A) -> False
    def test_p14_assets_not_list(self):
        self.write_json({"assets": None})
        self.assertIs(export_assets("report", ["name"], False, self.path), False)

    # P15, ... and list(A) and len(A) = 0 -> (0, o)
    def test_p15_no_assets(self):
        self.write_assets()
        self.assertEqual(export_assets("report", ["name"], False, self.path), (0, self.csv_path))

    # P16, ... and list(A) and len(A) = 1 and not dict(a) -> (0, o)
    def test_p16_asset_not_dict(self):
        self.write_assets(42)
        self.assertEqual(export_assets("report", ["name"], False, self.path), (0, self.csv_path))

    # P17, ... and len(A) = 1 and dict(a) and len(F) = 1 and v != None and not r and not exists(o) -> (1, o)
    def test_p17_one_field(self):
        self.check_csv(export_assets("report", ["name"], False, self.path), [["name"], ["Dell Laptop"]])

    # P18, ... and len(A) = 1 and dict(a) and len(F) = 1 and v = None and not r and not exists(o) -> (1, o), v is blank
    def test_p18_detail_blank(self):
        self.write_assets(dict(LAPTOP, name=None))
        self.check_csv(export_assets("report", ["name"], False, self.path), [["name"], [""]])

    # P19, ... and len(A) = 1 and dict(a) and len(F) = 2 and g != f and not r and not exists(o) -> (1, o)
    def test_p19_two_fields(self):
        self.check_csv(export_assets("report", ("value", "name"), False, self.path),
                       [["value", "name"], ["750.0", "Dell Laptop"]])

    # P20, ... and len(A) = 1 and dict(a) and F = None and not r and not exists(o) -> (1, o) with every detail
    def test_p20_all_fields(self):
        self.check_csv(export_assets("report", None, False, self.path), [
            ["asset_id", "name", "category", "value", "status", "location"],
            ["1", "Dell Laptop", "Electronics", "750.0", "Available", "Office"]])

    # P21, csv(n) and t != "" and (rest as P17) -> (1, o)
    def test_p21_name_ends_with_csv(self):
        self.check_csv(export_assets("report.csv", ["name"], False, self.path), [["name"], ["Dell Laptop"]])

    # P22, ... and len(A) = 2 and dict(a) and dict(b) and len(F) = 1 and not r and not exists(o) -> (2, o)
    def test_p22_two_assets(self):
        self.write_assets(LAPTOP, MONITOR)
        self.check_csv(export_assets("report", ["value"], False, self.path), [["value"], ["750.0"], ["200.55"]])

    # P23, ... and len(A) = 1 and dict(a) and not r and exists(o) -> None
    def test_p23_file_exists(self):
        self.csv_path.write_text("old report", encoding="utf-8")
        self.assertIsNone(export_assets("report", ["name"], False, self.path))
        self.assertEqual(self.csv_path.read_text(encoding="utf-8"), "old report")

    # P24, ... and len(A) = 1 and dict(a) and r and exists(o) -> (1, o)
    def test_p24_file_replaced(self):
        self.csv_path.write_text("old report", encoding="utf-8")
        self.check_csv(export_assets("report", ["name"], True, self.path), [["name"], ["Dell Laptop"]])

    # P25, ... and len(A) = 1 and dict(a) and r and not opens(o) -> False
    def test_p25_csv_does_not_open(self):
        self.csv_path.mkdir()
        self.assertIs(export_assets("report", ["name"], True, self.path), False)

    # P26, ... and len(A) = 1 and dict(a) and not r and opens(o) and v cant be saved as utf-8 -> False
    def test_p26_detail_cannot_be_saved(self):
        self.write_assets(dict(LAPTOP, name="\udc00"))
        self.assertIs(export_assets("report", ["name"], False, self.path), False)

    # P27, p = None and (rest as P17) -> (1, o)  (default path, PROJECT_ROOT patched)
    def test_p27_default_path(self):
        data = self.folder / "data"
        data.mkdir()
        (data / "assets.json").write_text(json.dumps({"assets": [MONITOR]}), encoding="utf-8")
        self.csv_path = data / "report.csv"
        with patch("src.export_assets.PROJECT_ROOT", self.folder):
            self.check_csv(export_assets("report", ["name"]), [["name"], ["Dell Monitor"]])


if __name__ == "__main__":
    unittest.main()