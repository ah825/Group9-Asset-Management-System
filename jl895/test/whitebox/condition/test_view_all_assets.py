# white box testing - condition testing
# tool: unittest
# every condition in view_all_assets is made True and False at least once
# each error type in the except is treated as its own condition

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.view_all_assets import view_all_assets

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture",
        "value": 120, "status": "In Use", "location": "Office"}


class TestViewAllAssetsCondition(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_json({"assets": [LAPTOP, DESK]})

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # sort options

    # C1 sort_by not in FIELDS -> True
    def test_c1_unknown_field_true(self):
        self.assertIs(view_all_assets("price", False, self.path), False)

    # C1 -> False, C2 not isinstance(descending, bool) -> True
    def test_c2_descending_not_bool_true(self):
        self.assertIs(view_all_assets("name", 1, self.path), False)

    # C1 -> False, C2 -> False
    def test_c1_c2_valid_options_false(self):
        self.assertEqual(view_all_assets("asset_id", True, self.path), [DESK, LAPTOP])

    # file path checks

    # C3 file_path is not None -> True, C4 not isinstance(file_path, (str, Path)) -> True
    def test_c4_path_wrong_type_true(self):
        self.assertIs(view_all_assets(file_path=3.5), False)

    # C3 -> True, C4 -> False with a str path, C5 file_path is None -> False
    def test_c4_c5_string_path_false(self):
        self.assertEqual(view_all_assets(file_path=str(self.path)), [LAPTOP, DESK])

    # C3 file_path is not None -> False, C5 file_path is None -> True
    def test_c3_c5_default_path(self):
        root = Path(self.temp.name)
        (root / "data").mkdir()
        (root / "data" / "assets.json").write_text(json.dumps({"assets": [DESK]}), encoding="utf-8")
        with patch("src.view_all_assets.PROJECT_ROOT", root):
            self.assertEqual(view_all_assets(), [DESK])

    # reading the file

    # C6 OSError raised -> True (missing file)
    def test_c6_os_error_missing_true(self):
        self.assertIs(view_all_assets(file_path=Path(self.temp.name) / "nope.json"), False)

    # C6 OSError raised -> True (path is a folder)
    def test_c6_os_error_folder_true(self):
        self.assertIs(view_all_assets(file_path=self.temp.name), False)

    # C7 ValueError raised -> True (bad json)
    def test_c7_value_error_json_true(self):
        self.path.write_text("{bad json", encoding="utf-8")
        self.assertIs(view_all_assets(file_path=self.path), False)

    # C7 ValueError raised -> True (not utf-8)
    def test_c7_value_error_not_utf8_true(self):
        self.path.write_bytes(b"\xff\xfe")
        self.assertIs(view_all_assets(file_path=self.path), False)

    # C6, C7 -> False, C8 not isinstance(data, dict) -> True
    def test_c8_data_not_dict_true(self):
        self.write_json(["Laptop"])
        self.assertIs(view_all_assets(file_path=self.path), False)

    # C8 -> False, C9 not isinstance(assets, list) -> True
    def test_c9_assets_not_list_true(self):
        self.write_json({"assets": {"1": LAPTOP}})
        self.assertIs(view_all_assets(file_path=self.path), False)

    # C9 not isinstance(assets, list) -> False
    def test_c9_assets_is_list_false(self):
        self.write_json({"assets": []})
        self.assertEqual(view_all_assets(file_path=self.path), [])

    # checks on each asset

    # C10 not isinstance(asset, dict) -> True
    def test_c10_asset_not_dict_true(self):
        self.write_json({"assets": ["junk", LAPTOP]})
        self.assertEqual(view_all_assets(file_path=self.path), [LAPTOP])

    # C10 -> False, C11 sort_by in asset_id/value -> True, C12 type(value) in (int, float) -> True, C13 isfinite -> True
    def test_c11_c12_c13_number_true(self):
        self.assertEqual(view_all_assets("value", False, self.path), [DESK, LAPTOP])

    # C11 -> True, C12 type(value) in (int, float) -> False
    def test_c12_not_number_false(self):
        bad = dict(LAPTOP, value="1")
        self.write_json({"assets": [bad, DESK]})
        self.assertEqual(view_all_assets("value", False, self.path), [DESK, bad])

    # C12 -> False for a bool, because bool is not exactly int
    def test_c12_bool_false(self):
        bad = dict(LAPTOP, value=True)
        self.write_json({"assets": [bad, DESK]})
        self.assertEqual(view_all_assets("value", False, self.path), [DESK, bad])

    # C12 -> True, C13 math.isfinite(value) -> False
    def test_c13_not_finite_false(self):
        bad = dict(LAPTOP, value=float("-inf"))
        self.write_json({"assets": [bad, DESK]})
        self.assertEqual(view_all_assets("value", False, self.path), [DESK, bad])

    # C11 sort_by in asset_id/value -> False, C14 isinstance(value, str) -> True, C15 value.strip() -> True
    def test_c11_false_c14_c15_text_true(self):
        self.write_json({"assets": [DESK, LAPTOP]})
        self.assertEqual(view_all_assets("category", False, self.path), [LAPTOP, DESK])

    # C11 -> False, C14 isinstance(value, str) -> False
    def test_c14_not_string_false(self):
        bad = dict(LAPTOP, category=None)
        self.write_json({"assets": [bad, DESK]})
        self.assertEqual(view_all_assets("category", False, self.path), [DESK, bad])

    # C14 -> True, C15 value.strip() -> False
    def test_c15_blank_false(self):
        bad = dict(LAPTOP, category="  ")
        self.write_json({"assets": [bad, DESK]})
        self.assertEqual(view_all_assets("category", False, self.path), [DESK, bad])


if __name__ == "__main__":
    unittest.main()