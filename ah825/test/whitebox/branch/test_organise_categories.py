# White-box testing: Branch Testing
# Tool: unittest, coverage.py (branch coverage)
# Smallest set of tests that takes every branch in organise_categories at least once.
# Line numbers refer to src/organise_categories.py. T = True branch, F = False branch.

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.organise_categories import organise_categories


LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics"}
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture"}


class TestOrganiseCategoriesBranch(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # B1: line 9 T
    def test_b1_invalid_category(self):
        self.assertIs(organise_categories("   ", self.path), False)

    # B2: line 9 F, line 16 T
    def test_b2_invalid_file_path(self):
        self.assertIs(organise_categories("Electronics", 42), False)

    # B3: line 16 F, line 20 T, line 31 F, line 34 F, line 39 enter loop and exit loop,
    #     line 41 T and F, line 44 T and F, line 48 T and F
    def test_b3_default_path_every_loop_branch(self):
        data_folder = Path(self.temp.name) / "data"
        data_folder.mkdir()
        (data_folder / "assets.json").write_text(
            json.dumps({"assets": ["junk", {"name": "Chair"}, LAPTOP, DESK]}), encoding="utf-8")
        with patch("src.organise_categories.PROJECT_ROOT", Path(self.temp.name)):
            self.assertEqual(organise_categories("Electronics"), [LAPTOP])

    # B4: line 20 F, line 31 T
    def test_b4_custom_path_data_not_dict(self):
        self.write_json([LAPTOP])
        self.assertIs(organise_categories("Electronics", self.path), False)

    # B5: line 34 T
    def test_b5_assets_not_list(self):
        self.write_json({"assets": "Laptop"})
        self.assertIs(organise_categories("Electronics", self.path), False)

    # B6: line 53 except OSError taken
    def test_b6_missing_file(self):
        self.assertIs(organise_categories("Electronics", Path(self.temp.name) / "missing.json"), False)

    # B7: line 55 except JSONDecodeError taken
    def test_b7_invalid_json(self):
        self.path.write_text("{invalid json}", encoding="utf-8")
        self.assertIs(organise_categories("Electronics", self.path), False)


if __name__ == "__main__":
    unittest.main()