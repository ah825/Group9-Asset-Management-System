# white box testing - statement testing
# tool: unittest, coverage.py (statement coverage)
# smallest set of tests that runs every statement in pick_assets at least once
# line numbers are from src/pick_assets.py

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.pick_assets import pick_assets

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture",
        "value": 120.0, "status": "In Use", "location": "Warehouse"}


class TestPickAssetsStatement(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_json({"assets": [LAPTOP, DESK]})

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # S1, covers lines 10-11 (number is too small)
    def test_s1_count_too_small(self):
        self.assertIs(pick_assets(0, None, self.path), False)

    # S2, covers lines 13-14 (location is blank)
    def test_s2_blank_location(self):
        self.assertIs(pick_assets(1, "  ", self.path), False)

    # S3, covers lines 16-17 (file path is the wrong type)
    def test_s3_path_wrong_type(self):
        self.assertIs(pick_assets(1, None, 404), False)

    # S4, covers lines 19, 22, 25-29 (file isnt valid json)
    def test_s4_invalid_json(self):
        self.path.write_text("{assets", encoding="utf-8")
        self.assertIs(pick_assets(1, None, self.path), False)

    # S5, covers lines 31-32 (file data isnt a dict)
    def test_s5_data_not_dict(self):
        self.write_json([LAPTOP])
        self.assertIs(pick_assets(1, None, self.path), False)

    # S6, covers lines 33-35 (assets isnt a list)
    def test_s6_assets_not_list(self):
        self.write_json({"assets": 5})
        self.assertIs(pick_assets(1, None, self.path), False)

    # S7, covers lines 20, 37-58 (default path, one location)
    def test_s7_default_path_one_location(self):
        root = Path(self.temp.name)
        (root / "data").mkdir()
        (root / "data" / "assets.json").write_text(json.dumps({"assets": [
            "Laptop",                        # not a dict, line 40
            dict(LAPTOP, status="Retired"),  # retired, line 45
            dict(LAPTOP, location=None),     # location isnt a string, line 51
            DESK,                            # different location, line 53
            LAPTOP,                          # can be picked, line 55
        ]}), encoding="utf-8")
        with patch("src.pick_assets.PROJECT_ROOT", root):
            self.assertEqual(pick_assets(5, "office"), [LAPTOP])


if __name__ == "__main__":
    unittest.main()