# white box testing - condition testing
# tool: unittest
# every condition in highest_lowest_assets is made True and False at least once
# each error type in the except is treated as its own condition

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.highest_lowest_assets import highest_lowest_assets

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture",
        "value": 120, "status": "In Use", "location": "Office"}


class TestHighestLowestAssetsCondition(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_json({"assets": [LAPTOP, DESK]})

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # category checks

    # C1 category is not None -> False
    def test_c1_no_category_false(self):
        self.assertEqual(highest_lowest_assets(None, self.path), ([LAPTOP], [DESK]))

    # C1 -> True, C2 not isinstance(category, str) -> True
    def test_c2_category_not_string_true(self):
        self.assertIs(highest_lowest_assets(5, self.path), False)

    # C2 -> False, C3 category.strip() == "" -> True
    def test_c3_category_blank_true(self):
        self.assertIs(highest_lowest_assets("   ", self.path), False)

    # C2 -> False, C3 category.strip() == "" -> False
    def test_c2_c3_valid_category_false(self):
        self.assertEqual(highest_lowest_assets("Furniture", self.path), ([DESK], [DESK]))

    # file path checks

    # C4 file_path is not None -> True, C5 not isinstance(file_path, (str, Path)) -> True
    def test_c5_path_wrong_type_true(self):
        self.assertIs(highest_lowest_assets(None, 3.5), False)

    # C4 -> True, C5 -> False with a str path, C6 file_path is None -> False
    def test_c5_c6_string_path_false(self):
        self.assertEqual(highest_lowest_assets(None, str(self.path)), ([LAPTOP], [DESK]))

    # C4 file_path is not None -> False, C6 file_path is None -> True
    def test_c4_c6_default_path(self):
        root = Path(self.temp.name)
        (root / "data").mkdir()
        (root / "data" / "assets.json").write_text(json.dumps({"assets": [DESK]}), encoding="utf-8")
        with patch("src.highest_lowest_assets.PROJECT_ROOT", root):
            self.assertEqual(highest_lowest_assets(), ([DESK], [DESK]))

    # reading the file

    # C7 OSError raised -> True (missing file)
    def test_c7_os_error_missing_true(self):
        self.assertIs(highest_lowest_assets(None, Path(self.temp.name) / "nope.json"), False)

    # C7 OSError raised -> True (path is a folder)
    def test_c7_os_error_folder_true(self):
        self.assertIs(highest_lowest_assets(None, self.temp.name), False)

    # C8 ValueError raised -> True (bad json)
    def test_c8_value_error_json_true(self):
        self.path.write_text("{bad json", encoding="utf-8")
        self.assertIs(highest_lowest_assets(None, self.path), False)

    # C8 ValueError raised -> True (not utf-8)
    def test_c8_value_error_not_utf8_true(self):
        self.path.write_bytes(b"\xff\xfe")
        self.assertIs(highest_lowest_assets(None, self.path), False)

    # C7, C8 -> False, C9 not isinstance(data, dict) -> True
    def test_c9_data_not_dict_true(self):
        self.write_json(["Laptop"])
        self.assertIs(highest_lowest_assets(None, self.path), False)

    # C9 -> False, C10 not isinstance(assets, list) -> True
    def test_c10_assets_not_list_true(self):
        self.write_json({"assets": {"1": LAPTOP}})
        self.assertIs(highest_lowest_assets(None, self.path), False)

    # C10 not isinstance(assets, list) -> False
    def test_c10_assets_is_list_false(self):
        self.write_json({"assets": []})
        self.assertEqual(highest_lowest_assets(None, self.path), ([], []))

    # checks on each asset

    # C11 not isinstance(asset, dict) -> True for the junk and False for the laptop
    def test_c11_asset_not_dict(self):
        self.write_json({"assets": ["junk", LAPTOP]})
        self.assertEqual(highest_lowest_assets(None, self.path), ([LAPTOP], [LAPTOP]))

    # C12 category is not None -> False, so the category of the asset isnt checked
    def test_c12_category_not_checked_false(self):
        no_category = {"asset_id": 3, "value": 10}
        self.write_json({"assets": [LAPTOP, no_category]})
        self.assertEqual(highest_lowest_assets(None, self.path), ([LAPTOP], [no_category]))

    # C12 -> True, C13 not isinstance(actual, str) -> True
    def test_c13_asset_category_not_string_true(self):
        self.write_json({"assets": [dict(LAPTOP, category=None), DESK]})
        self.assertEqual(highest_lowest_assets("Furniture", self.path), ([DESK], [DESK]))

    # C13 -> False, C14 the categories are different -> True for the desk and False for the laptop
    def test_c14_category_different(self):
        self.assertEqual(highest_lowest_assets("elec TRONICS", self.path), ([LAPTOP], [LAPTOP]))

    # checks on the value

    # C15 type(value) not in (int, float) -> True for text, for True and for a missing value
    def test_c15_value_not_number_true(self):
        self.write_json({"assets": [dict(LAPTOP, value="750"), dict(LAPTOP, value=True), {"asset_id": 3}, DESK]})
        self.assertEqual(highest_lowest_assets(None, self.path), ([DESK], [DESK]))

    # C15 -> False, C16 not math.isfinite(value) -> True
    def test_c16_value_not_finite_true(self):
        self.write_json({"assets": [dict(LAPTOP, value=float("inf")), DESK]})
        self.assertEqual(highest_lowest_assets(None, self.path), ([DESK], [DESK]))

    # C16 -> False, C17 value < 0 -> True
    def test_c17_value_negative_true(self):
        self.write_json({"assets": [dict(LAPTOP, value=-1), DESK]})
        self.assertEqual(highest_lowest_assets(None, self.path), ([DESK], [DESK]))

    # C15, C16 -> False, C17 value < 0 -> False
    def test_c17_value_zero_false(self):
        free = dict(DESK, value=0)
        self.write_json({"assets": [free]})
        self.assertEqual(highest_lowest_assets(None, self.path), ([free], [free]))

    # finding the highest and lowest

    # C18 not highest -> True then False, C19 value > highest -> True for the laptop
    # C21 not lowest -> True then False, C22 value < lowest -> False, C23 value == lowest -> False
    def test_c19_new_highest_true(self):
        self.write_json({"assets": [DESK, LAPTOP]})
        self.assertEqual(highest_lowest_assets(None, self.path), ([LAPTOP], [DESK]))

    # C19 value > highest -> False, C20 value == highest -> False, C22 value < lowest -> True
    def test_c22_new_lowest_true(self):
        self.write_json({"assets": [LAPTOP, DESK]})
        self.assertEqual(highest_lowest_assets(None, self.path), ([LAPTOP], [DESK]))

    # C20 value == highest -> True, C23 value == lowest -> True
    def test_c20_c23_same_value_true(self):
        spare = dict(LAPTOP, asset_id=3)
        self.write_json({"assets": [LAPTOP, spare]})
        self.assertEqual(highest_lowest_assets(None, self.path), ([LAPTOP, spare], [LAPTOP, spare]))


if __name__ == "__main__":
    unittest.main()