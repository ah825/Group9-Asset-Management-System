# white box testing - branch testing
# tool: unittest, coverage.py (branch coverage)
# smallest set of tests that takes every branch in view_all_assets at least once
# line numbers are from src/view_all_assets.py, T = true branch, F = false branch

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


class TestViewAllAssetsBranch(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_json({"assets": [LAPTOP, DESK]})

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # B1, line 13 T
    def test_b1_unknown_field(self):
        self.assertIs(view_all_assets("price", False, self.path), False)

    # B2, line 13 F, line 16 T
    def test_b2_path_wrong_type(self):
        self.assertIs(view_all_assets("value", False, 404), False)

    # B3, line 16 F, line 19 F, line 28 except taken
    def test_b3_invalid_json(self):
        self.path.write_text("{assets", encoding="utf-8")
        self.assertIs(view_all_assets("value", False, self.path), False)

    # B4, line 31 T
    def test_b4_data_not_dict(self):
        self.write_json([LAPTOP])
        self.assertIs(view_all_assets("value", False, self.path), False)

    # B5, line 31 F, line 34 T
    def test_b5_assets_not_list(self):
        self.write_json({"assets": 5})
        self.assertIs(view_all_assets("value", False, self.path), False)

    # B6, line 19 T, line 34 F, line 40 enter loop and loop ends, line 41 T and F,
    #     line 45 T, line 46 T and F
    def test_b6_default_path_number_field(self):
        cheap = dict(LAPTOP, value="cheap")
        root = Path(self.temp.name)
        (root / "data").mkdir()
        (root / "data" / "assets.json").write_text(json.dumps({"assets": [
            "Laptop",       # line 41 T
            cheap,          # line 46 F
            LAPTOP,         # line 46 T
            DESK,           # line 46 T
        ]}), encoding="utf-8")
        with patch("src.view_all_assets.PROJECT_ROOT", root):
            self.assertEqual(view_all_assets("value", False), [DESK, LAPTOP, cheap])

    # B7, line 45 F, line 50 T and F (sorted by a text field, one name is blank)
    def test_b7_text_field(self):
        blank = dict(DESK, name="   ")
        self.write_json({"assets": [blank, LAPTOP]})
        self.assertEqual(view_all_assets("name", False, self.path), [LAPTOP, blank])


if __name__ == "__main__":
    unittest.main()