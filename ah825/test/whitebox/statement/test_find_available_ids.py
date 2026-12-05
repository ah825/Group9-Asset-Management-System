# White-box testing: Statement Testing
# Tool: unittest, coverage.py (statement coverage)
# Smallest set of tests that runs every statement in find_available_ids at least once.
# Line numbers refer to src/available_ids.py.

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.available_ids import find_available_ids


class TestFindAvailableIdsStatement(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # S1: covers lines 10-11 (wrong path type)
    def test_s1_wrong_path_type(self):
        self.assertIs(find_available_ids(123), False)

    # S2: covers lines 14-15, 20-22, 31, 33-34, 38-39, 41-42, 45-47, 49, 52, 56-59, 61
    #     (default path, file with a skipped record of each kind and a gap)
    def test_s2_default_path_all_record_kinds(self):
        assets = ["junk", {"asset_id": 0}, {"asset_id": 1}, {"asset_id": 3}]
        data_folder = Path(self.temp.name) / "data"
        data_folder.mkdir()
        (data_folder / "assets.json").write_text(json.dumps({"assets": assets}), encoding="utf-8")
        with patch("src.available_ids.PROJECT_ROOT", Path(self.temp.name)):
            self.assertEqual(find_available_ids(), [2])

    # S3: covers lines 17, 24-25 (custom path, file missing)
    def test_s3_missing_file(self):
        self.assertIs(find_available_ids(Path(self.temp.name) / "missing.json"), False)

    # S4: covers lines 27-28 (invalid JSON)
    def test_s4_invalid_json(self):
        self.path.write_text("{invalid json}", encoding="utf-8")
        self.assertIs(find_available_ids(self.path), False)

    # S5: covers line 32 (file is not an object)
    def test_s5_data_not_dict(self):
        self.write_json([1, 2])
        self.assertIs(find_available_ids(self.path), False)

    # S6: covers line 35 (assets is not a list)
    def test_s6_assets_not_list(self):
        self.write_json({"assets": 5})
        self.assertIs(find_available_ids(self.path), False)

    # S7: covers line 53 (no valid IDs)
    def test_s7_no_valid_ids(self):
        self.write_json({"assets": []})
        self.assertEqual(find_available_ids(self.path), [])


if __name__ == "__main__":
    unittest.main()