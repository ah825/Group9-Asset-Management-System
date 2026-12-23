# Black-box testing: Category Partition (spec: find_unrecognised_statuses.txt)
# Tool: unittest
# Expected result is given by each test's assert. Actual result: all tests passed.

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.unrecognised_statuses import find_unrecognised_statuses


def make_asset(asset_id, status):
    return {"asset_id": asset_id, "name": "Laptop", "category": "Electronics",
            "value": 100.0, "status": status, "location": "Office"}


class TestFindUnrecognisedStatusesCategoryPartition(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # TC1, File Path: Text path, Statuses: One unrecognised, Kind: Misspelt status (file is not changed)
    def test_one_misspelt(self):
        misspelt = make_asset(2, "Availible")
        self.write_json({"assets": [make_asset(1, "Available"), misspelt]})
        before = self.path.read_text(encoding="utf-8")
        self.assertEqual(find_unrecognised_statuses(str(self.path)), [misspelt])
        self.assertEqual(self.path.read_text(encoding="utf-8"), before)

    # TC2, File Path: Path object, Statuses: Several unrecognised, Kind: Unknown word
    def test_several_unknown_words(self):
        busy, lost = make_asset(2, "busy"), make_asset(4, "Lost")
        self.write_json({"assets": [make_asset(1, "In Use"), busy, make_asset(3, "Retired"), lost]})
        self.assertEqual(find_unrecognised_statuses(self.path), [busy, lost])

    # TC3, Statuses: All standard, Format: Exact standard form
    def test_all_standard(self):
        self.write_json({"assets": [make_asset(1, "Available"), make_asset(2, "In Use"),
                                    make_asset(3, "In Repair"), make_asset(4, "Retired")]})
        self.assertEqual(find_unrecognised_statuses(self.path), [])

    # TC4, Format: Different capitals (still recognised)
    def test_different_capitals(self):
        self.write_json({"assets": [make_asset(1, "IN REPAIR"), make_asset(2, "retired")]})
        self.assertEqual(find_unrecognised_statuses(self.path), [])

    # TC5, Format: Different spaces (still recognised)
    def test_different_spaces(self):
        self.write_json({"assets": [make_asset(1, " in  use "), make_asset(2, "Avail able")]})
        self.assertEqual(find_unrecognised_statuses(self.path), [])

    # TC6, Statuses: All unrecognised [single]
    def test_all_unrecognised(self):
        assets = [make_asset(1, "busy"), make_asset(2, "broken"), make_asset(3, "gone")]
        self.write_json({"assets": assets})
        self.assertEqual(find_unrecognised_statuses(self.path), assets)

    # TC7, Kind: Blank text [single] (text that needs fixing, so it is returned)
    def test_blank_status(self):
        blank = make_asset(1, "   ")
        self.write_json({"assets": [blank]})
        self.assertEqual(find_unrecognised_statuses(self.path), [blank])

    # TC8, File Content: Empty assets list [single]
    def test_empty_assets_list(self):
        self.write_json({"assets": []})
        self.assertEqual(find_unrecognised_statuses(self.path), [])

    # TC9, Asset Records: Record is not a dictionary [single]
    def test_record_not_dict_skipped(self):
        busy = make_asset(1, "busy")
        self.write_json({"assets": ["junk", busy]})
        self.assertEqual(find_unrecognised_statuses(self.path), [busy])

    # TC10, Asset Records: Record has no status [single]
    def test_record_no_status_skipped(self):
        self.write_json({"assets": [{"asset_id": 1, "name": "Laptop"}]})
        self.assertEqual(find_unrecognised_statuses(self.path), [])

    # TC11, Asset Records: Status is not text [single]
    def test_status_not_text_skipped(self):
        self.write_json({"assets": [make_asset(1, 5), make_asset(2, None)]})
        self.assertEqual(find_unrecognised_statuses(self.path), [])

    # TC12, File Path: None (default path, PROJECT_ROOT patched to temp folder)
    def test_default_path(self):
        busy = make_asset(2, "busy")
        data_folder = Path(self.temp.name) / "data"
        data_folder.mkdir()
        (data_folder / "assets.json").write_text(json.dumps({"assets": [make_asset(1, "In Use"), busy]}), encoding="utf-8")
        with patch("src.unrecognised_statuses.PROJECT_ROOT", Path(self.temp.name)):
            self.assertEqual(find_unrecognised_statuses(), [busy])

    # TC13, File Path: Wrong type [error]
    def test_wrong_path_type(self):
        self.assertIs(find_unrecognised_statuses(123), False)

    # TC14, Storage File: Missing [error]
    def test_missing_file(self):
        self.assertIs(find_unrecognised_statuses(Path(self.temp.name) / "missing.json"), False)

    # TC15, Storage File: Path is a directory [error]
    def test_path_is_directory(self):
        self.assertIs(find_unrecognised_statuses(self.temp.name), False)

    # TC16, File Content: Invalid JSON [error]
    def test_invalid_json(self):
        self.path.write_text("{invalid json}", encoding="utf-8")
        self.assertIs(find_unrecognised_statuses(self.path), False)

    # TC17, File Content: JSON is not an object [error]
    def test_json_not_object(self):
        self.write_json([make_asset(1, "busy")])
        self.assertIs(find_unrecognised_statuses(self.path), False)

    # TC18, File Content: Missing assets key [error]
    def test_missing_assets_key(self):
        self.write_json({"items": [make_asset(1, "busy")]})
        self.assertIs(find_unrecognised_statuses(self.path), False)

    # TC19, File Content: Assets is not a list [error]
    def test_assets_not_list(self):
        self.write_json({"assets": 5})
        self.assertIs(find_unrecognised_statuses(self.path), False)


if __name__ == "__main__":
    unittest.main()