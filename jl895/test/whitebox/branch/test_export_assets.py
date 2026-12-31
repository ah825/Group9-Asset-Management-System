# white box testing - branch testing
# tool: unittest, coverage.py (branch coverage)
# smallest set of tests that takes every branch in export_assets at least once
# line numbers are from src/export_assets.py, T = true branch, F = false branch
# lines 55 and 65 have an if inside the line, both sides of those are taken as well

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.export_assets import export_assets

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}


class TestExportAssetsBranch(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.folder = Path(self.temp.name)
        self.path = self.folder / "assets.json"
        self.csv_path = self.folder / "report.csv"
        self.write_json({"assets": [LAPTOP]})

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # B1, line 11 T
    def test_b1_name_not_string(self):
        self.assertIs(export_assets(5, ["name"], False, self.path), False)

    # B2, line 11 F, line 15 T, line 17 T
    def test_b2_name_only_csv(self):
        self.assertIs(export_assets(".csv", ["name"], False, self.path), False)

    # B3, line 15 F, line 17 F, line 20 F, line 22 T
    def test_b3_fields_not_list(self):
        self.assertIs(export_assets("report", "name", False, self.path), False)

    # B4, line 22 F, line 25 enter loop, line 26 F then T
    def test_b4_field_repeated(self):
        self.assertIs(export_assets("report", ["name", "name"], False, self.path), False)

    # B5, line 25 loop ends, line 30 T
    def test_b5_path_wrong_type(self):
        self.assertIs(export_assets("report", ["name"], False, 404), False)

    # B6, line 30 F, line 33 F, line 42 except taken
    def test_b6_file_missing(self):
        self.assertIs(export_assets("report", ["name"], False, self.folder / "gone.json"), False)

    # B7, line 45 T
    def test_b7_data_not_dict(self):
        self.write_json([LAPTOP])
        self.assertIs(export_assets("report", ["name"], False, self.path), False)

    # B8, line 45 F, line 48 T
    def test_b8_assets_not_list(self):
        self.write_json({"assets": 5})
        self.assertIs(export_assets("report", ["name"], False, self.path), False)

    # B9, line 48 F, line 53 enter loop and loop ends, line 54 F, line 59 T
    def test_b9_no_rows(self):
        self.write_json({"assets": ["Laptop"]})
        self.assertEqual(export_assets("report", ["name"], False, self.path), (0, self.csv_path))
        self.assertFalse(self.csv_path.exists())

    # B10, line 54 T, line 59 F, line 65 F (only makes a new file), line 69 except taken
    def test_b10_file_exists(self):
        self.csv_path.write_text("old report", encoding="utf-8")
        self.assertIsNone(export_assets("report", ["name"], False, self.path))
        self.assertEqual(self.csv_path.read_text(encoding="utf-8"), "old report")

    # B11, line 71 except taken (half of an emoji cant be saved)
    def test_b11_cannot_be_saved(self):
        self.write_json({"assets": [dict(LAPTOP, name="\ud83d")]})
        self.assertIs(export_assets("report", ["name"], False, self.path), False)

    # B12, line 20 T, line 33 T, line 55 T and F (the location is missing), line 65 T (file is replaced),
    #      neither except is taken
    def test_b12_default_path_replaced(self):
        data = self.folder / "data"
        data.mkdir()
        (data / "assets.json").write_text(json.dumps({"assets": [dict(LAPTOP, location=None)]}), encoding="utf-8")
        (data / "report.csv").write_text("old report", encoding="utf-8")
        with patch("src.export_assets.PROJECT_ROOT", self.folder):
            self.assertEqual(export_assets("report", replace=True), (1, data / "report.csv"))
        self.assertEqual((data / "report.csv").read_text(encoding="utf-8-sig"),
                         "asset_id,name,category,value,status,location\n"
                         "1,Dell Laptop,Electronics,750.0,Available,\n")


if __name__ == "__main__":
    unittest.main()