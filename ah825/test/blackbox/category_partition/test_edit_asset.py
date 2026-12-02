# Black-box testing: Category Partition (spec: edit_asset.txt)
# Tool: unittest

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
PHONE = {"asset_id": 3, "name": "iPhone", "category": "Electronics",
         "value": 500.0, "status": "Available", "location": "Office"}


class TestEditAssetCategoryPartition(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    def read_assets(self):
        return json.loads(self.path.read_text(encoding="utf-8"))["assets"]

    def edited(self, original, **changes):
        asset = dict(original)
        asset.update(changes)
        return asset

    # TC1, Asset Input: Valid asset, Asset Position: First
    def test_edit_first_asset(self):
        self.write_json({"assets": [LAPTOP, DESK, PHONE]})
        new_laptop = self.edited(LAPTOP, name="Acer Laptop")
        self.assertIs(edit_asset(new_laptop, self.path), True)
        self.assertEqual(self.read_assets(), [new_laptop, DESK, PHONE])

    # TC2, Asset Input: Valid asset, Asset Position: Not first
    def test_edit_not_first_asset(self):
        self.write_json({"assets": [LAPTOP, DESK, PHONE]})
        new_phone = self.edited(PHONE, value=450.0, status="Repair")
        self.assertIs(edit_asset(new_phone, self.path), True)
        self.assertEqual(self.read_assets(), [LAPTOP, DESK, new_phone])

    # TC3, Asset Input: Not a dictionary [error]
    def test_asset_not_dict(self):
        self.write_json({"assets": [LAPTOP]})
        self.assertIs(edit_asset("Dell Laptop", self.path), False)
        self.assertEqual(self.read_assets(), [LAPTOP])

    # TC4, Asset Input: Missing required fields [error]
    def test_missing_required_fields(self):
        self.write_json({"assets": [LAPTOP]})
        self.assertIs(edit_asset({"asset_id": 1, "name": "Acer Laptop"}, self.path), False)
        self.assertEqual(self.read_assets(), [LAPTOP])

    # TC5, Asset Input: Invalid field value [error]
    def test_invalid_field_value(self):
        self.write_json({"assets": [LAPTOP]})
        self.assertIs(edit_asset(self.edited(LAPTOP, value=-10), self.path), False)
        self.assertIs(edit_asset(self.edited(LAPTOP, name="   "), self.path), False)
        self.assertEqual(self.read_assets(), [LAPTOP])

    # TC6, Asset ID: Not in file [error]
    def test_asset_id_not_found(self):
        self.write_json({"assets": [LAPTOP, DESK]})
        self.assertIs(edit_asset(self.edited(LAPTOP, asset_id=99), self.path), False)
        self.assertEqual(self.read_assets(), [LAPTOP, DESK])

    # TC7, Storage File: Missing [error]
    def test_missing_file(self):
        missing = Path(self.temp.name) / "missing.json"
        self.assertIs(edit_asset(LAPTOP, missing), False)
        self.assertFalse(missing.exists())

    # TC8, Storage File: Path is a directory [error]
    def test_path_is_directory(self):
        self.assertIs(edit_asset(LAPTOP, self.temp.name), False)

    # TC9, File Content: Invalid JSON [error]
    def test_invalid_json(self):
        self.path.write_text("{invalid json}", encoding="utf-8")
        self.assertIs(edit_asset(LAPTOP, self.path), False)
        self.assertEqual(self.path.read_text(encoding="utf-8"), "{invalid json}")

    # TC10, File Content: JSON is not an object [error]
    def test_json_not_object(self):
        self.write_json([LAPTOP])
        self.assertIs(edit_asset(LAPTOP, self.path), False)

    # TC11, File Content: Missing assets key [error]
    def test_missing_assets_key(self):
        self.write_json({"items": [LAPTOP]})
        self.assertIs(edit_asset(LAPTOP, self.path), False)

    # TC12, File Content: Assets is not a list [error]
    def test_assets_not_list(self):
        self.write_json({"assets": 5})
        self.assertIs(edit_asset(LAPTOP, self.path), False)

    # TC13, File Content: Record is not a dictionary [error]
    def test_record_not_dict(self):
        self.write_json({"assets": ["junk", LAPTOP]})
        self.assertIs(edit_asset(LAPTOP, self.path), False)
        self.assertEqual(self.read_assets(), ["junk", LAPTOP])

    # TC14, File Content: Record has no asset_id [error]
    def test_record_no_asset_id(self):
        self.write_json({"assets": [{"name": "Chair"}, LAPTOP]})
        self.assertIs(edit_asset(LAPTOP, self.path), False)

    # TC15, Write Operation: Filesystem error [error]
    def test_filesystem_error(self):
        self.write_json({"assets": [LAPTOP]})
        with patch("src.edit_asset.os.replace", side_effect=OSError):
            self.assertIs(edit_asset(self.edited(LAPTOP, name="Acer Laptop"), self.path), False)
        self.assertEqual(self.read_assets(), [LAPTOP])
        self.assertEqual(list(Path(self.temp.name).iterdir()), [self.path])


if __name__ == "__main__":
    unittest.main()