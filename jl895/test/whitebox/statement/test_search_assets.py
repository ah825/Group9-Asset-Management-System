# white box testing - statement testing
# tool: unittest, coverage.py (statement coverage)
# smallest set of tests that runs every statement in search_assets at least once
# line numbers are from src/search_assets.py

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


class TestSearchAssetsStatement(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_json({"assets": [LAPTOP, DESK]})

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # S1, covers lines 10-11 (unknown search field)
    def test_s1_unknown_field(self):
        self.assertIs(search_assets("dell", "price", self.path), False)

    # S2, covers lines 12-13 (search is blank)
    def test_s2_blank_query(self):
        self.assertIs(search_assets("  ", "name", self.path), False)

    # S3, covers lines 16-18 (asset id isnt a positive whole number)
    def test_s3_bad_id(self):
        self.assertIs(search_assets("0", "asset_id", self.path), False)

    # S4, covers lines 21 (name tidied), 23-24 (file path is the wrong type)
    def test_s4_path_wrong_type(self):
        self.assertIs(search_assets("dell", "name", 404), False)

    # S5, covers lines 26, 29, 32-36 (file isnt valid json)
    def test_s5_invalid_json(self):
        self.path.write_text("{assets", encoding="utf-8")
        self.assertIs(search_assets("dell", "name", self.path), False)

    # S6, covers lines 38-39 (file data isnt a dict)
    def test_s6_data_not_dict(self):
        self.write_json([LAPTOP])
        self.assertIs(search_assets("dell", "name", self.path), False)

    # S7, covers lines 40-42 (assets isnt a list)
    def test_s7_assets_not_list(self):
        self.write_json({"assets": 5})
        self.assertIs(search_assets("dell", "name", self.path), False)

    # S8, covers lines 19, 27, 44-54, 58 (default path, search by asset id)
    def test_s8_default_path_id_search(self):
        root = Path(self.temp.name)
        (root / "data").mkdir()
        (root / "data" / "assets.json").write_text(json.dumps({"assets": [
            "Laptop",       # not a dict, line 48
            LAPTOP,         # matches, line 54
            DESK,
        ]}), encoding="utf-8")
        with patch("src.search_assets.PROJECT_ROOT", root):
            self.assertEqual(search_assets("1", "asset_id"), [LAPTOP])

    # S9, covers lines 55-56 (search by name finds an asset)
    def test_s9_name_search(self):
        self.assertEqual(search_assets("desk", "name", self.path), [DESK])


if __name__ == "__main__":
    unittest.main()