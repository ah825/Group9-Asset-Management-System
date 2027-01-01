# white box testing - condition testing
# tool: unittest
# every condition in pick_assets is made True and False at least once
# each error type in the except is treated as its own condition

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.pick_assets import pick_assets

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture",
        "value": 120, "status": "In Use", "location": "Warehouse"}


class TestPickAssetsCondition(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_json({"assets": [LAPTOP, DESK]})

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # most tests ask for 5 so every allowed asset is picked, only the order is random
    def check(self, picked, expected):
        self.assertIsInstance(picked, list)
        self.assertCountEqual(picked, expected)

    # number checks

    # C1 type(count) is not int -> True
    def test_c1_count_not_int_true(self):
        self.assertIs(pick_assets("5", None, self.path), False)

    # C1 type(count) is not int -> True, True is a bool and not an int
    def test_c1_count_bool_true(self):
        self.assertIs(pick_assets(True, None, self.path), False)

    # C1 -> False, C2 count < 1 -> True
    def test_c2_count_zero_true(self):
        self.assertIs(pick_assets(0, None, self.path), False)

    # C1, C2 -> False with the smallest number allowed
    def test_c1_c2_count_one_false(self):
        self.write_json({"assets": [DESK]})
        self.check(pick_assets(1, None, self.path), [DESK])

    # location checks

    # C3 location is not None -> True, C4 not isinstance(location, str) -> True
    def test_c4_location_not_string_true(self):
        self.assertIs(pick_assets(5, 7, self.path), False)

    # C3 -> True, C4 -> False, C5 location.strip() == "" -> True
    def test_c5_location_blank_true(self):
        self.assertIs(pick_assets(5, "  ", self.path), False)

    # C3 -> True, C4, C5 -> False
    def test_c4_c5_valid_location_false(self):
        self.check(pick_assets(5, "Office", self.path), [LAPTOP])

    # C3 location is not None -> False
    def test_c3_location_not_given_false(self):
        self.check(pick_assets(5, None, self.path), [LAPTOP, DESK])

    # file path checks

    # C6 file_path is not None -> True, C7 not isinstance(file_path, (str, Path)) -> True
    def test_c7_path_wrong_type_true(self):
        self.assertIs(pick_assets(5, None, 3.5), False)

    # C6 -> True, C7 -> False with a str path, C8 file_path is None -> False
    def test_c7_c8_string_path_false(self):
        self.check(pick_assets(5, None, str(self.path)), [LAPTOP, DESK])

    # C6 file_path is not None -> False, C8 file_path is None -> True
    def test_c6_c8_default_path(self):
        data = Path(self.temp.name) / "data"
        data.mkdir()
        (data / "assets.json").write_text(json.dumps({"assets": [DESK]}), encoding="utf-8")
        with patch("src.pick_assets.PROJECT_ROOT", Path(self.temp.name)):
            self.check(pick_assets(5), [DESK])

    # reading the file

    # C9 OSError raised -> True (missing file)
    def test_c9_os_error_missing_true(self):
        self.assertIs(pick_assets(5, None, Path(self.temp.name) / "nope.json"), False)

    # C9 OSError raised -> True (path is a folder)
    def test_c9_os_error_folder_true(self):
        self.assertIs(pick_assets(5, None, self.temp.name), False)

    # C10 ValueError raised -> True (bad json)
    def test_c10_value_error_json_true(self):
        self.path.write_text("{bad json", encoding="utf-8")
        self.assertIs(pick_assets(5, None, self.path), False)

    # C10 ValueError raised -> True (not utf-8)
    def test_c10_value_error_not_utf8_true(self):
        self.path.write_bytes(b"\xff\xfe")
        self.assertIs(pick_assets(5, None, self.path), False)

    # C9, C10 -> False, C11 not isinstance(data, dict) -> True
    def test_c11_data_not_dict_true(self):
        self.write_json([LAPTOP, DESK])
        self.assertIs(pick_assets(5, None, self.path), False)

    # C11 -> False, C12 not isinstance(assets, list) -> True
    def test_c12_assets_not_list_true(self):
        self.write_json({"assets": {"1": LAPTOP}})
        self.assertIs(pick_assets(5, None, self.path), False)

    # checking each asset

    # C12 -> False, C13 not isinstance(asset, dict) -> True for the junk and False for the desk
    def test_c13_asset_not_dict_true(self):
        self.write_json({"assets": ["junk", DESK]})
        self.check(pick_assets(5, None, self.path), [DESK])

    # C14 isinstance(status, str) -> False for the missing status and the null status
    def test_c14_status_not_string_false(self):
        assets = [{"asset_id": 3}, dict(LAPTOP, status=None)]
        self.write_json({"assets": assets})
        self.check(pick_assets(5, None, self.path), assets)

    # C14 -> True, C15 "".join(status.split()).lower() == "retired" -> True for the laptop and False for the desk
    def test_c15_status_retired_true(self):
        self.write_json({"assets": [dict(LAPTOP, status=" RETired"), DESK]})
        self.check(pick_assets(5, None, self.path), [DESK])

    # C16 location is not None -> False so the location of the asset isnt checked
    def test_c16_no_location_false(self):
        assets = [dict(LAPTOP, location=5), DESK]
        self.write_json({"assets": assets})
        self.check(pick_assets(5, None, self.path), assets)

    # C16 -> True, C17 not isinstance(actual, str) -> True for the laptop and False for the desk
    def test_c17_asset_location_not_string_true(self):
        self.write_json({"assets": [dict(LAPTOP, location=5), DESK]})
        self.check(pick_assets(5, "Warehouse", self.path), [DESK])

    # C17 -> False, C18 "".join(actual.split()).lower() != "".join(location.split()).lower() -> True
    def test_c18_different_location_true(self):
        self.check(pick_assets(5, "Garage", self.path), [])

    # C17 -> False, C18 -> False for the desk, capitals and spaces are ignored
    def test_c18_same_location_false(self):
        self.check(pick_assets(5, " ware HOUSE", self.path), [DESK])


if __name__ == "__main__":
    unittest.main()