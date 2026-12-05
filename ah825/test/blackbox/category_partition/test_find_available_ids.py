# Black-box testing: Category Partition (spec: find_available_ids.txt)
# Tool: unittest

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.available_ids import find_available_ids


def assets_with_ids(*ids):
    return {"assets": [{"asset_id": asset_id, "name": "Laptop", "category": "Electronics",
                        "value": 100.0, "status": "Available", "location": "Office"} for asset_id in ids]}


class TestFindAvailableIdsCategoryPartition(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # TC1, File Path: Text path, ID Pattern: One gap (file is not changed)
    def test_one_gap(self):
        self.write_json(assets_with_ids(1, 2, 4))
        before = self.path.read_text(encoding="utf-8")
        self.assertEqual(find_available_ids(str(self.path)), [3])
        self.assertEqual(self.path.read_text(encoding="utf-8"), before)

    # TC2, File Path: Path object, ID Pattern: Several gaps
    def test_several_gaps(self):
        self.write_json(assets_with_ids(1, 2, 5, 7))
        self.assertEqual(find_available_ids(self.path), [3, 4, 6])

    # TC3, ID Pattern: No gaps
    def test_no_gaps(self):
        self.write_json(assets_with_ids(1, 2, 3))
        self.assertEqual(find_available_ids(self.path), [])

    # TC4, ID Pattern: Gap at the start
    def test_gap_at_start(self):
        self.write_json(assets_with_ids(3, 4))
        self.assertEqual(find_available_ids(self.path), [1, 2])

    # TC5, ID Pattern: Only one asset
    def test_only_one_asset(self):
        self.write_json(assets_with_ids(4))
        self.assertEqual(find_available_ids(self.path), [1, 2, 3])

    # TC6, ID Pattern: IDs out of order
    def test_ids_out_of_order(self):
        self.write_json(assets_with_ids(7, 1, 5, 2))
        self.assertEqual(find_available_ids(self.path), [3, 4, 6])

    # TC7, ID Pattern: Duplicate IDs [single]
    def test_duplicate_ids(self):
        self.write_json(assets_with_ids(2, 2, 5))
        self.assertEqual(find_available_ids(self.path), [1, 3, 4])

    # TC8, File Content: Empty assets list [single]
    def test_empty_assets_list(self):
        self.write_json({"assets": []})
        self.assertEqual(find_available_ids(self.path), [])

    # TC9, Asset Records: Record is not a dictionary [single]
    def test_record_not_dict_skipped(self):
        content = assets_with_ids(3)
        content["assets"].insert(0, "junk")
        self.write_json(content)
        self.assertEqual(find_available_ids(self.path), [1, 2])

    # TC10, Asset Records: Record has no asset_id [single]
    def test_record_no_asset_id_skipped(self):
        content = assets_with_ids(2)
        content["assets"].append({"name": "Chair"})
        self.write_json(content)
        self.assertEqual(find_available_ids(self.path), [1])

    # TC11, Asset Records: ID is not a whole number [single]
    def test_id_not_whole_number_skipped(self):
        self.write_json(assets_with_ids("6", 5.0, 3))
        self.assertEqual(find_available_ids(self.path), [1, 2])

    # TC12, Asset Records: ID is True or False [single]
    def test_id_boolean_skipped(self):
        self.write_json(assets_with_ids(True, 2))
        self.assertEqual(find_available_ids(self.path), [1])

    # TC13, Asset Records: ID is zero or negative [single]
    def test_id_zero_or_negative_skipped(self):
        self.write_json(assets_with_ids(0, -5, 2))
        self.assertEqual(find_available_ids(self.path), [1])

    # TC14, Asset Records: No valid IDs at all [single]
    def test_no_valid_ids(self):
        self.write_json({"assets": ["junk", {"asset_id": "1"}, {"asset_id": 0}]})
        self.assertEqual(find_available_ids(self.path), [])

    # TC15, File Path: None (default path, PROJECT_ROOT patched to temp folder)
    def test_default_path(self):
        data_folder = Path(self.temp.name) / "data"
        data_folder.mkdir()
        (data_folder / "assets.json").write_text(json.dumps(assets_with_ids(1, 3)), encoding="utf-8")
        with patch("src.available_ids.PROJECT_ROOT", Path(self.temp.name)):
            self.assertEqual(find_available_ids(), [2])

    # TC16, File Path: Wrong type [error]
    def test_wrong_path_type(self):
        self.assertIs(find_available_ids(123), False)

    # TC17, Storage File: Missing [error]
    def test_missing_file(self):
        self.assertIs(find_available_ids(Path(self.temp.name) / "missing.json"), False)

    # TC18, Storage File: Path is a directory [error]
    def test_path_is_directory(self):
        self.assertIs(find_available_ids(self.temp.name), False)

    # TC19, File Content: Invalid JSON [error]
    def test_invalid_json(self):
        self.path.write_text("{invalid json}", encoding="utf-8")
        self.assertIs(find_available_ids(self.path), False)

    # TC20, File Content: JSON is not an object [error]
    def test_json_not_object(self):
        self.write_json([{"asset_id": 1}])
        self.assertIs(find_available_ids(self.path), False)

    # TC21, File Content: Missing assets key [error]
    def test_missing_assets_key(self):
        self.write_json({"items": [{"asset_id": 1}]})
        self.assertIs(find_available_ids(self.path), False)

    # TC22, File Content: Assets is not a list [error]
    def test_assets_not_list(self):
        self.write_json({"assets": 5})
        self.assertIs(find_available_ids(self.path), False)


if __name__ == "__main__":
    unittest.main()