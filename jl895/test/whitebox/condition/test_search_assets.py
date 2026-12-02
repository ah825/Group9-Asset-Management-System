# white box testing - condition testing
# tool: unittest
# every condition in search_assets is made True and False at least once
# each error type in the except is treated as its own condition

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.search_assets import search_assets

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture",
        "value": 120, "status": "In Use", "location": "Office"}


class TestSearchAssetsCondition(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_json({"assets": [LAPTOP, DESK]})

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # search options

    # C1 search_by not in SEARCH_FIELDS -> True
    def test_c1_unknown_field_true(self):
        self.assertIs(search_assets("dell", "price", self.path), False)

    # C1 -> False, C2 not isinstance(query, str) -> True
    def test_c2_query_not_string_true(self):
        self.assertIs(search_assets(5, "name", self.path), False)

    # C2 -> False, C3 query.strip() == "" -> True
    def test_c3_query_blank_true(self):
        self.assertIs(search_assets("   ", "name", self.path), False)

    # C3 -> False, C4 search_by == "asset_id" -> False
    def test_c3_c4_name_search_false(self):
        self.assertEqual(search_assets("dell", "name", self.path), [LAPTOP])

    # C4 -> True, C5 not query.strip().isdecimal() -> True
    def test_c5_id_not_whole_number_true(self):
        self.assertIs(search_assets("abc", "asset_id", self.path), False)

    # C5 -> False, C6 int(query) <= 0 -> True
    def test_c6_id_zero_true(self):
        self.assertIs(search_assets("0", "asset_id", self.path), False)

    # C5 -> False, C6 int(query) <= 0 -> False
    def test_c5_c6_id_positive_false(self):
        self.assertEqual(search_assets("2", "asset_id", self.path), [DESK])

    # file path checks

    # C7 file_path is not None -> True, C8 not isinstance(file_path, (str, Path)) -> True
    def test_c8_path_wrong_type_true(self):
        self.assertIs(search_assets("dell", "name", 3.5), False)

    # C7 -> True, C8 -> False with a str path, C9 file_path is None -> False
    def test_c8_c9_string_path_false(self):
        self.assertEqual(search_assets("dell", "name", str(self.path)), [LAPTOP])

    # C7 file_path is not None -> False, C9 file_path is None -> True
    def test_c7_c9_default_path(self):
        root = Path(self.temp.name)
        (root / "data").mkdir()
        (root / "data" / "assets.json").write_text(json.dumps({"assets": [DESK]}), encoding="utf-8")
        with patch("src.search_assets.PROJECT_ROOT", root):
            self.assertEqual(search_assets("desk"), [DESK])

    # reading the file

    # C10 OSError raised -> True (missing file)
    def test_c10_os_error_missing_true(self):
        self.assertIs(search_assets("dell", "name", Path(self.temp.name) / "nope.json"), False)

    # C10 OSError raised -> True (path is a folder)
    def test_c10_os_error_folder_true(self):
        self.assertIs(search_assets("dell", "name", self.temp.name), False)

    # C11 ValueError raised -> True (bad json)
    def test_c11_value_error_json_true(self):
        self.path.write_text("{bad json", encoding="utf-8")
        self.assertIs(search_assets("dell", "name", self.path), False)

    # C11 ValueError raised -> True (not utf-8)
    def test_c11_value_error_not_utf8_true(self):
        self.path.write_bytes(b"\xff\xfe")
        self.assertIs(search_assets("dell", "name", self.path), False)

    # C10, C11 -> False, C12 not isinstance(data, dict) -> True
    def test_c12_data_not_dict_true(self):
        self.write_json(["Laptop"])
        self.assertIs(search_assets("dell", "name", self.path), False)

    # C12 -> False, C13 not isinstance(assets, list) -> True
    def test_c13_assets_not_list_true(self):
        self.write_json({"assets": {"1": LAPTOP}})
        self.assertIs(search_assets("dell", "name", self.path), False)

    # C13 not isinstance(assets, list) -> False
    def test_c13_assets_is_list_false(self):
        self.write_json({"assets": []})
        self.assertEqual(search_assets("dell", "name", self.path), [])

    # checks on each asset

    # C14 not isinstance(asset, dict) -> True
    def test_c14_asset_not_dict_true(self):
        self.write_json({"assets": ["junk", LAPTOP]})
        self.assertEqual(search_assets("dell", "name", self.path), [LAPTOP])

    # C14 -> False, C15 search_by == "asset_id" -> True, C16 type(actual) is int -> True,
    # C17 actual == wanted -> True for the laptop and False for the desk
    def test_c15_c16_c17_id_match(self):
        self.assertEqual(search_assets("1", "asset_id", self.path), [LAPTOP])

    # C15 -> True, C16 type(actual) is int -> False for text and for True
    def test_c16_id_not_int_false(self):
        self.write_json({"assets": [dict(LAPTOP, asset_id="1"), dict(DESK, asset_id=True)]})
        self.assertEqual(search_assets("1", "asset_id", self.path), [])

    # C15 -> False, C18 isinstance(actual, str) -> True,
    # C19 wanted in name -> True for the laptop and False for the desk
    def test_c15_false_c18_c19_name_match(self):
        self.assertEqual(search_assets("laptop", "name", self.path), [LAPTOP])

    # C15 -> False, C18 isinstance(actual, str) -> False
    def test_c18_name_not_string_false(self):
        self.write_json({"assets": [dict(LAPTOP, name=None), dict(DESK, name=5)]})
        self.assertEqual(search_assets("dell", "name", self.path), [])


if __name__ == "__main__":
    unittest.main()