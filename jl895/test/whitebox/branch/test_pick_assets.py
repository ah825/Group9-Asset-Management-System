# white box testing - branch testing
# tool: unittest, coverage.py (branch coverage)
# smallest set of tests that takes every branch in pick_assets at least once
# line numbers are from src/pick_assets.py, T = true branch, F = false branch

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


class TestPickAssetsBranch(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_json({"assets": [LAPTOP, DESK]})

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # B1, line 10 T
    def test_b1_count_too_small(self):
        self.assertIs(pick_assets(0, None, self.path), False)

    # B2, line 10 F, line 13 T
    def test_b2_blank_location(self):
        self.assertIs(pick_assets(1, "  ", self.path), False)

    # B3, line 13 F, line 16 T
    def test_b3_path_wrong_type(self):
        self.assertIs(pick_assets(1, None, 404), False)

    # B4, line 16 F, line 19 F, line 28 except taken
    def test_b4_invalid_json(self):
        self.path.write_text("{assets", encoding="utf-8")
        self.assertIs(pick_assets(1, None, self.path), False)

    # B5, line 31 T
    def test_b5_data_not_dict(self):
        self.write_json([LAPTOP])
        self.assertIs(pick_assets(1, None, self.path), False)

    # B6, line 31 F, line 34 T
    def test_b6_assets_not_list(self):
        self.write_json({"assets": 5})
        self.assertIs(pick_assets(1, None, self.path), False)

    # B7, line 19 T, line 34 F, line 38 enter loop and loop ends, line 39 T and F,
    #     line 44 T and F, line 48 T, line 50 T and F, line 52 T and F
    def test_b7_default_path_one_location(self):
        root = Path(self.temp.name)
        (root / "data").mkdir()
        (root / "data" / "assets.json").write_text(json.dumps({"assets": [
            "Laptop",                        # not a dict, line 39 T
            dict(LAPTOP, status="Retired"),  # retired, line 44 T
            dict(LAPTOP, location=None),     # location isnt a string, line 50 T
            DESK,                            # different location, line 52 T
            LAPTOP,                          # line 39 F, 44 F, 50 F and 52 F
        ]}), encoding="utf-8")
        with patch("src.pick_assets.PROJECT_ROOT", root):
            self.assertEqual(pick_assets(5, "office"), [LAPTOP])

    # B8, line 48 F
    def test_b8_all_locations(self):
        self.assertCountEqual(pick_assets(5, None, self.path), [LAPTOP, DESK])


if __name__ == "__main__":
    unittest.main()