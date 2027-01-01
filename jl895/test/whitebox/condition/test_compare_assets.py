# white box testing - condition testing
# tool: unittest
# every condition in compare_assets is made True and False at least once
# each error type in the except is treated as its own condition

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.compare_assets import compare_assets

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "status": "Available", "location": "Office", "value": 750.0}
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture",
        "status": "In Use", "location": "Office", "value": 120}

# what comparing the laptop with the desk should give
DETAILS = [
    ("name", "Dell Laptop", "Desk", False),
    ("category", "Electronics", "Furniture", False),
    ("status", "Available", "In Use", False),
    ("location", "Office", "Office", True),
    ("value", 750.0, 120, False),
]
COMPARED = ([], DETAILS, 630.0)


class TestCompareAssetsCondition(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_json({"assets": [LAPTOP, DESK]})

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # id checks

    # C1 type(asset_id) is not int -> True for the first id
    def test_c1_first_id_not_int_true(self):
        self.assertIs(compare_assets("1", 2, self.path), False)

    # C1 -> False for the first id and True for the second, True isnt treated as asset 1
    def test_c1_second_id_not_int_true(self):
        self.assertIs(compare_assets(2, True, self.path), False)

    # C1 -> False, C2 asset_id <= 0 -> True
    def test_c2_id_zero_true(self):
        self.assertIs(compare_assets(0, 2, self.path), False)

    # C2 -> False, C3 first_id == second_id -> True
    def test_c3_same_id_true(self):
        self.assertIs(compare_assets(1, 1, self.path), False)

    # C1, C2, C3 -> False
    def test_c1_c2_c3_valid_ids_false(self):
        self.assertEqual(compare_assets(1, 2, self.path), COMPARED)

    # file path checks

    # C4 file_path is not None -> True, C5 not isinstance(file_path, (str, Path)) -> True
    def test_c5_path_wrong_type_true(self):
        self.assertIs(compare_assets(1, 2, 3.5), False)

    # C4 -> True, C5 -> False with a str path, C6 file_path is None -> False
    def test_c5_c6_string_path_false(self):
        self.assertEqual(compare_assets(1, 2, str(self.path)), COMPARED)

    # C4 file_path is not None -> False, C6 file_path is None -> True
    def test_c4_c6_default_path(self):
        root = Path(self.temp.name)
        (root / "data").mkdir()
        (root / "data" / "assets.json").write_text(json.dumps({"assets": [LAPTOP, DESK]}), encoding="utf-8")
        with patch("src.compare_assets.PROJECT_ROOT", root):
            self.assertEqual(compare_assets(1, 2), COMPARED)

    # reading the file

    # C7 OSError raised -> True (missing file)
    def test_c7_os_error_missing_true(self):
        self.assertIs(compare_assets(1, 2, Path(self.temp.name) / "nope.json"), False)

    # C7 OSError raised -> True (path is a folder)
    def test_c7_os_error_folder_true(self):
        self.assertIs(compare_assets(1, 2, self.temp.name), False)

    # C8 ValueError raised -> True (bad json)
    def test_c8_value_error_json_true(self):
        self.path.write_text("{bad json", encoding="utf-8")
        self.assertIs(compare_assets(1, 2, self.path), False)

    # C8 ValueError raised -> True (not utf-8)
    def test_c8_value_error_not_utf8_true(self):
        self.path.write_bytes(b"\xff\xfe")
        self.assertIs(compare_assets(1, 2, self.path), False)

    # C7, C8 -> False, C9 not isinstance(data, dict) -> True
    def test_c9_data_not_dict_true(self):
        self.write_json([LAPTOP, DESK])
        self.assertIs(compare_assets(1, 2, self.path), False)

    # C9 -> False, C10 not isinstance(assets, list) -> True
    def test_c10_assets_not_list_true(self):
        self.write_json({"assets": {"1": LAPTOP, "2": DESK}})
        self.assertIs(compare_assets(1, 2, self.path), False)

    # C10 not isinstance(assets, list) -> False
    def test_c10_assets_is_list_false(self):
        self.write_json({"assets": []})
        self.assertEqual(compare_assets(1, 2, self.path), ([1, 2], [], None))

    # finding the two assets

    # C11 not isinstance(asset, dict) -> True for the junk and False for the others
    def test_c11_asset_not_dict(self):
        self.write_json({"assets": ["junk", LAPTOP, DESK]})
        self.assertEqual(compare_assets(1, 2, self.path), COMPARED)

    # C11 -> False, C12 type(asset.get("asset_id")) is not int -> True for text and a missing id
    def test_c12_asset_id_not_int(self):
        self.write_json({"assets": [dict(LAPTOP, asset_id="1"), {"name": "Desk"}, DESK]})
        self.assertEqual(compare_assets(1, 2, self.path), ([1], [], None))

    # C13 first is None -> True, C14 asset["asset_id"] == first_id -> True for the laptop
    # C13 -> False, C15 second is None -> True, C16 asset["asset_id"] == second_id -> True for the desk
    def test_c14_c16_both_found_true(self):
        self.write_json({"assets": [LAPTOP, DESK]})
        self.assertEqual(compare_assets(1, 2, self.path), COMPARED)

    # C14 -> False and C16 -> False for an asset that isnt being compared
    def test_c14_c16_other_asset_false(self):
        self.write_json({"assets": [dict(DESK, asset_id=3), LAPTOP, DESK]})
        self.assertEqual(compare_assets(1, 2, self.path), COMPARED)

    # C13 first is None -> False and C15 second is None -> False, so the repeated ids arent used
    def test_c13_c15_already_found_false(self):
        self.write_json({"assets": [LAPTOP, DESK, dict(LAPTOP, name="Copy"), dict(DESK, name="Copy")]})
        self.assertEqual(compare_assets(1, 2, self.path), COMPARED)

    # missing assets

    # C17 first is None -> True, C18 second is None -> False, C19 missing -> True
    def test_c17_first_missing_true(self):
        self.assertEqual(compare_assets(9, 2, self.path), ([9], [], None))

    # C17 -> False, C18 -> True, C19 -> True
    def test_c18_second_missing_true(self):
        self.assertEqual(compare_assets(1, 9, self.path), ([9], [], None))

    # C17, C18, C19 -> False
    def test_c19_none_missing_false(self):
        self.assertEqual(compare_assets(2, 1, self.path)[0], [])

    # comparing the details

    # C20 isinstance(first_detail, str) -> True, C21 isinstance(second_detail, str) -> True
    def test_c20_c21_both_text_true(self):
        self.write_json({"assets": [LAPTOP, dict(DESK, name=" dell LAPTOP")]})
        details = compare_assets(1, 2, self.path)[1]
        self.assertEqual(details[0], ("name", "Dell Laptop", " dell LAPTOP", True))

    # C20 isinstance(first_detail, str) -> False
    def test_c20_first_not_text_false(self):
        self.write_json({"assets": [dict(LAPTOP, name=None), DESK]})
        details = compare_assets(1, 2, self.path)[1]
        self.assertEqual(details[0], ("name", None, "Desk", False))

    # C20 -> True, C21 isinstance(second_detail, str) -> False
    def test_c21_second_not_text_false(self):
        self.write_json({"assets": [LAPTOP, dict(DESK, name=None)]})
        details = compare_assets(1, 2, self.path)[1]
        self.assertEqual(details[0], ("name", "Dell Laptop", None, False))

    # checks on the values

    # C22 type(value) not in (int, float) -> True for text, for True and for a missing value
    def test_c22_value_not_number_true(self):
        for value in ("750", True, None):
            with self.subTest(value=value):
                self.write_json({"assets": [dict(LAPTOP, value=value), DESK]})
                self.assertIsNone(compare_assets(1, 2, self.path)[2])

    # C22 -> False, C23 not math.isfinite(value) -> True
    def test_c23_value_not_finite_true(self):
        self.write_json({"assets": [LAPTOP, dict(DESK, value=float("inf"))]})
        self.assertIsNone(compare_assets(1, 2, self.path)[2])

    # C23 -> False, C24 value < 0 -> True
    def test_c24_value_negative_true(self):
        self.write_json({"assets": [LAPTOP, dict(DESK, value=-1)]})
        self.assertIsNone(compare_assets(1, 2, self.path)[2])

    # C22, C23, C24 -> False
    def test_c24_value_zero_false(self):
        self.write_json({"assets": [LAPTOP, dict(DESK, value=0)]})
        self.assertEqual(compare_assets(1, 2, self.path)[2], 750.0)


if __name__ == "__main__":
    unittest.main()