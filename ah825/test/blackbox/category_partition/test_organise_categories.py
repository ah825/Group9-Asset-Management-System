# Black-box testing: Category Partition (spec: organise_categories.txt)
# Tool: unittest

import json
import tempfile
import unittest
from pathlib import Path

from src.organise_categories import organise_categories


LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
PHONE = {"asset_id": 2, "name": "iPhone", "category": "Electronics",
         "value": 500.0, "status": "Available", "location": "Office"}
DESK = {"asset_id": 3, "name": "Desk", "category": "Office Equipment",
        "value": 120.0, "status": "In use", "location": "Office"}


class TestOrganiseCategoriesCategoryPartition(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    def write_text(self, content):
        self.path.write_text(content, encoding="utf-8")

    # TC1, Category Input: Exact match
    def test_exact_match(self):
        self.write_json({"assets": [LAPTOP, PHONE, DESK]})
        result = organise_categories("Electronics", self.path)
        self.assertEqual(result, [LAPTOP, PHONE])

    # TC2, Category Input: Different capitalisation
    def test_different_capitalisation(self):
        self.write_json({"assets": [LAPTOP, PHONE, DESK]})
        result = organise_categories("eLeCtRoNiCs", self.path)
        self.assertEqual(result, [LAPTOP, PHONE])

    # TC3, Category Input: Extra spaces
    def test_extra_spaces(self):
        self.write_json({"assets": [LAPTOP, PHONE, DESK]})
        result = organise_categories("  office   equipment ", self.path)
        self.assertEqual(result, [DESK])

    # TC4, Category Input: No matching category
    def test_no_matching_category(self):
        self.write_json({"assets": [LAPTOP, PHONE, DESK]})
        result = organise_categories("Furniture", self.path)
        self.assertEqual(result, [])

    # TC5, Category Input: Empty string [error]
    def test_empty_string(self):
        self.write_json({"assets": [LAPTOP]})
        result = organise_categories("", self.path)
        self.assertFalse(result)

    # TC6, Category Input: Whitespace only [error]
    def test_whitespace_only(self):
        self.write_json({"assets": [LAPTOP]})
        result = organise_categories("    ", self.path)
        self.assertFalse(result)

    # TC7, Category Input: Not a string [error]
    def test_not_a_string(self):
        self.write_json({"assets": [LAPTOP]})
        self.assertFalse(organise_categories(123, self.path))
        self.assertFalse(organise_categories(None, self.path))

    # TC8, Storage File: Missing [error]
    def test_missing_file(self):
        missing = Path(self.temp.name) / "does_not_exist.json"
        result = organise_categories("Electronics", missing)
        self.assertFalse(result)

    # TC9, Storage File: Path is a directory [error]
    def test_path_is_directory(self):
        result = organise_categories("Electronics", self.temp.name)
        self.assertFalse(result)

    # TC10, File Content: Empty assets list [single]
    def test_empty_assets_list(self):
        self.write_json({"assets": []})
        result = organise_categories("Electronics", self.path)
        self.assertEqual(result, [])

    # TC11, File Content: Invalid JSON [error]
    def test_invalid_json(self):
        self.write_text("{invalid json}")
        result = organise_categories("Electronics", self.path)
        self.assertFalse(result)

    # TC12, File Content: JSON is not an object [error]
    def test_json_not_object(self):
        self.write_json([LAPTOP, PHONE])
        result = organise_categories("Electronics", self.path)
        self.assertFalse(result)

    # TC13, File Content: Missing assets key [error]
    def test_missing_assets_key(self):
        self.write_json({"items": [LAPTOP]})
        result = organise_categories("Electronics", self.path)
        self.assertFalse(result)

    # TC14, File Content: Assets is not a list [error]
    def test_assets_not_list(self):
        self.write_json({"assets": "Dell Laptop"})
        result = organise_categories("Electronics", self.path)
        self.assertFalse(result)

    # TC15, Asset Records: Record is not a dictionary [single]
    def test_record_not_dict(self):
        self.write_json({"assets": ["junk", 42, LAPTOP]})
        result = organise_categories("Electronics", self.path)
        self.assertEqual(result, [LAPTOP])

    # TC16, Asset Records: Record has no category [single]
    def test_record_no_category(self):
        no_category = {"asset_id": 4, "name": "Chair"}
        self.write_json({"assets": [no_category, LAPTOP]})
        result = organise_categories("Electronics", self.path)
        self.assertEqual(result, [LAPTOP])

    # TC17, Asset Records: Record category is not a string [single]
    def test_record_category_not_string(self):
        bad_category = {"asset_id": 5, "name": "Chair", "category": 99}
        self.write_json({"assets": [bad_category, LAPTOP]})
        result = organise_categories("Electronics", self.path)
        self.assertEqual(result, [LAPTOP])

    # TC18, Storage File: Path is not text [error]
    def test_path_not_text(self):
        self.assertFalse(organise_categories("Electronics", {"assets.json"}))
        self.assertFalse(organise_categories("Electronics", 42))

if __name__ == "__main__":
    unittest.main()