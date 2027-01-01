# white box testing - statement testing
# tool: unittest, coverage.py (statement coverage)
# smallest set of tests that runs every statement in page_assets at least once
# line numbers are from src/page_assets.py

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.page_assets import page_assets

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture",
        "value": 120.0, "status": "In Use", "location": "Warehouse"}


class TestPageAssetsStatement(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_json({"assets": [LAPTOP, DESK]})

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # S1, covers lines 9-10 (page is too small)
    def test_s1_page_too_small(self):
        self.assertIs(page_assets(0, 1, self.path), False)

    # S2, covers lines 12-13 (page size is too small)
    def test_s2_page_size_too_small(self):
        self.assertIs(page_assets(1, 0, self.path), False)

    # S3, covers lines 15-16 (file path is the wrong type)
    def test_s3_path_wrong_type(self):
        self.assertIs(page_assets(1, 1, 404), False)

    # S4, covers lines 18, 21, 24-28 (file isnt valid json)
    def test_s4_invalid_json(self):
        self.path.write_text("{assets", encoding="utf-8")
        self.assertIs(page_assets(1, 1, self.path), False)

    # S5, covers lines 30-31 (file data isnt a dict)
    def test_s5_data_not_dict(self):
        self.write_json([LAPTOP])
        self.assertIs(page_assets(1, 1, self.path), False)

    # S6, covers lines 32-34 (assets isnt a list)
    def test_s6_assets_not_list(self):
        self.write_json({"assets": 5})
        self.assertIs(page_assets(1, 1, self.path), False)

    # S7, covers lines 36-37, 41-42 (no assets)
    def test_s7_no_assets(self):
        self.write_json({"assets": []})
        self.assertEqual(page_assets(1, 1, self.path), ([], 0))

    # S8, covers lines 38-39, 45, 48-49 (page doesnt exist)
    def test_s8_page_not_there(self):
        self.assertIsNone(page_assets(3, 1, self.path))

    # S9, covers lines 19, 51-52 (default path, second page)
    def test_s9_default_path_second_page(self):
        root = Path(self.temp.name)
        (root / "data").mkdir()
        (root / "data" / "assets.json").write_text(json.dumps({"assets": [LAPTOP, DESK]}), encoding="utf-8")
        with patch("src.page_assets.PROJECT_ROOT", root):
            self.assertEqual(page_assets(2, 1), ([DESK], 2))


if __name__ == "__main__":
    unittest.main()