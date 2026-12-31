# white box testing - loop testing
# tool: unittest
# export_assets has 4 loops, loop 4 is inside loop 3:
#   loop 1, "for character in file_name" checks the file name, it stops early at a character that isnt allowed
#   loop 2, "for field in fields" checks the details, it cant do 0 passes because an empty list is rejected first
#           there are only 6 details so n = 6, a 7th has to be a repeat (m = 3)
#   loop 3, "for asset in assets" makes the rows, tested with 0, 1, 2, m, n-1, n and n+1 passes (n = 10, m = 5)
#   loop 4, "for field in chosen" fills in a row, it does the same number of passes as loop 2 for each asset

import csv
import json
import tempfile
import unittest
from pathlib import Path

from src.export_assets import export_assets

FIELDS = ["asset_id", "name", "category", "value", "status", "location"]
N = 10
M = 5


class TestExportAssetsLoop(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.folder = Path(self.temp.name)
        self.path = self.folder / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # writes a file with the given number of assets and gives back the rows they should have in the csv
    def write_assets(self, count):
        rows = [[str(i), f"Asset {i:02d}", "Electronics", str(i * 100), "Available", "Office"]
                for i in range(1, count + 1)]
        self.write_json({"assets": [
            {"asset_id": i, "name": f"Asset {i:02d}", "category": "Electronics",
             "value": i * 100, "status": "Available", "location": "Office"} for i in range(1, count + 1)]})
        return rows

    def read_csv(self, name):
        with (self.folder / f"{name}.csv").open(newline="", encoding="utf-8-sig") as file:
            return list(csv.reader(file))

    # exports 1 asset with this file name
    def check_name(self, name):
        rows = self.write_assets(1)
        self.assertEqual(export_assets(name, None, False, self.path), (1, self.folder / f"{name}.csv"))
        self.assertEqual(self.read_csv(name), [FIELDS] + rows)

    # exports 1 asset with the first few details
    def check_fields(self, count):
        rows = self.write_assets(1)
        self.assertEqual(export_assets("report", FIELDS[:count], False, self.path),
                         (1, self.folder / "report.csv"))
        self.assertEqual(self.read_csv("report"), [FIELDS[:count], rows[0][:count]])

    # exports this many assets with every detail
    def check_assets(self, count):
        rows = self.write_assets(count)
        self.assertEqual(export_assets("report", None, False, self.path), (count, self.folder / "report.csv"))
        self.assertEqual(self.read_csv("report"), [FIELDS] + rows)

    # loop 1, checking the file name

    # L1, 0 passes
    def test_l1_name_zero_passes(self):
        self.write_assets(1)
        self.assertIs(export_assets("", None, False, self.path), False)

    # L2, 1 pass
    def test_l2_name_one_pass(self):
        self.check_name("a")

    # L3, m passes
    def test_l3_name_m_passes(self):
        self.check_name("a" * M)

    # L4, n passes
    def test_l4_name_n_passes(self):
        self.check_name("a" * N)

    # L5, n passes, it stops at the first character
    def test_l5_name_stops_on_first_pass(self):
        self.write_assets(1)
        self.assertIs(export_assets("?" + "a" * (N - 1), None, False, self.path), False)

    # L6, n passes, it stops at the last character
    def test_l6_name_stops_on_last_pass(self):
        self.write_assets(1)
        self.assertIs(export_assets("a" * (N - 1) + "?", None, False, self.path), False)

    # loop 2, checking the details, and loop 4, filling in the row

    # L7, not reached, there are no details
    def test_l7_details_not_reached(self):
        self.write_assets(1)
        self.assertIs(export_assets("report", [], False, self.path), False)

    # L8, 1 pass
    def test_l8_details_one_pass(self):
        self.check_fields(1)

    # L9, 2 passes
    def test_l9_details_two_passes(self):
        self.check_fields(2)

    # L10, m passes (3)
    def test_l10_details_m_passes(self):
        self.check_fields(3)

    # L11, n - 1 passes (5)
    def test_l11_details_n_minus_one_passes(self):
        self.check_fields(5)

    # L12, n passes (6)
    def test_l12_details_n_passes(self):
        self.check_fields(6)

    # L13, n + 1 passes (7), the last one is a repeat so it is rejected
    def test_l13_details_n_plus_one_passes(self):
        self.write_assets(1)
        self.assertIs(export_assets("report", FIELDS + ["name"], False, self.path), False)

    # L14, 1 pass, it stops at the first detail
    def test_l14_details_stops_on_first_pass(self):
        self.write_assets(1)
        self.assertIs(export_assets("report", ["price", "name", "value"], False, self.path), False)

    # loop 3, making a row for each asset

    # L15, skip the loop (0 passes)
    def test_l15_assets_zero_passes(self):
        self.write_assets(0)
        self.assertEqual(export_assets("report", None, False, self.path), (0, self.folder / "report.csv"))

    # L16, 1 pass
    def test_l16_assets_one_pass(self):
        self.check_assets(1)

    # L17, 2 passes
    def test_l17_assets_two_passes(self):
        self.check_assets(2)

    # L18, m passes
    def test_l18_assets_m_passes(self):
        self.check_assets(M)

    # L19, n - 1 passes
    def test_l19_assets_n_minus_one_passes(self):
        self.check_assets(N - 1)

    # L20, n passes
    def test_l20_assets_n_passes(self):
        self.check_assets(N)

    # L21, n + 1 passes
    def test_l21_assets_n_plus_one_passes(self):
        self.check_assets(N + 1)

    # L22, m passes, loop 4 isnt reached for the ones that arent assets
    def test_l22_assets_some_skipped(self):
        self.write_json({"assets": ["junk", {"name": "Laptop"}, None, {"name": "Phone"}, 5]})
        self.assertEqual(export_assets("report", ["name"], False, self.path), (2, self.folder / "report.csv"))
        self.assertEqual(self.read_csv("report"), [["name"], ["Laptop"], ["Phone"]])

    # L23, n passes, loop 4 is never reached
    def test_l23_assets_all_skipped(self):
        self.write_json({"assets": ["junk"] * N})
        self.assertEqual(export_assets("report", None, False, self.path), (0, self.folder / "report.csv"))

    # L24, loop 3 does n passes and loop 4 only does 1 each time
    def test_l24_n_assets_one_detail(self):
        rows = self.write_assets(N)
        self.assertEqual(export_assets("report", ["name"], False, self.path), (N, self.folder / "report.csv"))
        self.assertEqual(self.read_csv("report"), [["name"]] + [[row[1]] for row in rows])


if __name__ == "__main__":
    unittest.main()