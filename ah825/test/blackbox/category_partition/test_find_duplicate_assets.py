# Black-box testing: Category Partition (spec: find_duplicate_assets.txt)
# Tool: unittest

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.find_duplicates import find_duplicate_assets


def make_asset(asset_id, name, category="Electronics", location="Office"):
    return {"asset_id": asset_id, "name": name, "category": category,
            "value": 100.0, "status": "Available", "location": location}


LAPTOP = make_asset(1, "Dell Laptop")
LAPTOP_COPY = make_asset(2, "Dell Laptop")
DESK = make_asset(3, "Desk", "Furniture")


class TestFindDuplicateAssetsCategoryPartition(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # TC1, File Path: Text path, Duplicates: One pair, Matching: Exact same text (file is not changed)
    def test_one_pair_exact(self):
        self.write_json({"assets": [LAPTOP, DESK, LAPTOP_COPY]})
        before = self.path.read_text(encoding="utf-8")
        self.assertEqual(find_duplicate_assets(str(self.path)), [[LAPTOP, LAPTOP_COPY]])
        self.assertEqual(self.path.read_text(encoding="utf-8"), before)

    # TC2, File Path: Path object, Matching: Different capitals
    def test_one_pair_different_capitals(self):
        copy = make_asset(2, "DELL LAPTOP", "electronics", "OFFICE")
        self.write_json({"assets": [LAPTOP, copy]})
        self.assertEqual(find_duplicate_assets(self.path), [[LAPTOP, copy]])

    # TC3, Matching: Different spaces
    def test_one_pair_different_spaces(self):
        copy = make_asset(2, "  Dell   Laptop ", " Electronics", "Office\t")
        self.write_json({"assets": [LAPTOP, copy]})
        self.assertEqual(find_duplicate_assets(self.path), [[LAPTOP, copy]])

    # TC4, Duplicates: Group of three or more
    def test_group_of_three(self):
        third = make_asset(4, "dell laptop")
        self.write_json({"assets": [LAPTOP, DESK, LAPTOP_COPY, third]})
        self.assertEqual(find_duplicate_assets(self.path), [[LAPTOP, LAPTOP_COPY, third]])

    # TC5, Duplicates: Several groups [single]
    def test_several_groups(self):
        desk_copy = make_asset(4, "Desk", "Furniture")
        self.write_json({"assets": [DESK, LAPTOP, desk_copy, LAPTOP_COPY]})
        self.assertEqual(find_duplicate_assets(self.path), [[DESK, desk_copy], [LAPTOP, LAPTOP_COPY]])

    # TC6, Duplicates: No duplicates
    def test_no_duplicates(self):
        self.write_json({"assets": [LAPTOP, DESK]})
        self.assertEqual(find_duplicate_assets(self.path), [])

    # TC7, Matching: Same name and category, different location
    def test_different_location_not_duplicate(self):
        self.write_json({"assets": [LAPTOP, make_asset(2, "Dell Laptop", "Electronics", "Lab")]})
        self.assertEqual(find_duplicate_assets(self.path), [])

    # TC8, Matching: Same name, different category
    def test_different_category_not_duplicate(self):
        self.write_json({"assets": [LAPTOP, make_asset(2, "Dell Laptop", "Office Equipment")]})
        self.assertEqual(find_duplicate_assets(self.path), [])

    # TC9, File Content: Empty assets list [single]
    def test_empty_assets_list(self):
        self.write_json({"assets": []})
        self.assertEqual(find_duplicate_assets(self.path), [])

    # TC10, Asset Records: Record is not a dictionary [single]
    def test_record_not_dict_skipped(self):
        self.write_json({"assets": ["junk", LAPTOP, 5, LAPTOP_COPY]})
        self.assertEqual(find_duplicate_assets(self.path), [[LAPTOP, LAPTOP_COPY]])

    # TC11, Asset Records: Record is missing a field [single]
    def test_record_missing_field_skipped(self):
        no_location = {"asset_id": 5, "name": "Dell Laptop", "category": "Electronics"}
        self.write_json({"assets": [LAPTOP, no_location]})
        self.assertEqual(find_duplicate_assets(self.path), [])

    # TC12, Asset Records: Field is not text [single]
    def test_field_not_text_skipped(self):
        self.write_json({"assets": [LAPTOP, make_asset(5, "Dell Laptop", 7)]})
        self.assertEqual(find_duplicate_assets(self.path), [])

    # TC13, Asset Records: Field is blank [single]
    def test_field_blank_skipped(self):
        blank_one = make_asset(5, "   ", "Electronics")
        blank_two = make_asset(6, "", "Electronics")
        self.write_json({"assets": [blank_one, blank_two]})
        self.assertEqual(find_duplicate_assets(self.path), [])

    # TC14, File Path: None (default path, PROJECT_ROOT patched to temp folder)
    def test_default_path(self):
        data_folder = Path(self.temp.name) / "data"
        data_folder.mkdir()
        (data_folder / "assets.json").write_text(json.dumps({"assets": [LAPTOP, LAPTOP_COPY]}), encoding="utf-8")
        with patch("src.find_duplicates.PROJECT_ROOT", Path(self.temp.name)):
            self.assertEqual(find_duplicate_assets(), [[LAPTOP, LAPTOP_COPY]])

    # TC15, File Path: Wrong type [error]
    def test_wrong_path_type(self):
        self.assertIs(find_duplicate_assets(123), False)

    # TC16, Storage File: Missing [error]
    def test_missing_file(self):
        self.assertIs(find_duplicate_assets(Path(self.temp.name) / "missing.json"), False)

    # TC17, Storage File: Path is a directory [error]
    def test_path_is_directory(self):
        self.assertIs(find_duplicate_assets(self.temp.name), False)

    # TC18, File Content: Invalid JSON [error]
    def test_invalid_json(self):
        self.path.write_text("{invalid json}", encoding="utf-8")
        self.assertIs(find_duplicate_assets(self.path), False)

    # TC19, File Content: JSON is not an object [error]
    def test_json_not_object(self):
        self.write_json([LAPTOP, LAPTOP_COPY])
        self.assertIs(find_duplicate_assets(self.path), False)

    # TC20, File Content: Missing assets key [error]
    def test_missing_assets_key(self):
        self.write_json({"items": [LAPTOP, LAPTOP_COPY]})
        self.assertIs(find_duplicate_assets(self.path), False)

    # TC21, File Content: Assets is not a list [error]
    def test_assets_not_list(self):
        self.write_json({"assets": 5})
        self.assertIs(find_duplicate_assets(self.path), False)


if __name__ == "__main__":
    unittest.main()