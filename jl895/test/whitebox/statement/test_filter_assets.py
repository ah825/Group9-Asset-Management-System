# white box testing - statement testing
# tool: unittest, coverage.py (statement coverage)
# smallest set of tests that runs every statement in filter_assets at least once
# line numbers are from src/filter_assets.py

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.filter_assets import filter_assets

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture",
        "value": 120.0, "status": "In Use", "location": "Office"}


class TestFilterAssetsStatement(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_json({"assets": [LAPTOP, DESK]})

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # S1, covers lines 15-16 (blank category)
    def test_s1_blank_category(self):
        self.assertIs(filter_assets(category="", file_path=self.path), False)

    # S2, covers lines 14, 19-21 (negative minimum)
    def test_s2_negative_minimum(self):
        self.assertIs(filter_assets(min_value=-1, file_path=self.path), False)

    # S3, covers lines 22-23 (minimum more than maximum)
    def test_s3_minimum_more_than_maximum(self):
        self.assertIs(filter_assets(min_value=10, max_value=5, file_path=self.path), False)

    # S4, covers lines 25-26 (file path is the wrong type)
    def test_s4_path_wrong_type(self):
        self.assertIs(filter_assets(file_path=404), False)

    # S5, covers lines 31, 36-37 (file isnt valid json)
    def test_s5_invalid_json(self):
        self.path.write_text("{assets", encoding="utf-8")
        self.assertIs(filter_assets(file_path=self.path), False)

    # S6, covers lines 39-40 (file data isnt a dict)
    def test_s6_data_not_dict(self):
        self.write_json([LAPTOP])
        self.assertIs(filter_assets(file_path=self.path), False)

    # S7, covers lines 41-43 (assets isnt a list)
    def test_s7_assets_not_list(self):
        self.write_json({"assets": 5})
        self.assertIs(filter_assets(file_path=self.path), False)

    # S8, covers lines 17, 29, 45-71 (default path, every asset skipped a different way, then one match)
    def test_s8_default_path_all_skips(self):
        root = Path(self.temp.name)
        (root / "data").mkdir()
        (root / "data" / "assets.json").write_text(json.dumps({"assets": [
            "Laptop",                       # not a dict, line 49
            DESK,                           # wrong category, lines 55-56, 58
            dict(LAPTOP, value="cheap"),    # value not a number, line 63
            dict(LAPTOP, value=50),         # below the minimum, line 65
            dict(LAPTOP, value=5000),       # above the maximum, line 67
            LAPTOP,                         # matches, line 69
        ]}), encoding="utf-8")
        with patch("src.filter_assets.PROJECT_ROOT", root):
            result = filter_assets(category="electronics", min_value=100, max_value=1000)
        self.assertEqual(result, [LAPTOP])


if __name__ == "__main__":
    unittest.main()