# White-box testing: Statement Testing
# Tool: unittest, coverage.py (statement coverage)
# Smallest set of tests that runs every statement in find_duplicate_assets at least once.
# Line numbers refer to src/find_duplicates.py.

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.find_duplicates import find_duplicate_assets


def make_asset(asset_id, name, category="Electronics", location="Office"):
    return {"asset_id": asset_id, "name": name, "category": category,
            "value": 100.0, "status": "Available", "location": location}


class TestFindDuplicateAssetsStatement(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # S1: covers lines 15-16 (wrong path type)
    def test_s1_wrong_path_type(self):
        self.assertIs(find_duplicate_assets(123), False)

    # S2: covers lines 10, 19-20, 25-27, 36, 38-39, 43-44, 46-47, 49-51, 54-55, 57, 60-61,
    #     64-65, 67, 70-73, 75 (default path, file with a skipped record of each kind, a pair and a single)
    def test_s2_default_path_all_record_kinds(self):
        laptop, copy = make_asset(1, "Dell Laptop"), make_asset(2, "dell laptop")
        assets = ["junk", make_asset(3, 5), make_asset(4, "   "), laptop, make_asset(5, "Desk", "Furniture"), copy]
        data_folder = Path(self.temp.name) / "data"
        data_folder.mkdir()
        (data_folder / "assets.json").write_text(json.dumps({"assets": assets}), encoding="utf-8")
        with patch("src.find_duplicates.PROJECT_ROOT", Path(self.temp.name)):
            self.assertEqual(find_duplicate_assets(), [[laptop, copy]])

    # S3: covers lines 22, 29-30 (custom path, file missing)
    def test_s3_missing_file(self):
        self.assertIs(find_duplicate_assets(Path(self.temp.name) / "missing.json"), False)

    # S4: covers lines 32-33 (invalid JSON)
    def test_s4_invalid_json(self):
        self.path.write_text("{invalid json}", encoding="utf-8")
        self.assertIs(find_duplicate_assets(self.path), False)

    # S5: covers line 37 (file is not an object)
    def test_s5_data_not_dict(self):
        self.write_json([1, 2])
        self.assertIs(find_duplicate_assets(self.path), False)

    # S6: covers line 40 (assets is not a list)
    def test_s6_assets_not_list(self):
        self.write_json({"assets": 5})
        self.assertIs(find_duplicate_assets(self.path), False)


if __name__ == "__main__":
    unittest.main()