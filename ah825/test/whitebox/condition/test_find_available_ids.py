# White-box testing: Condition Testing
# Tool: unittest
# Each condition in find_available_ids is made True and False at least once.
# Each error type caught by an except is treated as its own condition.
# C1: file_path is not None              (line 10)   C2: not isinstance(file_path, (str, Path)) (line 10)
# C3: file_path is None                  (line 14)   C4: except OSError (line 24)
# C5: except JSONDecodeError             (line 27)   C6: not isinstance(data, dict) (line 31)
# C7: not isinstance(assets, list)       (line 34)   C8: not isinstance(asset, dict) (line 41)
# C9: type(asset_id) is not int          (line 46)   C10: asset_id <= 0 (line 46)
# C11: len(used_ids) == 0                (line 52)   C12: number not in used_ids (line 58)

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.available_ids import find_available_ids


class TestFindAvailableIdsCondition(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    def write_ids(self, *ids):
        self.write_json({"assets": [{"asset_id": asset_id} for asset_id in ids]})

    # C1 -> True, C2 -> True (path is a number)
    def test_c1_c2_wrong_type_true(self):
        self.assertIs(find_available_ids(123), False)

    # C1 -> True, C2 -> False, C3 -> False (normal path), C12 -> False then True then False
    def test_c2_c3_custom_path_false(self):
        self.write_ids(1, 3)
        self.assertEqual(find_available_ids(self.path), [2])

    # C1 -> False, C3 -> True (default path, PROJECT_ROOT patched to temp folder)
    def test_c1_false_c3_default_path_true(self):
        data_folder = Path(self.temp.name) / "data"
        data_folder.mkdir()
        (data_folder / "assets.json").write_text(json.dumps({"assets": [{"asset_id": 2}]}), encoding="utf-8")
        with patch("src.available_ids.PROJECT_ROOT", Path(self.temp.name)):
            self.assertEqual(find_available_ids(), [1])

    # C4 -> True (missing file)
    def test_c4_os_error_true(self):
        self.assertIs(find_available_ids(Path(self.temp.name) / "missing.json"), False)

    # C5 -> True (invalid JSON)
    def test_c5_json_error_true(self):
        self.path.write_text("{invalid json}", encoding="utf-8")
        self.assertIs(find_available_ids(self.path), False)

    # C4, C5 -> False (file read fine), C6 -> True (file is a list)
    def test_c6_data_not_dict_true(self):
        self.write_json([{"asset_id": 1}])
        self.assertIs(find_available_ids(self.path), False)

    # C6 -> False, C7 -> True (assets is not a list)
    def test_c7_assets_not_list_true(self):
        self.write_json({"assets": 5})
        self.assertIs(find_available_ids(self.path), False)

    # C7 -> False, C11 -> True (empty list, no IDs)
    def test_c7_false_c11_true_empty(self):
        self.write_json({"assets": []})
        self.assertEqual(find_available_ids(self.path), [])

    # C8 -> True (record is not a dictionary)
    def test_c8_record_not_dict_true(self):
        self.write_json({"assets": ["junk", {"asset_id": 2}]})
        self.assertEqual(find_available_ids(self.path), [1])

    # C8 -> False, C9 -> True (ID is text)
    def test_c9_id_not_int_true(self):
        self.write_ids("4", 2)
        self.assertEqual(find_available_ids(self.path), [1])

    # C9 -> True (ID is True, which is a bool, not an int)
    def test_c9_id_bool_true(self):
        self.write_ids(True, 2)
        self.assertEqual(find_available_ids(self.path), [1])

    # C9 -> False, C10 -> True (ID is zero)
    def test_c10_id_zero_true(self):
        self.write_ids(0, 2)
        self.assertEqual(find_available_ids(self.path), [1])

    # C10 -> False, C11 -> False, C12 -> True only (single ID 3 -> 1 and 2 are free)
    def test_c10_c11_false_c12_true(self):
        self.write_ids(3)
        self.assertEqual(find_available_ids(self.path), [1, 2])

    # C12 -> False only (no gaps)
    def test_c12_false_no_gaps(self):
        self.write_ids(1, 2)
        self.assertEqual(find_available_ids(self.path), [])


if __name__ == "__main__":
    unittest.main()