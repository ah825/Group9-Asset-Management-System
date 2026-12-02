# white box testing - branch testing
# tool: unittest, coverage.py (branch coverage)
# smallest set of tests that takes every branch in filter_assets at least once
# line numbers are from src/filter_assets.py, T = true branch, F = false branch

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


class TestFilterAssetsBranch(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_json({"assets": [LAPTOP, DESK]})

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # B1, line 12 enter loop, line 13 F, line 15 T
    def test_b1_blank_category(self):
        self.assertIs(filter_assets(category="", file_path=self.path), False)

    # B2, line 13 T, line 12 loop ends, line 19 enter loop, line 20 T
    def test_b2_negative_minimum(self):
        self.assertIs(filter_assets(min_value=-1, file_path=self.path), False)

    # B3, line 20 F, line 19 loop ends, line 22 T
    def test_b3_minimum_more_than_maximum(self):
        self.assertIs(filter_assets(min_value=10, max_value=5, file_path=self.path), False)

    # B4, line 22 F, line 25 T
    def test_b4_path_wrong_type(self):
        self.assertIs(filter_assets(file_path=404), False)

    # B5, line 25 F, line 28 F, line 36 except taken
    def test_b5_invalid_json(self):
        self.path.write_text("{assets", encoding="utf-8")
        self.assertIs(filter_assets(file_path=self.path), False)

    # B6, line 39 T
    def test_b6_data_not_dict(self):
        self.write_json([LAPTOP])
        self.assertIs(filter_assets(file_path=self.path), False)

    # B7, line 39 F, line 42 T
    def test_b7_assets_not_list(self):
        self.write_json({"assets": 5})
        self.assertIs(filter_assets(file_path=self.path), False)

    # B8, line 15 F, line 28 T, line 42 F, line 47 enter loop and loop ends, line 48 T and F,
    #     line 52 enter loop, line 54 T (break) and F, line 52 loop ends without break,
    #     line 57 T and F, line 60 T, lines 62, 64 and 66 T and F
    def test_b8_default_path_all_skips(self):
        root = Path(self.temp.name)
        (root / "data").mkdir()
        (root / "data" / "assets.json").write_text(json.dumps({"assets": [
            "Laptop",                       # line 48 T
            DESK,                           # line 54 T, line 57 T
            dict(LAPTOP, value="cheap"),    # line 62 T
            dict(LAPTOP, value=50),         # line 64 T
            dict(LAPTOP, value=5000),       # line 66 T
            LAPTOP,                         # lines 62, 64 and 66 F
        ]}), encoding="utf-8")
        with patch("src.filter_assets.PROJECT_ROOT", root):
            result = filter_assets(category="electronics", min_value=100, max_value=1000)
        self.assertEqual(result, [LAPTOP])

    # B9, line 52 loop never runs (no text filters), line 60 F (no value range)
    def test_b9_no_filters(self):
        self.assertEqual(filter_assets(file_path=self.path), [LAPTOP, DESK])


if __name__ == "__main__":
    unittest.main()