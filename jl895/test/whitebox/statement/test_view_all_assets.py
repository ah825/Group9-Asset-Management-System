# white box testing - statement testing
# tool: unittest, coverage.py (statement coverage)
# smallest set of tests that runs every statement in view_all_assets at least once
# line numbers are from src/view_all_assets.py

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.view_all_assets import view_all_assets

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture",
        "value": 120.0, "status": "In Use", "location": "Office"}


class TestViewAllAssetsStatement(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_json({"assets": [LAPTOP, DESK]})

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # S1, covers lines 13-14 (unknown sort field)
    def test_s1_unknown_field(self):
        self.assertIs(view_all_assets("price", False, self.path), False)

    # S2, covers lines 16-17 (file path is the wrong type)
    def test_s2_path_wrong_type(self):
        self.assertIs(view_all_assets("value", False, 404), False)

    # S3, covers lines 22, 28-29 (file isnt valid json)
    def test_s3_invalid_json(self):
        self.path.write_text("{assets", encoding="utf-8")
        self.assertIs(view_all_assets("value", False, self.path), False)

    # S4, covers lines 31-32 (file data isnt a dict)
    def test_s4_data_not_dict(self):
        self.write_json([LAPTOP])
        self.assertIs(view_all_assets("value", False, self.path), False)

    # S5, covers lines 33-35 (assets isnt a list)
    def test_s5_assets_not_list(self):
        self.write_json({"assets": 5})
        self.assertIs(view_all_assets("value", False, self.path), False)

    # S6, covers lines 20, 37-49, 55-58 (default path, sorted by a number field)
    def test_s6_default_path_number_field(self):
        cheap = dict(LAPTOP, value="cheap")
        root = Path(self.temp.name)
        (root / "data").mkdir()
        (root / "data" / "assets.json").write_text(json.dumps({"assets": [
            "Laptop",       # not a dict, line 42
            cheap,          # value not a number, line 49
            LAPTOP,         # line 47
            DESK,           # line 47
        ]}), encoding="utf-8")
        with patch("src.view_all_assets.PROJECT_ROOT", root):
            self.assertEqual(view_all_assets("value", False), [DESK, LAPTOP, cheap])

    # S7, covers lines 50-53 (sorted by a text field, one name is blank)
    def test_s7_text_field(self):
        blank = dict(DESK, name="   ")
        self.write_json({"assets": [blank, LAPTOP]})
        self.assertEqual(view_all_assets("name", False, self.path), [LAPTOP, blank])


if __name__ == "__main__":
    unittest.main()