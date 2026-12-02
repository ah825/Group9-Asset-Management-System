# White-box testing: Statement Testing
# Tool: unittest, coverage.py (statement coverage)
# Smallest set of tests that runs every statement in remove_asset at least once.
# Line numbers refer to src/remove_asset.py.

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


class TestRemoveAssetStatement(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # S1: covers lines 11-12 (invalid ID returns False)
    def test_s1_invalid_id(self):
        self.assertIs(remove_asset(0, self.path), False)

    # S2: covers lines 14-15, 21-28, 37-50, 56-58 (default path, asset removed and saved)
    def test_s2_default_path_removed(self):
        data_folder = Path(self.temp.name) / "data"
        data_folder.mkdir()
        default_file = data_folder / "assets.json"
        default_file.write_text(json.dumps({"assets": [LAPTOP, DESK]}), encoding="utf-8")
        with patch("src.remove_asset.PROJECT_ROOT", Path(self.temp.name)):
            self.assertIs(remove_asset(2), True)
        self.assertEqual(json.loads(default_file.read_text())["assets"], [LAPTOP])

    # S3: covers lines 17, 31-32 (custom path, ID not found)
    def test_s3_custom_path_not_found(self):
        self.write_json({"assets": [LAPTOP]})
        self.assertIs(remove_asset(2, self.path), False)

    # S4: covers lines 34-35 (invalid JSON caught by the read except)
    def test_s4_invalid_json(self):
        self.path.write_text("{invalid json}", encoding="utf-8")
        self.assertIs(remove_asset(1, self.path), False)

    # S5: covers lines 52-53 (os.replace fails, caught by the write except)
    def test_s5_write_fails(self):
        self.write_json({"assets": [LAPTOP]})
        with patch("src.remove_asset.os.replace", side_effect=OSError):
            self.assertIs(remove_asset(1, self.path), False)

    # S6: covers lines 59-60 (deleting the temp file fails, error ignored)
    def test_s6_cleanup_fails(self):
        self.write_json({"assets": [LAPTOP]})
        with patch("src.remove_asset.Path.unlink", side_effect=OSError):
            self.assertIs(remove_asset(1, self.path), True)


if __name__ == "__main__":
    unittest.main()