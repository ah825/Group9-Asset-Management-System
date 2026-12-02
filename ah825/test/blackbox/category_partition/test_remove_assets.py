# Black-box testing: Category Partition (spec: remove_asset.txt)
# Tool: unittest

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
PHONE = {"asset_id": 3, "name": "iPhone", "category": "Electronics",
         "value": 500.0, "status": "Available", "location": "Office"}


class TestRemoveAssetCategoryPartition(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    def read_assets(self):
        return json.loads(self.path.read_text(encoding="utf-8"))["assets"]

    # TC1, Asset Position: Only asset
    def test_remove_only_asset(self):
        self.write_json({"assets": [LAPTOP]})
        self.assertIs(remove_asset(1, self.path), True)
        self.assertEqual(self.read_assets(), [])

    # TC2, Asset Position: First of many
    def test_remove_first_asset(self):
        self.write_json({"assets": [LAPTOP, DESK, PHONE]})
        self.assertIs(remove_asset(1, self.path), True)
        self.assertEqual(self.read_assets(), [DESK, PHONE])

    # TC3, Asset Position: Not first
    def test_remove_not_first_asset(self):
        self.write_json({"assets": [LAPTOP, DESK, PHONE]})
        self.assertIs(remove_asset(3, self.path), True)
        self.assertEqual(self.read_assets(), [LAPTOP, DESK])

    # TC4, Asset ID: Zero or negative [error]
    def test_zero_or_negative_id(self):
        self.write_json({"assets": [LAPTOP]})
        self.assertIs(remove_asset(0, self.path), False)
        self.assertIs(remove_asset(-1, self.path), False)
        self.assertEqual(self.read_assets(), [LAPTOP])

    # TC5, Asset ID: Boolean [error]
    def test_boolean_id(self):
        self.write_json({"assets": [LAPTOP]})
        self.assertIs(remove_asset(True, self.path), False)
        self.assertEqual(self.read_assets(), [LAPTOP])

    # TC6, Asset ID: Not an integer [error]
    def test_id_not_integer(self):
        self.write_json({"assets": [LAPTOP]})
        self.assertIs(remove_asset("1", self.path), False)
        self.assertIs(remove_asset(1.0, self.path), False)
        self.assertIs(remove_asset(None, self.path), False)
        self.assertEqual(self.read_assets(), [LAPTOP])

    # TC7, Asset Exists: Not in file [error]
    def test_id_not_in_file(self):
        self.write_json({"assets": [LAPTOP, DESK]})
        self.assertIs(remove_asset(99, self.path), False)
        self.assertEqual(self.read_assets(), [LAPTOP, DESK])

    # TC8, Storage File: Missing [error]
    def test_missing_file(self):
        missing = Path(self.temp.name) / "missing.json"
        self.assertIs(remove_asset(1, missing), False)
        self.assertFalse(missing.exists())

    # TC9, Storage File: Path is a directory [error]
    def test_path_is_directory(self):
        self.assertIs(remove_asset(1, self.temp.name), False)

    # TC10, File Content: Invalid JSON [error]
    def test_invalid_json(self):
        self.path.write_text("{invalid json}", encoding="utf-8")
        self.assertIs(remove_asset(1, self.path), False)
        self.assertEqual(self.path.read_text(encoding="utf-8"), "{invalid json}")

    # TC11, File Content: JSON is not an object [error]
    def test_json_not_object(self):
        self.write_json([LAPTOP])
        self.assertIs(remove_asset(1, self.path), False)

    # TC12, File Content: Missing assets key [error]
    def test_missing_assets_key(self):
        self.write_json({"items": [LAPTOP]})
        self.assertIs(remove_asset(1, self.path), False)

    # TC13, File Content: Assets is not a list [error]
    def test_assets_not_list(self):
        self.write_json({"assets": 5})
        self.assertIs(remove_asset(1, self.path), False)

    # TC14, File Content: Record is not a dictionary [error]
    def test_record_not_dict(self):
        self.write_json({"assets": ["junk", LAPTOP]})
        self.assertIs(remove_asset(1, self.path), False)
        self.assertEqual(self.read_assets(), ["junk", LAPTOP])

    # TC15, File Content: Record has no asset_id [error]
    def test_record_no_asset_id(self):
        self.write_json({"assets": [{"name": "Chair"}, LAPTOP]})
        self.assertIs(remove_asset(1, self.path), False)

    # TC16, Write Operation: Filesystem error [error]
    def test_filesystem_error(self):
        self.write_json({"assets": [LAPTOP, DESK]})
        with patch("src.remove_asset.os.replace", side_effect=OSError):
            self.assertIs(remove_asset(1, self.path), False)
        self.assertEqual(self.read_assets(), [LAPTOP, DESK])
        self.assertEqual(list(Path(self.temp.name).iterdir()), [self.path])


if __name__ == "__main__":
    unittest.main()