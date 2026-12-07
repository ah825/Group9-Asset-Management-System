# White-box testing: Condition Testing
# Tool: unittest
# Each condition in find_duplicate_assets is made True and False at least once.
# Each error type caught by an except is treated as its own condition.
# C1: file_path is not None                (line 15)   C2: not isinstance(file_path, (str, Path)) (line 15)
# C3: file_path is None                    (line 19)   C4: except OSError (line 29)
# C5: except JSONDecodeError               (line 32)   C6: not isinstance(data, dict) (line 36)
# C7: not isinstance(assets, list)         (line 39)   C8: not isinstance(asset, dict) (line 46)
# C9: not isinstance(name, str)            (line 54)   C10: not isinstance(category, str) (line 54)
# C11: not isinstance(location, str)       (line 54)   C12: '' in key (line 60)
# C13: key in groups                       (line 64)   C14: len(group) > 1 (line 72)

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.find_duplicates import find_duplicate_assets


def make_asset(asset_id, name, category="Electronics", location="Office"):
    return {"asset_id": asset_id, "name": name, "category": category,
            "value": 100.0, "status": "Available", "location": location}


LAPTOP = make_asset(1, "Dell Laptop")
LAPTOP_COPY = make_asset(2, "dell laptop")


class TestFindDuplicateAssetsCondition(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # C1 -> True, C2 -> True (path is a number)
    def test_c1_c2_wrong_type_true(self):
        self.assertIs(find_duplicate_assets(123), False)

    # C1 -> True, C2 -> False, C3 -> False (normal path), C13 -> False then True, C14 -> True
    def test_c2_c3_custom_path_false(self):
        self.write_json({"assets": [LAPTOP, LAPTOP_COPY]})
        self.assertEqual(find_duplicate_assets(self.path), [[LAPTOP, LAPTOP_COPY]])

    # C1 -> False, C3 -> True (default path, PROJECT_ROOT patched to temp folder)
    def test_c1_false_c3_default_path_true(self):
        data_folder = Path(self.temp.name) / "data"
        data_folder.mkdir()
        (data_folder / "assets.json").write_text(json.dumps({"assets": [LAPTOP, LAPTOP_COPY]}), encoding="utf-8")
        with patch("src.find_duplicates.PROJECT_ROOT", Path(self.temp.name)):
            self.assertEqual(find_duplicate_assets(), [[LAPTOP, LAPTOP_COPY]])

    # C4 -> True (missing file)
    def test_c4_os_error_true(self):
        self.assertIs(find_duplicate_assets(Path(self.temp.name) / "missing.json"), False)

    # C5 -> True (invalid JSON)
    def test_c5_json_error_true(self):
        self.path.write_text("{invalid json}", encoding="utf-8")
        self.assertIs(find_duplicate_assets(self.path), False)

    # C4, C5 -> False (file read fine), C6 -> True (file is a list)
    def test_c6_data_not_dict_true(self):
        self.write_json([LAPTOP])
        self.assertIs(find_duplicate_assets(self.path), False)

    # C6 -> False, C7 -> True (assets is not a list)
    def test_c7_assets_not_list_true(self):
        self.write_json({"assets": 5})
        self.assertIs(find_duplicate_assets(self.path), False)

    # C7 -> False (empty list)
    def test_c7_assets_list_false(self):
        self.write_json({"assets": []})
        self.assertEqual(find_duplicate_assets(self.path), [])

    # C8 -> True (record is not a dictionary)
    def test_c8_record_not_dict_true(self):
        self.write_json({"assets": ["junk", LAPTOP, LAPTOP_COPY]})
        self.assertEqual(find_duplicate_assets(self.path), [[LAPTOP, LAPTOP_COPY]])

    # C8 -> False, C9 -> True (name is not text)
    def test_c9_name_not_text_true(self):
        self.write_json({"assets": [make_asset(3, 5), LAPTOP, LAPTOP_COPY]})
        self.assertEqual(find_duplicate_assets(self.path), [[LAPTOP, LAPTOP_COPY]])

    # C9 -> False, C10 -> True (category is not text)
    def test_c10_category_not_text_true(self):
        self.write_json({"assets": [make_asset(3, "Dell Laptop", None), LAPTOP, LAPTOP_COPY]})
        self.assertEqual(find_duplicate_assets(self.path), [[LAPTOP, LAPTOP_COPY]])

    # C10 -> False, C11 -> True (location is missing)
    def test_c11_location_not_text_true(self):
        no_location = {"asset_id": 3, "name": "Dell Laptop", "category": "Electronics"}
        self.write_json({"assets": [no_location, LAPTOP, LAPTOP_COPY]})
        self.assertEqual(find_duplicate_assets(self.path), [[LAPTOP, LAPTOP_COPY]])

    # C11 -> False, C12 -> True (blank location)
    def test_c12_blank_field_true(self):
        self.write_json({"assets": [make_asset(3, "Dell Laptop", "Electronics", "  "), LAPTOP, LAPTOP_COPY]})
        self.assertEqual(find_duplicate_assets(self.path), [[LAPTOP, LAPTOP_COPY]])

    # C12 -> False, C13 -> False only (every key is new), C14 -> False (groups of one)
    def test_c13_c14_no_duplicates_false(self):
        self.write_json({"assets": [LAPTOP, make_asset(2, "Desk", "Furniture")]})
        self.assertEqual(find_duplicate_assets(self.path), [])


if __name__ == "__main__":
    unittest.main()