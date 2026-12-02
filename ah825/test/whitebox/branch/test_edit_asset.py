# White-box testing: Branch Testing
# Tool: unittest, coverage.py (branch coverage)
# Smallest set of tests that takes every branch in edit_asset at least once.
# Line numbers refer to src/edit_asset.py. T = True branch, F = False branch.

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.edit_asset import edit_asset


LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture",
        "value": 120.0, "status": "In use", "location": "Office"}
NEW_DESK = dict(DESK, name="Standing Desk")


class TestEditAssetBranch(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # B1: line 12 T
    def test_b1_invalid_asset(self):
        self.assertIs(edit_asset({"asset_id": 2}, self.path), False)

    # B2: line 12 F, line 15 T, line 26 enter loop, line 27 F then T (break),
    #     line 32 F, line 57 T
    def test_b2_default_path_edit_second_asset(self):
        data_folder = Path(self.temp.name) / "data"
        data_folder.mkdir()
        default_file = data_folder / "assets.json"
        default_file.write_text(json.dumps({"assets": [LAPTOP, DESK]}), encoding="utf-8")
        with patch("src.edit_asset.PROJECT_ROOT", Path(self.temp.name)):
            self.assertIs(edit_asset(NEW_DESK), True)
        self.assertEqual(json.loads(default_file.read_text())["assets"], [LAPTOP, NEW_DESK])

    # B3: line 15 F, line 26 exit loop without break, line 32 T
    def test_b3_custom_path_not_found(self):
        self.write_json({"assets": [LAPTOP]})
        self.assertIs(edit_asset(NEW_DESK, self.path), False)

    # B4: line 35 read except taken
    def test_b4_invalid_json(self):
        self.path.write_text("{invalid json}", encoding="utf-8")
        self.assertIs(edit_asset(NEW_DESK, self.path), False)

    # B5: line 53 write except taken, line 57 F (temp file was never created)
    def test_b5_temp_file_not_created(self):
        self.write_json({"assets": [DESK]})
        with patch("src.edit_asset.tempfile.NamedTemporaryFile", side_effect=OSError):
            self.assertIs(edit_asset(NEW_DESK, self.path), False)
        self.assertEqual(json.loads(self.path.read_text())["assets"], [DESK])

    # B6: line 60 cleanup except taken
    def test_b6_cleanup_fails(self):
        self.write_json({"assets": [DESK]})
        with patch("src.edit_asset.Path.unlink", side_effect=OSError):
            self.assertIs(edit_asset(NEW_DESK, self.path), True)


if __name__ == "__main__":
    unittest.main()