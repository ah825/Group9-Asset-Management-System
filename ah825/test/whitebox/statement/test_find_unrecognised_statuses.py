# White-box testing: Statement Testing
# Tool: unittest, coverage.py (statement coverage)
# Smallest set of tests that runs every statement in find_unrecognised_statuses at least once.
# Line numbers refer to src/unrecognised_statuses.py.
# Expected result is given by each test's assert. Actual result: all tests passed.

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.unrecognised_statuses import find_unrecognised_statuses


class TestFindUnrecognisedStatusesStatement(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # S1: covers lines 12-13 (wrong path type)
    def test_s1_wrong_path_type(self):
        self.assertIs(find_unrecognised_statuses(123), False)

    # S2: covers lines 16-17, 22-24, 33, 35-36, 39-40, 42-43, 45, 48-49, 52-53, 55
    #     (default path, file with a skipped record of each kind, a recognised and an unrecognised status)
    def test_s2_default_path_all_record_kinds(self):
        busy = {"asset_id": 3, "status": "busy"}
        assets = ["junk", {"asset_id": 2, "status": 5}, busy, {"asset_id": 4, "status": "Available"}]
        data_folder = Path(self.temp.name) / "data"
        data_folder.mkdir()
        (data_folder / "assets.json").write_text(json.dumps({"assets": assets}), encoding="utf-8")
        with patch("src.unrecognised_statuses.PROJECT_ROOT", Path(self.temp.name)):
            self.assertEqual(find_unrecognised_statuses(), [busy])

    # S3: covers lines 19, 26-27 (custom path, file missing)
    def test_s3_missing_file(self):
        self.assertIs(find_unrecognised_statuses(Path(self.temp.name) / "missing.json"), False)

    # S4: covers lines 29-30 (invalid JSON)
    def test_s4_invalid_json(self):
        self.path.write_text("{invalid json}", encoding="utf-8")
        self.assertIs(find_unrecognised_statuses(self.path), False)

    # S5: covers line 34 (file is not an object)
    def test_s5_data_not_dict(self):
        self.write_json([1, 2])
        self.assertIs(find_unrecognised_statuses(self.path), False)

    # S6: covers line 37 (assets is not a list)
    def test_s6_assets_not_list(self):
        self.write_json({"assets": 5})
        self.assertIs(find_unrecognised_statuses(self.path), False)


if __name__ == "__main__":
    unittest.main()