# white box testing - condition testing
# tool: unittest
# every condition in page_assets is made True and False at least once
# each error type in the except is treated as its own condition

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.page_assets import page_assets

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture",
        "value": 120, "status": "In Use", "location": "Warehouse"}
VAN = {"asset_id": 3, "name": "Van", "category": "Vehicles",
       "value": 9000, "status": "In Repair", "location": "Garage"}


class TestPageAssetsCondition(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_json({"assets": [LAPTOP, DESK, VAN]})

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # page checks

    # C1 type(page) is not int -> True
    def test_c1_page_not_int_true(self):
        self.assertIs(page_assets("1", 2, self.path), False)

    # C1 type(page) is not int -> True, True is a bool and not an int
    def test_c1_page_bool_true(self):
        self.assertIs(page_assets(True, 2, self.path), False)

    # C1 -> False, C2 page < 1 -> True
    def test_c2_page_zero_true(self):
        self.assertIs(page_assets(0, 2, self.path), False)

    # C1, C2 -> False with the smallest page allowed
    def test_c1_c2_page_one_false(self):
        self.assertEqual(page_assets(1, 2, self.path), ([LAPTOP, DESK], 2))

    # page size checks

    # C3 type(page_size) is not int -> True
    def test_c3_page_size_not_int_true(self):
        self.assertIs(page_assets(1, 2.0, self.path), False)

    # C3 type(page_size) is not int -> True, True is a bool and not an int
    def test_c3_page_size_bool_true(self):
        self.assertIs(page_assets(1, True, self.path), False)

    # C3 -> False, C4 page_size < 1 -> True
    def test_c4_page_size_zero_true(self):
        self.assertIs(page_assets(1, 0, self.path), False)

    # C3, C4 -> False with the smallest page size allowed
    def test_c3_c4_page_size_one_false(self):
        self.assertEqual(page_assets(2, 1, self.path), ([DESK], 3))

    # file path checks

    # C5 file_path is not None -> True, C6 not isinstance(file_path, (str, Path)) -> True
    def test_c6_path_wrong_type_true(self):
        self.assertIs(page_assets(1, 2, 3.5), False)

    # C5 -> True, C6 -> False with a str path, C7 file_path is None -> False
    def test_c6_c7_string_path_false(self):
        self.assertEqual(page_assets(2, 2, str(self.path)), ([VAN], 2))

    # C5 file_path is not None -> False, C7 file_path is None -> True
    def test_c5_c7_default_path(self):
        data = Path(self.temp.name) / "data"
        data.mkdir()
        (data / "assets.json").write_text(json.dumps({"assets": [DESK]}), encoding="utf-8")
        with patch("src.page_assets.PROJECT_ROOT", Path(self.temp.name)):
            self.assertEqual(page_assets(1, 2), ([DESK], 1))

    # reading the file

    # C8 OSError raised -> True (missing file)
    def test_c8_os_error_missing_true(self):
        self.assertIs(page_assets(1, 2, Path(self.temp.name) / "nope.json"), False)

    # C8 OSError raised -> True (path is a folder)
    def test_c8_os_error_folder_true(self):
        self.assertIs(page_assets(1, 2, self.temp.name), False)

    # C9 ValueError raised -> True (bad json)
    def test_c9_value_error_json_true(self):
        self.path.write_text("{bad json", encoding="utf-8")
        self.assertIs(page_assets(1, 2, self.path), False)

    # C9 ValueError raised -> True (not utf-8)
    def test_c9_value_error_not_utf8_true(self):
        self.path.write_bytes(b"\xff\xfe")
        self.assertIs(page_assets(1, 2, self.path), False)

    # C8, C9 -> False, C10 not isinstance(data, dict) -> True
    def test_c10_data_not_dict_true(self):
        self.write_json([LAPTOP, DESK])
        self.assertIs(page_assets(1, 2, self.path), False)

    # C10 -> False, C11 not isinstance(assets, list) -> True
    def test_c11_assets_not_list_true(self):
        self.write_json({"assets": {"1": LAPTOP}})
        self.assertIs(page_assets(1, 2, self.path), False)

    # making the pages

    # C11 -> False, C12 isinstance(asset, dict) -> False for the junk and True for the desk
    def test_c12_asset_not_dict_false(self):
        self.write_json({"assets": ["junk", DESK, None]})
        self.assertEqual(page_assets(1, 2, self.path), ([DESK], 1))

    # C13 not records -> True because the list is empty
    def test_c13_no_records_true(self):
        self.write_json({"assets": []})
        self.assertEqual(page_assets(1, 2, self.path), ([], 0))

    # C13 not records -> True because the only record was skipped by C12
    def test_c13_only_junk_true(self):
        self.write_json({"assets": ["junk"]})
        self.assertEqual(page_assets(1, 2, self.path), ([], 0))

    # C13 -> False, C14 page > pages -> True
    def test_c14_page_after_last_true(self):
        self.assertIsNone(page_assets(3, 2, self.path))

    # C13 -> False, C14 page > pages -> False on the last page
    def test_c14_last_page_false(self):
        self.assertEqual(page_assets(2, 2, self.path), ([VAN], 2))


if __name__ == "__main__":
    unittest.main()