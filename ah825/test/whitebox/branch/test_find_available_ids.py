# White-box testing: Branch Testing
# Tool: unittest, coverage.py (branch coverage)
# Smallest set of tests that takes every branch in find_available_ids at least once.
# Line numbers refer to src/available_ids.py. T = True branch, F = False branch.

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.available_ids import find_available_ids


class TestFindAvailableIdsBranch(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # B1: line 10 T
    def test_b1_wrong_path_type(self):
        self.assertIs(find_available_ids(4.5), False)

    # B2: line 10 F, line 14 T, line 31 F, line 34 F, line 39 enter and exit loop,
    #     line 41 T and F, line 46 T and F, line 52 F, line 57 enter and exit loop, line 58 T and F
    def test_b2_default_path_every_loop_branch(self):
        assets = ["junk", {"asset_id": "x"}, {"asset_id": 1}, {"asset_id": 3}]
        data_folder = Path(self.temp.name) / "data"
        data_folder.mkdir()
        (data_folder / "assets.json").write_text(json.dumps({"assets": assets}), encoding="utf-8")
        with patch("src.available_ids.PROJECT_ROOT", Path(self.temp.name)):
            self.assertEqual(find_available_ids(), [2])

    # B3: line 14 F, line 24 except taken (custom path, file missing)
    def test_b3_missing_file(self):
        self.assertIs(find_available_ids(str(Path(self.temp.name) / "missing.json")), False)

    # B4: line 27 except taken (invalid JSON)
    def test_b4_invalid_json(self):
        self.path.write_text("not json", encoding="utf-8")
        self.assertIs(find_available_ids(self.path), False)

    # B5: line 31 T
    def test_b5_data_not_dict(self):
        self.write_json("text")
        self.assertIs(find_available_ids(self.path), False)

    # B6: line 34 T
    def test_b6_assets_not_list(self):
        self.write_json({"items": []})
        self.assertIs(find_available_ids(self.path), False)

    # B7: line 52 T (no valid IDs)
    def test_b7_no_valid_ids(self):
        self.write_json({"assets": [{"asset_id": 0}]})
        self.assertEqual(find_available_ids(self.path), [])


if __name__ == "__main__":
    unittest.main()