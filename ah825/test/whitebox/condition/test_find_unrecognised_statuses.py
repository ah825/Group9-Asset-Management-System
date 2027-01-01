# White-box testing: Condition Testing
# Tool: unittest
# Each condition in find_unrecognised_statuses is made True and False at least once.
# Each error type caught by an except is treated as its own condition.
# C1: file_path is not None              (line 12)   C2: not isinstance(file_path, (str, Path)) (line 12)
# C3: file_path is None                  (line 16)   C4: except OSError (line 26)
# C5: except JSONDecodeError             (line 29)   C6: not isinstance(data, dict) (line 33)
# C7: not isinstance(assets, list)       (line 36)   C8: not isinstance(asset, dict) (line 42)
# C9: not isinstance(status, str)        (line 48)   C10: standardise_status(status) is False (line 52)
# Expected result is given by each test's assert. Actual result: all tests passed.

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.unrecognised_statuses import find_unrecognised_statuses


BUSY = {"asset_id": 1, "status": "busy"}
IN_USE = {"asset_id": 2, "status": "In Use"}


class TestFindUnrecognisedStatusesCondition(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # C1 -> True, C2 -> True (path is a number)
    def test_c1_c2_wrong_type_true(self):
        self.assertIs(find_unrecognised_statuses(123), False)

    # C1 -> True, C2 -> False, C3 -> False (normal path), C10 -> True
    def test_c2_c3_custom_path_false(self):
        self.write_json({"assets": [BUSY]})
        self.assertEqual(find_unrecognised_statuses(self.path), [BUSY])

    # C1 -> False, C3 -> True (default path, PROJECT_ROOT patched to temp folder)
    def test_c1_false_c3_default_path_true(self):
        data_folder = Path(self.temp.name) / "data"
        data_folder.mkdir()
        (data_folder / "assets.json").write_text(json.dumps({"assets": [BUSY]}), encoding="utf-8")
        with patch("src.unrecognised_statuses.PROJECT_ROOT", Path(self.temp.name)):
            self.assertEqual(find_unrecognised_statuses(), [BUSY])

    # C4 -> True (missing file)
    def test_c4_os_error_true(self):
        self.assertIs(find_unrecognised_statuses(Path(self.temp.name) / "missing.json"), False)

    # C5 -> True (invalid JSON)
    def test_c5_json_error_true(self):
        self.path.write_text("{invalid json}", encoding="utf-8")
        self.assertIs(find_unrecognised_statuses(self.path), False)

    # C4, C5 -> False (file read fine), C6 -> True (file is a list)
    def test_c6_data_not_dict_true(self):
        self.write_json([BUSY])
        self.assertIs(find_unrecognised_statuses(self.path), False)

    # C6 -> False, C7 -> True (assets is not a list)
    def test_c7_assets_not_list_true(self):
        self.write_json({"assets": 5})
        self.assertIs(find_unrecognised_statuses(self.path), False)

    # C7 -> False (empty list)
    def test_c7_assets_list_false(self):
        self.write_json({"assets": []})
        self.assertEqual(find_unrecognised_statuses(self.path), [])

    # C8 -> True (record is not a dictionary)
    def test_c8_record_not_dict_true(self):
        self.write_json({"assets": ["junk", BUSY]})
        self.assertEqual(find_unrecognised_statuses(self.path), [BUSY])

    # C8 -> False, C9 -> True (status is not text)
    def test_c9_status_not_text_true(self):
        self.write_json({"assets": [{"asset_id": 3, "status": 5}, BUSY]})
        self.assertEqual(find_unrecognised_statuses(self.path), [BUSY])

    # C9 -> False, C10 -> False (standard status is recognised)
    def test_c9_c10_false_recognised(self):
        self.write_json({"assets": [IN_USE]})
        self.assertEqual(find_unrecognised_statuses(self.path), [])


if __name__ == "__main__":
    unittest.main()