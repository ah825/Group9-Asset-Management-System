# white box testing - branch testing
# tool: unittest, coverage.py (branch coverage)
# smallest set of tests that takes every branch in compare_assets at least once
# line numbers are from src/compare_assets.py, T = true branch, F = false branch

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
VAN = {"asset_id": 3, "name": "Van", "category": "Vehicles",
       "status": "Available", "location": "Warehouse", "value": 9000}


class TestCompareAssetsBranch(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_json({"assets": [LAPTOP, DESK]})

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # B1, line 11 enter loop, line 12 T
    def test_b1_bad_id(self):
        self.assertIs(compare_assets(0, 2, self.path), False)

    # B2, line 12 F, line 11 loop ends, line 14 T
    def test_b2_same_id(self):
        self.assertIs(compare_assets(1, 1, self.path), False)

    # B3, line 14 F, line 17 T
    def test_b3_path_wrong_type(self):
        self.assertIs(compare_assets(1, 2, 404), False)

    # B4, line 17 F, line 20 F, line 29 except taken
    def test_b4_invalid_json(self):
        self.path.write_text("{assets", encoding="utf-8")
        self.assertIs(compare_assets(1, 2, self.path), False)

    # B5, line 32 T
    def test_b5_data_not_dict(self):
        self.write_json([LAPTOP, DESK])
        self.assertIs(compare_assets(1, 2, self.path), False)

    # B6, line 32 F, line 35 T
    def test_b6_assets_not_list(self):
        self.write_json({"assets": 5})
        self.assertIs(compare_assets(1, 2, self.path), False)

    # B7, line 35 F, line 41 enter loop and loop ends, line 42 T, line 51 T, line 53 T, line 55 T
    def test_b7_both_missing(self):
        self.write_json({"assets": ["Laptop"]})
        self.assertEqual(compare_assets(1, 2, self.path), ([1, 2], [], None))

    # B8, line 20 T, line 42 F, line 44 T and F, line 46 T and F, line 51 F, line 53 F, line 55 F,
    #     line 59 enter loop and loop ends, line 63 T and F, line 70 enter loop and loop ends, line 71 F
    def test_b8_default_path_both_found(self):
        root = Path(self.temp.name)
        (root / "data").mkdir()
        (root / "data" / "assets.json").write_text(json.dumps({"assets": [
            LAPTOP,     # the first asset, line 44 T
            VAN,        # not being compared, line 44 F and 46 F
            DESK,       # the second asset, line 46 T
        ]}), encoding="utf-8")
        with patch("src.compare_assets.PROJECT_ROOT", root):
            self.assertEqual(compare_assets(1, 2), ([], [
                ("name", "Dell Laptop", "Desk", False),             # both are text, line 63 T
                ("category", "Electronics", "Furniture", False),
                ("status", "Available", "In Use", False),
                ("location", "Office", "Office", True),
                ("value", 750.0, 120.0, False),                     # not text, line 63 F
            ], 630.0))

    # B9, line 71 T
    def test_b9_value_not_valid(self):
        self.write_json({"assets": [LAPTOP, dict(DESK, value="free")]})
        self.assertIsNone(compare_assets(1, 2, self.path)[2])


if __name__ == "__main__":
    unittest.main()