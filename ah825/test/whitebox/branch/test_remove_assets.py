# White-box testing: Branch Testing
# Tool: unittest, coverage.py (branch coverage)
# Smallest set of tests that takes every branch in remove_asset at least once.
# Line numbers refer to src/remove_asset.py. T = True branch, F = False branch.

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.remove_asset import remove_asset


LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture",
        "value": 120.0, "status": "In use", "location": "Office"}


class TestRemoveAssetBranch(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # B1: line 11 T
    def test_b1_invalid_id(self):
        self.assertIs(remove_asset("1", self.path), False)

    # B2: line 11 F, line 14 T, line 25 enter loop, line 26 F then T (break),
    #     line 31 F, line 56 T
    def test_b2_default_path_remove_second_asset(self):
        data_folder = Path(self.temp.name) / "data"
        data_folder.mkdir()
        default_file = data_folder / "assets.json"
        default_file.write_text(json.dumps({"assets": [LAPTOP, DESK]}), encoding="utf-8")
        with patch("src.remove_asset.PROJECT_ROOT", Path(self.temp.name)):
            self.assertIs(remove_asset(2), True)
        self.assertEqual(json.loads(default_file.read_text())["assets"], [LAPTOP])

    # B3: line 14 F, line 25 exit loop without break, line 31 T
    def test_b3_custom_path_not_found(self):
        self.write_json({"assets": [LAPTOP]})
        self.assertIs(remove_asset(2, self.path), False)

    # B4: line 34 read except taken
    def test_b4_invalid_json(self):
        self.path.write_text("{invalid json}", encoding="utf-8")
        self.assertIs(remove_asset(1, self.path), False)

    # B5: line 52 write except taken, line 56 F (temp file was never created)
    def test_b5_temp_file_not_created(self):
        self.write_json({"assets": [LAPTOP]})
        with patch("src.remove_asset.tempfile.NamedTemporaryFile", side_effect=OSError):
            self.assertIs(remove_asset(1, self.path), False)
        self.assertEqual(json.loads(self.path.read_text())["assets"], [LAPTOP])

    # B6: line 59 cleanup except taken
    def test_b6_cleanup_fails(self):
        self.write_json({"assets": [LAPTOP]})
        with patch("src.remove_asset.Path.unlink", side_effect=OSError):
            self.assertIs(remove_asset(1, self.path), True)


if __name__ == "__main__":
    unittest.main()