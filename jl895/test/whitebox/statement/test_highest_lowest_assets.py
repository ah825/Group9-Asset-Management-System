# white box testing - statement testing
# tool: unittest, coverage.py (statement coverage)
# smallest set of tests that runs every statement in highest_lowest_assets at least once
# line numbers are from src/highest_lowest_assets.py

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.highest_lowest_assets import highest_lowest_assets

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture",
        "value": 120.0, "status": "In Use", "location": "Office"}


class TestHighestLowestAssetsStatement(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_json({"assets": [LAPTOP, DESK]})

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # S1, covers lines 9-10 (category is blank)
    def test_s1_blank_category(self):
        self.assertIs(highest_lowest_assets("  ", self.path), False)

    # S2, covers lines 12-13 (file path is the wrong type)
    def test_s2_path_wrong_type(self):
        self.assertIs(highest_lowest_assets(None, 404), False)

    # S3, covers lines 15, 18, 21-25 (file isnt valid json)
    def test_s3_invalid_json(self):
        self.path.write_text("{assets", encoding="utf-8")
        self.assertIs(highest_lowest_assets(None, self.path), False)

    # S4, covers lines 27-28 (file data isnt a dict)
    def test_s4_data_not_dict(self):
        self.write_json([LAPTOP])
        self.assertIs(highest_lowest_assets(None, self.path), False)

    # S5, covers lines 29-31 (assets isnt a list)
    def test_s5_assets_not_list(self):
        self.write_json({"assets": 5})
        self.assertIs(highest_lowest_assets(None, self.path), False)

    # S6, covers lines 16, 33-64 (default path, one category)
    def test_s6_default_path_one_category(self):
        spare = dict(LAPTOP, asset_id=3)
        root = Path(self.temp.name)
        (root / "data").mkdir()
        (root / "data" / "assets.json").write_text(json.dumps({"assets": [
            "Laptop",                       # not a dict, line 38
            dict(LAPTOP, category=None),    # category isnt a string, line 44
            DESK,                           # different category, line 46
            dict(LAPTOP, value="free"),     # value isnt a number, line 51
            LAPTOP,                         # first one found, lines 55 and 60
            spare,                          # same value, lines 57 and 62
        ]}), encoding="utf-8")
        with patch("src.highest_lowest_assets.PROJECT_ROOT", root):
            self.assertEqual(highest_lowest_assets("electronics"), ([LAPTOP, spare], [LAPTOP, spare]))


if __name__ == "__main__":
    unittest.main()