# White-box testing: Branch Testing
# Tool: unittest, coverage.py (branch coverage)
# Smallest set of tests that takes every branch in find_unrecognised_statuses at least once.
# Line numbers refer to src/unrecognised_statuses.py. T = True branch, F = False branch.
# Expected result is given by each test's assert. Actual result: all tests passed.

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.unrecognised_statuses import find_unrecognised_statuses


class TestFindUnrecognisedStatusesBranch(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # B1: line 12 T
    def test_b1_wrong_path_type(self):
        self.assertIs(find_unrecognised_statuses(4.5), False)

    # B2: line 12 F, line 16 T, line 33 F, line 36 F, line 40 enter and exit loop,
    #     line 42 T and F, line 48 T and F, line 52 T and F
    def test_b2_default_path_every_loop_branch(self):
        busy = {"asset_id": 3, "status": "busy"}
        assets = ["junk", {"asset_id": 2, "status": 5}, busy, {"asset_id": 4, "status": "In Use"}]
        data_folder = Path(self.temp.name) / "data"
        data_folder.mkdir()
        (data_folder / "assets.json").write_text(json.dumps({"assets": assets}), encoding="utf-8")
        with patch("src.unrecognised_statuses.PROJECT_ROOT", Path(self.temp.name)):
            self.assertEqual(find_unrecognised_statuses(), [busy])

    # B3: line 16 F, line 26 except taken (custom path, file missing)
    def test_b3_missing_file(self):
        self.assertIs(find_unrecognised_statuses(str(Path(self.temp.name) / "missing.json")), False)

    # B4: line 29 except taken (invalid JSON)
    def test_b4_invalid_json(self):
        self.path.write_text("not json", encoding="utf-8")
        self.assertIs(find_unrecognised_statuses(self.path), False)

    # B5: line 33 T
    def test_b5_data_not_dict(self):
        self.write_json("text")
        self.assertIs(find_unrecognised_statuses(self.path), False)

    # B6: line 36 T
    def test_b6_assets_not_list(self):
        self.write_json({"items": []})
        self.assertIs(find_unrecognised_statuses(self.path), False)


if __name__ == "__main__":
    unittest.main()