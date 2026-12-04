import unittest
import json
import tempfile
from pathlib import Path
from unittest.mock import patch
from src.sort_assets import sort_assets_by_id


class TestSortAssetsByIdBlackbox(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)

        self.root = Path(self.temp_dir.name)
        self.path = self.root / "data" / "assets.json"
        self.path.parent.mkdir(parents=True)

    def write_data(self, data):
        with self.path.open("w", encoding="utf-8") as file:
            json.dump(data, file)

    def read_data(self):
        with self.path.open("r", encoding="utf-8") as file:
            return json.load(file)

    def check_sort(self, ids, expected_ids, default=False):
        assets = [
            {"asset_id": asset_id, "name": f"Asset {asset_id}"}
            for asset_id in ids
        ]

        self.write_data({"assets": assets})

        if default:
            with patch("src.sort_assets.PROJECT_ROOT", self.root):
                self.assertTrue(sort_assets_by_id())
        else:
            self.assertTrue(sort_assets_by_id(self.path))

        result = self.read_data()["assets"]

        self.assertEqual(
            [asset["asset_id"] for asset in result],
            expected_ids
        )

        # Verify that sorting preserves complete asset records.
        self.assertCountEqual(result, assets)

    #TC1, missing storage file
    def test_missing_file(self):
        self.assertFalse(sort_assets_by_id(self.path))
        self.assertFalse(self.path.exists())


    #TC2, invalid JSON
    def test_invalid_json(self):
        self.path.write_text("invalid json")
        self.assertFalse(sort_assets_by_id(self.path))
        self.assertEqual(self.path.read_text(), "invalid json")


    #TC3, file access error
    def test_file_access_error(self):
        self.write_data({"assets": []})

        with patch(
            "src.sort_assets.Path.open",
            side_effect=PermissionError
        ):
            self.assertFalse(sort_assets_by_id(self.path))


    #TC4, invalid root type
    def test_invalid_root_type(self):
        self.write_data([])
        self.assertFalse(sort_assets_by_id(self.path))


    #TC5, missing assets key
    def test_missing_assets_key(self):
        self.write_data({})
        self.assertFalse(sort_assets_by_id(self.path))


    #TC6, invalid assets type
    def test_invalid_assets_type(self):
        self.write_data({"assets": "invalid"})
        self.assertFalse(sort_assets_by_id(self.path))


    #TC7, empty inventory
    def test_empty_inventory(self):
        data = {"assets": []}
        self.write_data(data)

        self.assertTrue(sort_assets_by_id(self.path))
        self.assertEqual(self.read_data(), data)


    #TC8, asset is not a dictionary
    def test_not_a_dictionary(self):
        self.write_data({"assets": [100]})
        self.assertFalse(sort_assets_by_id(self.path))


    #TC9, missing asset ID
    def test_missing_asset_id(self):
        self.write_data({"assets": [{"name": "Laptop"}]})
        self.assertFalse(sort_assets_by_id(self.path))


    #TC10, invalid asset ID type
    def test_invalid_id_type(self):
        self.write_data({"assets": [{"asset_id": "1"}]})
        self.assertFalse(sort_assets_by_id(self.path))


    #TC11, zero asset ID
    def test_zero_id(self):
        self.write_data({"assets": [{"asset_id": 0}]})
        self.assertFalse(sort_assets_by_id(self.path))


    #TC12, negative asset ID
    def test_negative_id(self):
        self.write_data({"assets": [{"asset_id": -1}]})
        self.assertFalse(sort_assets_by_id(self.path))


    #TC13, duplicate asset IDs
    def test_duplicate_ids(self):
        data = {
            "assets": [
                {"asset_id": 1},
                {"asset_id": 1}
            ]
        }

        self.write_data(data)
        self.assertFalse(sort_assets_by_id(self.path))
        self.assertEqual(self.read_data(), data)


    #TC14, temporary file creation error
    def test_temporary_file_creation_error(self):
        data = {"assets": [{"asset_id": 1}]}
        self.write_data(data)

        with patch(
            "src.sort_assets.tempfile.NamedTemporaryFile",
            side_effect=OSError
        ):
            self.assertFalse(sort_assets_by_id(self.path))

        self.assertEqual(self.read_data(), data)


    #TC15, file replacement error
    def test_file_replacement_error(self):
        data = {
            "assets": [
                {"asset_id": 2},
                {"asset_id": 1}
            ]
        }

        self.write_data(data)

        with patch(
            "src.sort_assets.os.replace",
            side_effect=OSError
        ):
            self.assertFalse(sort_assets_by_id(self.path))

        self.assertEqual(self.read_data(), data)


    #TC16, temporary file cleanup error
    def test_temporary_file_cleanup_error(self):
        self.write_data({"assets": [{"asset_id": 1}]})

        with patch(
            "src.sort_assets.Path.unlink",
            side_effect=OSError
        ):
            self.assertTrue(sort_assets_by_id(self.path))

        self.assertEqual(
            self.read_data(),
            {"assets": [{"asset_id": 1}]}
        )


    #TC17, default path, single asset
    def test_default_single_asset(self):
        self.check_sort([1], [1], default=True)

    #TC18, default path, already sorted
    def test_default_already_sorted(self):
        self.check_sort([1, 2, 3], [1, 2, 3], default=True)

    #TC19, default path, unsorted
    def test_default_unsorted(self):
        self.check_sort([2, 1, 3], [1, 2, 3], default=True)

    #TC20, default path, reverse order
    def test_default_reverse_order(self):
        self.check_sort([3, 2, 1], [1, 2, 3], default=True)

    #TC21, custom path, single asset
    def test_custom_single_asset(self):
        self.check_sort([1], [1])

    #TC22, custom path, already sorted
    def test_custom_already_sorted(self):
        self.check_sort([1, 2, 3], [1, 2, 3])

    #TC23, custom path, unsorted
    def test_custom_unsorted(self):
        self.check_sort([2, 1, 3], [1, 2, 3])

    #TC24, custom path, reverse order
    def test_custom_reverse_order(self):
        self.check_sort([3, 2, 1], [1, 2, 3])