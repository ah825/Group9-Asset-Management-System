# white box testing - statement testing
# tool: unittest, coverage.py (statement coverage)
# smallest set of tests that runs every statement in export_assets at least once
# line numbers are from src/export_assets.py

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.export_assets import export_assets

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}


class TestExportAssetsStatement(unittest.TestCase):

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

    # S1, covers lines 11-12 (file name has a character that isnt allowed)
    def test_s1_bad_name(self):
        self.assertIs(export_assets("report?", ["name"], False, self.path), False)

    # S2, covers lines 14-18 (file name is only .csv)
    def test_s2_name_only_csv(self):
        self.assertIs(export_assets(".csv", ["name"], False, self.path), False)

    # S3, covers lines 20, 22-23 (no details in the list)
    def test_s3_fields_empty(self):
        self.assertIs(export_assets("report", [], False, self.path), False)

    # S4, covers lines 24-28 (second detail isnt a real one)
    def test_s4_field_unknown(self):
        self.assertIs(export_assets("report", ["name", "price"], False, self.path), False)

    # S5, covers lines 30-31 (file path is the wrong type)
    def test_s5_path_wrong_type(self):
        self.assertIs(export_assets("report", ["name"], False, 404), False)

    # S6, covers lines 33, 36, 39-43 (file isnt valid json)
    def test_s6_invalid_json(self):
        self.path.write_text("{assets", encoding="utf-8")
        self.assertIs(export_assets("report", ["name"], False, self.path), False)

    # S7, covers lines 45-46 (file data isnt a dict)
    def test_s7_data_not_dict(self):
        self.write_json([LAPTOP])
        self.assertIs(export_assets("report", ["name"], False, self.path), False)

    # S8, covers lines 47-49 (assets isnt a list)
    def test_s8_assets_not_list(self):
        self.write_json({"assets": 5})
        self.assertIs(export_assets("report", ["name"], False, self.path), False)

    # S9, covers lines 52-54 (an asset that isnt a dict), 58-60 (nothing to export)
    def test_s9_no_rows(self):
        self.write_json({"assets": ["Laptop"]})
        self.assertEqual(export_assets("report", ["name"], False, self.path), (0, self.csv_path))
        self.assertFalse(self.csv_path.exists())

    # S10, covers lines 55, 64-65, 69-70 (the csv is already there)
    def test_s10_file_exists(self):
        self.csv_path.write_text("old report", encoding="utf-8")
        self.assertIsNone(export_assets("report", ["name"], False, self.path))
        self.assertEqual(self.csv_path.read_text(encoding="utf-8"), "old report")

    # S11, covers lines 66-68, 71-72 (half of an emoji cant be saved)
    def test_s11_cannot_be_saved(self):
        self.write_json({"assets": [dict(LAPTOP, name="\ud83d")]})
        self.assertIs(export_assets("report", ["name"], False, self.path), False)

    # S12, covers lines 21 (every detail), 34 (default path), 74 (exported)
    def test_s12_default_path(self):
        data = self.folder / "data"
        data.mkdir()
        (data / "assets.json").write_text(json.dumps({"assets": [LAPTOP]}), encoding="utf-8")
        with patch("src.export_assets.PROJECT_ROOT", self.folder):
            self.assertEqual(export_assets("report"), (1, data / "report.csv"))
        self.assertEqual((data / "report.csv").read_text(encoding="utf-8-sig"),
                         "asset_id,name,category,value,status,location\n"
                         "1,Dell Laptop,Electronics,750.0,Available,Office\n")


if __name__ == "__main__":
    unittest.main()