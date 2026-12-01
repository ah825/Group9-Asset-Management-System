# White-box testing: Statement Testing
# Tool: unittest, coverage.py (statement coverage)
# Smallest set of tests that runs every statement in edit_asset at least once.
# Line numbers refer to src/storage.py.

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


class TestEditAssetStatement(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # S1: covers lines 201-203 (invalid asset returns False)
    def test_s1_invalid_asset(self):
        self.assertIs(edit_asset(dict(DESK, value=-1), self.path), False)

    # S2: covers lines 205-206, 210-219, 228-241, 247-249 (default path, asset edited and saved)
    def test_s2_default_path_edit_saved(self):
        data_folder = Path(self.temp.name) / "data"
        data_folder.mkdir()
        default_file = data_folder / "assets.json"
        default_file.write_text(json.dumps({"assets": [LAPTOP, DESK]}), encoding="utf-8")
        with patch("src.storage.PROJECT_ROOT", Path(self.temp.name)):
            self.assertIs(edit_asset(NEW_DESK), True)
        self.assertEqual(json.loads(default_file.read_text())["assets"], [LAPTOP, NEW_DESK])

    # S3: covers lines 208, 222-223 (custom path, ID not found)
    def test_s3_custom_path_not_found(self):
        self.write_json({"assets": [LAPTOP]})
        self.assertIs(edit_asset(NEW_DESK, self.path), False)

    # S4: covers lines 225-226 (invalid JSON caught by the read except)
    def test_s4_invalid_json(self):
        self.path.write_text("{invalid json}", encoding="utf-8")
        self.assertIs(edit_asset(NEW_DESK, self.path), False)

    # S5: covers lines 243-244 (os.replace fails, caught by the write except)
    def test_s5_write_fails(self):
        self.write_json({"assets": [DESK]})
        with patch("src.storage.os.replace", side_effect=OSError):
            self.assertIs(edit_asset(NEW_DESK, self.path), False)

    # S6: covers lines 250-251 (deleting the temp file fails, error ignored)
    def test_s6_cleanup_fails(self):
        self.write_json({"assets": [DESK]})
        with patch("src.storage.Path.unlink", side_effect=OSError):
            self.assertIs(edit_asset(NEW_DESK, self.path), True)


if __name__ == "__main__":
    unittest.main()