# white box testing - condition testing
# tool: unittest
# every condition in filter_assets is made True and False at least once
# each error type in the except is treated as its own condition

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.filter_assets import filter_assets

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture",
        "value": 120.0, "status": "In Use", "location": "Office"}


class TestFilterAssetsCondition(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_json({"assets": [LAPTOP, DESK]})

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # text filter checks

    # C1 value is None -> True (no text filters), C4 value is not None -> False (no range)
    def test_c1_text_filter_none_true(self):
        self.assertEqual(filter_assets(file_path=self.path), [LAPTOP, DESK])

    # C1 value is None -> False, C2 not isinstance(value, str) -> True
    def test_c2_text_filter_not_string_true(self):
        self.assertIs(filter_assets(category=5, file_path=self.path), False)

    # C2 -> False, C3 value.strip() == "" -> True
    def test_c3_text_filter_blank_true(self):
        self.assertIs(filter_assets(status="  ", file_path=self.path), False)

    # C2 -> False, C3 value.strip() == "" -> False
    def test_c3_text_filter_blank_false(self):
        self.assertEqual(filter_assets(location="Office", file_path=self.path), [LAPTOP, DESK])

    # value range checks

    # C4 value is not None -> True, C5 type(value) not in (int, float) -> True
    def test_c5_range_not_number_true(self):
        self.assertIs(filter_assets(min_value="10", file_path=self.path), False)

    # C5 -> True for a bool, because bool is not exactly int
    def test_c5_range_bool_true(self):
        self.assertIs(filter_assets(max_value=True, file_path=self.path), False)

    # C5 -> False, C6 not math.isfinite(value) -> True
    def test_c6_range_not_finite_true(self):
        self.assertIs(filter_assets(max_value=float("inf"), file_path=self.path), False)

    # C6 -> False, C7 value < 0 -> True
    def test_c7_range_negative_true(self):
        self.assertIs(filter_assets(min_value=-0.5, file_path=self.path), False)

    # C5, C6, C7 -> all False (int value)
    def test_c5_c6_c7_range_valid_int_false(self):
        self.assertEqual(filter_assets(min_value=0, file_path=self.path), [LAPTOP, DESK])

    # C8 min_value is not None -> True, C9 max_value is not None -> True, C10 min_value > max_value -> True
    def test_c10_min_more_than_max_true(self):
        self.assertIs(filter_assets(min_value=200, max_value=100, file_path=self.path), False)

    # C8 -> True, C9 -> True, C10 min_value > max_value -> False
    def test_c10_min_more_than_max_false(self):
        self.assertEqual(filter_assets(min_value=100, max_value=200, file_path=self.path), [DESK])

    # C8 -> True, C9 max_value is not None -> False
    def test_c9_max_none_false(self):
        self.assertEqual(filter_assets(min_value=500, file_path=self.path), [LAPTOP])

    # C8 min_value is not None -> False
    def test_c8_min_none_false(self):
        self.assertEqual(filter_assets(max_value=500, file_path=self.path), [DESK])

    # file path checks

    # C11 file_path is not None -> True, C12 not isinstance(file_path, (str, Path)) -> True
    def test_c12_path_wrong_type_true(self):
        self.assertIs(filter_assets(file_path=3.5), False)

    # C12 -> False with a str path, C13 file_path is None -> False
    def test_c12_c13_string_path_false(self):
        self.assertEqual(filter_assets(file_path=str(self.path)), [LAPTOP, DESK])

    # C11 file_path is not None -> False, C13 file_path is None -> True
    def test_c11_c13_default_path_true(self):
        root = Path(self.temp.name)
        (root / "data").mkdir()
        (root / "data" / "assets.json").write_text(json.dumps({"assets": [DESK]}), encoding="utf-8")
        with patch("src.filter_assets.PROJECT_ROOT", root):
            self.assertEqual(filter_assets(), [DESK])

    # reading the file

    # C14 OSError raised -> True (missing file)
    def test_c14_os_error_missing_true(self):
        self.assertIs(filter_assets(file_path=Path(self.temp.name) / "nope.json"), False)

    # C14 OSError raised -> True (path is a folder)
    def test_c14_os_error_folder_true(self):
        self.assertIs(filter_assets(file_path=self.temp.name), False)

    # C15 JSONDecodeError raised -> True
    def test_c15_json_error_true(self):
        self.path.write_text("{bad json", encoding="utf-8")
        self.assertIs(filter_assets(file_path=self.path), False)

    # C14, C15 -> False, C16 not isinstance(data, dict) -> True
    def test_c16_data_not_dict_true(self):
        self.write_json(["Laptop"])
        self.assertIs(filter_assets(file_path=self.path), False)

    # C16 -> False, C17 not isinstance(assets, list) -> True
    def test_c17_assets_not_list_true(self):
        self.write_json({"assets": {"1": LAPTOP}})
        self.assertIs(filter_assets(file_path=self.path), False)

    # C17 not isinstance(assets, list) -> False
    def test_c17_assets_is_list_false(self):
        self.write_json({"assets": []})
        self.assertEqual(filter_assets(file_path=self.path), [])

    # checks on each asset

    # C18 not isinstance(asset, dict) -> True
    def test_c18_asset_not_dict_true(self):
        self.write_json({"assets": ["junk", LAPTOP]})
        self.assertEqual(filter_assets(file_path=self.path), [LAPTOP])

    # C18 -> False, C19 not isinstance(actual, str) -> True, C21 not matches_text -> True
    def test_c19_asset_field_not_string_true(self):
        self.write_json({"assets": [dict(LAPTOP, status=None)]})
        self.assertEqual(filter_assets(status="Available", file_path=self.path), [])

    # C19 -> False, C20 text != wanted -> True
    def test_c20_text_different_true(self):
        self.assertEqual(filter_assets(category="Furniture", file_path=self.path), [DESK])

    # C19 -> False, C20 text != wanted -> False, C21 not matches_text -> False
    def test_c20_c21_text_same_false(self):
        self.assertEqual(filter_assets(category=" ELECTRONICS ", file_path=self.path), [LAPTOP])

    # C22 min_value is not None -> True (value check is used)
    def test_c22_min_given_true(self):
        self.assertEqual(filter_assets(min_value=120, file_path=self.path), [LAPTOP, DESK])

    # C22 -> False, C23 max_value is not None -> True (value check is still used)
    def test_c23_max_given_true(self):
        self.assertEqual(filter_assets(max_value=120, file_path=self.path), [DESK])

    # C22 -> False, C23 -> False (value check skipped, so a bad value is still kept)
    def test_c22_c23_no_range_false(self):
        self.write_json({"assets": [dict(LAPTOP, value="lots")]})
        self.assertEqual(filter_assets(file_path=self.path), [dict(LAPTOP, value="lots")])

    # C24 type(value) not in (int, float) -> True
    def test_c24_asset_value_not_number_true(self):
        self.write_json({"assets": [dict(LAPTOP, value="750"), DESK]})
        self.assertEqual(filter_assets(min_value=0, file_path=self.path), [DESK])

    # C24 -> False, C25 not math.isfinite(value) -> True
    def test_c25_asset_value_not_finite_true(self):
        self.write_json({"assets": [dict(LAPTOP, value=float("nan")), DESK]})
        self.assertEqual(filter_assets(min_value=0, file_path=self.path), [DESK])

    # C25 -> False, C26 value < 0 -> True
    def test_c26_asset_value_negative_true(self):
        self.write_json({"assets": [dict(LAPTOP, value=-1), DESK]})
        self.assertEqual(filter_assets(min_value=0, file_path=self.path), [DESK])

    # C26 -> False, C27 value < min_value -> True
    def test_c27_below_min_true(self):
        self.assertEqual(filter_assets(min_value=121, file_path=self.path), [LAPTOP])

    # C27 value < min_value -> False (equal to min still counts)
    def test_c27_below_min_false(self):
        self.assertEqual(filter_assets(min_value=750, file_path=self.path), [LAPTOP])

    # C28 value > max_value -> True
    def test_c28_above_max_true(self):
        self.assertEqual(filter_assets(max_value=749.99, file_path=self.path), [DESK])

    # C28 value > max_value -> False (equal to max still counts)
    def test_c28_above_max_false(self):
        self.assertEqual(filter_assets(max_value=750, file_path=self.path), [LAPTOP, DESK])


if __name__ == "__main__":
    unittest.main()