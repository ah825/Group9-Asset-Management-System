# White-box testing: Branch Testing
# Tool: unittest, coverage.py (branch coverage)
# Smallest set of tests that takes every branch in find_duplicate_assets at least once.
# Line numbers refer to src/find_duplicates.py. T = True branch, F = False branch.

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.find_duplicates import find_duplicate_assets


def make_asset(asset_id, name, category="Electronics", location="Office"):
    return {"asset_id": asset_id, "name": name, "category": category,
            "value": 100.0, "status": "Available", "location": location}


class TestFindDuplicateAssetsBranch(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # B1: line 15 T
    def test_b1_wrong_path_type(self):
        self.assertIs(find_duplicate_assets(3.5), False)

    # B2: line 15 F, line 19 T, line 36 F, line 39 F, line 44 enter and exit loop,
    #     line 46 T and F, line 54 T and F, line 60 T and F, line 64 F then T,
    #     line 71 enter and exit loop, line 72 T and F
    def test_b2_default_path_every_loop_branch(self):
        laptop, copy = make_asset(1, "Dell Laptop"), make_asset(2, "DELL LAPTOP")
        desk = make_asset(5, "Desk", "Furniture")
        assets = [7, make_asset(3, "Dell Laptop", None), make_asset(4, "Dell Laptop", "Electronics", ""), laptop, desk, copy]
        data_folder = Path(self.temp.name) / "data"
        data_folder.mkdir()
        (data_folder / "assets.json").write_text(json.dumps({"assets": assets}), encoding="utf-8")
        with patch("src.find_duplicates.PROJECT_ROOT", Path(self.temp.name)):
            self.assertEqual(find_duplicate_assets(), [[laptop, copy]])

    # B3: line 19 F, line 29 except taken (custom path, file missing)
    def test_b3_missing_file(self):
        self.assertIs(find_duplicate_assets(str(Path(self.temp.name) / "missing.json")), False)

    # B4: line 32 except taken (invalid JSON)
    def test_b4_invalid_json(self):
        self.path.write_text("not json", encoding="utf-8")
        self.assertIs(find_duplicate_assets(self.path), False)

    # B5: line 36 T
    def test_b5_data_not_dict(self):
        self.write_json("text")
        self.assertIs(find_duplicate_assets(self.path), False)

    # B6: line 39 T
    def test_b6_assets_not_list(self):
        self.write_json({"items": []})
        self.assertIs(find_duplicate_assets(self.path), False)


if __name__ == "__main__":
    unittest.main()