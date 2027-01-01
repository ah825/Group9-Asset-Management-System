# white box testing - branch testing
# tool: unittest, coverage.py (branch coverage)
# smallest set of tests that takes every branch in page_assets at least once
# line numbers are from src/page_assets.py, T = true branch, F = false branch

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


class TestPageAssetsBranch(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_json({"assets": [LAPTOP, DESK]})

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # B1, line 9 T
    def test_b1_page_too_small(self):
        self.assertIs(page_assets(0, 1, self.path), False)

    # B2, line 9 F, line 12 T
    def test_b2_page_size_too_small(self):
        self.assertIs(page_assets(1, 0, self.path), False)

    # B3, line 12 F, line 15 T
    def test_b3_path_wrong_type(self):
        self.assertIs(page_assets(1, 1, 404), False)

    # B4, line 15 F, line 18 F, line 27 except taken
    def test_b4_invalid_json(self):
        self.path.write_text("{assets", encoding="utf-8")
        self.assertIs(page_assets(1, 1, self.path), False)

    # B5, line 30 T
    def test_b5_data_not_dict(self):
        self.write_json([LAPTOP])
        self.assertIs(page_assets(1, 1, self.path), False)

    # B6, line 30 F, line 33 T
    def test_b6_assets_not_list(self):
        self.write_json({"assets": 5})
        self.assertIs(page_assets(1, 1, self.path), False)

    # B7, line 33 F, line 37 enter loop and loop ends, line 38 F, line 41 T
    def test_b7_only_record_not_dict(self):
        self.write_json({"assets": ["Laptop"]})
        self.assertEqual(page_assets(1, 1, self.path), ([], 0))

    # B8, line 38 T, line 41 F, line 48 T
    def test_b8_page_not_there(self):
        self.assertIsNone(page_assets(3, 1, self.path))

    # B9, line 18 T, line 48 F
    def test_b9_default_path_second_page(self):
        root = Path(self.temp.name)
        (root / "data").mkdir()
        (root / "data" / "assets.json").write_text(json.dumps({"assets": [LAPTOP, DESK]}), encoding="utf-8")
        with patch("src.page_assets.PROJECT_ROOT", root):
            self.assertEqual(page_assets(2, 1), ([DESK], 2))


if __name__ == "__main__":
    unittest.main()