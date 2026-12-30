# white box testing - branch testing
# tool: unittest, coverage.py (branch coverage)
# smallest set of tests that takes every branch in highest_lowest_assets at least once
# line numbers are from src/highest_lowest_assets.py, T = true branch, F = false branch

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
VAN = {"asset_id": 3, "name": "Van", "category": "Vehicles",
       "value": 9000, "status": "Available", "location": "Warehouse"}


class TestHighestLowestAssetsBranch(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_json({"assets": [LAPTOP, DESK]})

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # B1, line 9 T
    def test_b1_blank_category(self):
        self.assertIs(highest_lowest_assets("  ", self.path), False)

    # B2, line 9 F, line 12 T
    def test_b2_path_wrong_type(self):
        self.assertIs(highest_lowest_assets(None, 404), False)

    # B3, line 12 F, line 15 F, line 24 except taken
    def test_b3_invalid_json(self):
        self.path.write_text("{assets", encoding="utf-8")
        self.assertIs(highest_lowest_assets(None, self.path), False)

    # B4, line 27 T
    def test_b4_data_not_dict(self):
        self.write_json([LAPTOP])
        self.assertIs(highest_lowest_assets(None, self.path), False)

    # B5, line 27 F, line 30 T
    def test_b5_assets_not_list(self):
        self.write_json({"assets": 5})
        self.assertIs(highest_lowest_assets(None, self.path), False)

    # B6, line 15 T, line 30 F, line 36 enter loop and loop ends, line 37 T and F,
    #     line 41 T, line 43 T and F, line 45 T and F, line 50 T and F
    def test_b6_default_path_one_category(self):
        root = Path(self.temp.name)
        (root / "data").mkdir()
        (root / "data" / "assets.json").write_text(json.dumps({"assets": [
            "Laptop",                       # not a dict, line 37 T
            dict(LAPTOP, category=None),    # category isnt a string, line 43 T
            DESK,                           # different category, line 45 T
            dict(LAPTOP, value="free"),     # value isnt a number, line 50 T
            LAPTOP,                         # line 37 F, 43 F, 45 F and 50 F
        ]}), encoding="utf-8")
        with patch("src.highest_lowest_assets.PROJECT_ROOT", root):
            self.assertEqual(highest_lowest_assets("electronics"), ([LAPTOP], [LAPTOP]))

    # B7, line 41 F, line 54 T and F, line 56 T and F, line 59 T and F, line 61 T and F
    def test_b7_all_comparing_values(self):
        desk_2 = dict(DESK, asset_id=4)
        van_2 = dict(VAN, asset_id=5)
        self.write_json({"assets": [
            LAPTOP,     # first one, line 54 T and 59 T
            DESK,       # new lowest, line 54 F, 56 F and 59 T
            VAN,        # new highest, line 54 T, 59 F and 61 F
            desk_2,     # same as the lowest, line 61 T
            van_2,      # same as the highest, line 56 T
        ]})
        self.assertEqual(highest_lowest_assets(None, self.path), ([VAN, van_2], [DESK, desk_2]))


if __name__ == "__main__":
    unittest.main()