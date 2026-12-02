# white box testing - branch testing
# tool: unittest, coverage.py (branch coverage)
# smallest set of tests that takes every branch in search_assets at least once
# line numbers are from src/search_assets.py, T = true branch, F = false branch

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.search_assets import search_assets

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture",
        "value": 120.0, "status": "In Use", "location": "Office"}


class TestSearchAssetsBranch(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_json({"assets": [LAPTOP, DESK]})

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # B1, line 10 T
    def test_b1_unknown_field(self):
        self.assertIs(search_assets("dell", "price", self.path), False)

    # B2, line 10 F, line 12 T
    def test_b2_blank_query(self):
        self.assertIs(search_assets("  ", "name", self.path), False)

    # B3, line 12 F, line 16 T, line 17 T
    def test_b3_bad_id(self):
        self.assertIs(search_assets("0", "asset_id", self.path), False)

    # B4, line 16 F, line 23 T
    def test_b4_path_wrong_type(self):
        self.assertIs(search_assets("dell", "name", 404), False)

    # B5, line 23 F, line 26 F, line 35 except taken
    def test_b5_invalid_json(self):
        self.path.write_text("{assets", encoding="utf-8")
        self.assertIs(search_assets("dell", "name", self.path), False)

    # B6, line 38 T
    def test_b6_data_not_dict(self):
        self.write_json([LAPTOP])
        self.assertIs(search_assets("dell", "name", self.path), False)

    # B7, line 38 F, line 41 T
    def test_b7_assets_not_list(self):
        self.write_json({"assets": 5})
        self.assertIs(search_assets("dell", "name", self.path), False)

    # B8, line 17 F, line 26 T, line 41 F, line 46 enter loop and loop ends, line 47 T and F,
    #     line 51 T, line 53 T and F
    def test_b8_default_path_id_search(self):
        root = Path(self.temp.name)
        (root / "data").mkdir()
        (root / "data" / "assets.json").write_text(json.dumps({"assets": [
            "Laptop",       # not a dict, line 47 T
            LAPTOP,         # line 53 T
            DESK,           # line 53 F
        ]}), encoding="utf-8")
        with patch("src.search_assets.PROJECT_ROOT", root):
            self.assertEqual(search_assets("1", "asset_id"), [LAPTOP])

    # B9, line 51 F, line 55 T and F
    def test_b9_name_search(self):
        self.assertEqual(search_assets("desk", "name", self.path), [DESK])


if __name__ == "__main__":
    unittest.main()