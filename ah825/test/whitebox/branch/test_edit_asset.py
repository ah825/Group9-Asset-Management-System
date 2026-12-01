# White-box testing: Branch Testing
# Tool: unittest, coverage.py (branch coverage)
# Smallest set of tests that takes every branch in edit_asset at least once.
# Line numbers refer to src/storage.py. T = True branch, F = False branch.

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.storage import edit_asset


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

    # B1: line 202 T
    def test_b1_invalid_asset(self):
        self.assertIs(edit_asset({"asset_id": 2}, self.path), False)

    # B2: line 202 F, line 205 T, line 216 enter loop, line 217 F then T (break),
    #     line 222 F, line 247 T
    def test_b2_default_path_edit_second_asset(self):
        data_folder = Path(self.temp.name) / "data"
        data_folder.mkdir()
        default_file = data_folder / "assets.json"
        default_file.write_text(json.dumps({"assets": [LAPTOP, DESK]}), encoding="utf-8")
        with patch("src.storage.PROJECT_ROOT", Path(self.temp.name)):
            self.assertIs(edit_asset(NEW_DESK), True)
        self.assertEqual(json.loads(default_file.read_text())["assets"], [LAPTOP, NEW_DESK])

    # B3: line 205 F, line 216 exit loop without break, line 222 T
    def test_b3_custom_path_not_found(self):
        self.write_json({"assets": [LAPTOP]})
        self.assertIs(edit_asset(NEW_DESK, self.path), False)

    # B4: line 225 read except taken
    def test_b4_invalid_json(self):
        self.path.write_text("{invalid json}", encoding="utf-8")
        self.assertIs(edit_asset(NEW_DESK, self.path), False)

    # B5: line 243 write except taken, line 247 F (temp file was never created)
    def test_b5_temp_file_not_created(self):
        self.write_json({"assets": [DESK]})
        with patch("src.storage.tempfile.NamedTemporaryFile", side_effect=OSError):
            self.assertIs(edit_asset(NEW_DESK, self.path), False)
        self.assertEqual(json.loads(self.path.read_text())["assets"], [DESK])

    # B6: line 250 cleanup except taken
    def test_b6_cleanup_fails(self):
        self.write_json({"assets": [DESK]})
        with patch("src.storage.Path.unlink", side_effect=OSError):
            self.assertIs(edit_asset(NEW_DESK, self.path), True)


if __name__ == "__main__":
    unittest.main()