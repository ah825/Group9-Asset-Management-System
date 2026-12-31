# white box testing - statement testing
# tool: unittest, coverage.py (statement coverage)
# smallest set of tests that runs every statement in compare_assets at least once
# line numbers are from src/compare_assets.py

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.compare_assets import compare_assets

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "status": "Available", "location": "Office", "value": 750.0}
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture",
        "status": "In Use", "location": "Office", "value": 120.0}


class TestCompareAssetsStatement(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_json({"assets": [LAPTOP, DESK]})

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # S1, covers lines 11-13 (id isnt positive)
    def test_s1_bad_id(self):
        self.assertIs(compare_assets(0, 2, self.path), False)

    # S2, covers lines 14-15 (both ids are the same)
    def test_s2_same_id(self):
        self.assertIs(compare_assets(1, 1, self.path), False)

    # S3, covers lines 17-18 (file path is the wrong type)
    def test_s3_path_wrong_type(self):
        self.assertIs(compare_assets(1, 2, 404), False)

    # S4, covers lines 20, 23, 26-30 (file isnt valid json)
    def test_s4_invalid_json(self):
        self.path.write_text("{assets", encoding="utf-8")
        self.assertIs(compare_assets(1, 2, self.path), False)

    # S5, covers lines 32-33 (file data isnt a dict)
    def test_s5_data_not_dict(self):
        self.write_json([LAPTOP, DESK])
        self.assertIs(compare_assets(1, 2, self.path), False)

    # S6, covers lines 34-36 (assets isnt a list)
    def test_s6_assets_not_list(self):
        self.write_json({"assets": 5})
        self.assertIs(compare_assets(1, 2, self.path), False)

    # S7, covers lines 38-43 (an asset that isnt a dict), 50-56 (both ids dont exist)
    def test_s7_both_missing(self):
        self.write_json({"assets": ["Laptop"]})
        self.assertEqual(compare_assets(1, 2, self.path), ([1, 2], [], None))

    # S8, covers lines 44-47, 58-72 (one of the values isnt valid)
    def test_s8_value_not_valid(self):
        self.write_json({"assets": [LAPTOP, dict(DESK, value="free")]})
        missing, details, difference = compare_assets(1, 2, self.path)
        self.assertEqual(missing, [])
        self.assertEqual(details[4], ("value", 750.0, "free", False))
        self.assertIsNone(difference)

    # S9, covers lines 21 (default path), 74 (both values are valid)
    def test_s9_default_path(self):
        root = Path(self.temp.name)
        (root / "data").mkdir()
        (root / "data" / "assets.json").write_text(json.dumps({"assets": [LAPTOP, DESK]}), encoding="utf-8")
        with patch("src.compare_assets.PROJECT_ROOT", root):
            self.assertEqual(compare_assets(1, 2), ([], [
                ("name", "Dell Laptop", "Desk", False),
                ("category", "Electronics", "Furniture", False),
                ("status", "Available", "In Use", False),
                ("location", "Office", "Office", True),
                ("value", 750.0, 120.0, False),
            ], 630.0))


if __name__ == "__main__":
    unittest.main()