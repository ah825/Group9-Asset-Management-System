# White-box testing: Statement Testing
# Tool: unittest, coverage.py (statement coverage)
# Smallest set of tests that runs every statement in organise_categories at least once.
# Line numbers refer to src/organise_categories.py.

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.organise_categories import organise_categories


LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics"}
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture"}


class TestOrganiseCategoriesStatement(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # S1: covers lines 9-10 (invalid category returns False)
    def test_s1_invalid_category(self):
        self.assertIs(organise_categories(5, self.path), False)

    # S2: covers lines 13, 16-17 (invalid file path returns False)
    def test_s2_invalid_file_path(self):
        self.assertIs(organise_categories("Electronics", 42), False)

    # S3: covers lines 20-21, 26-28, 31, 33-34, 37, 39, 41-45, 47-49, 51
    # Default path, with a non-dict record and a record with no text category (both skipped)
    def test_s3_default_path_full_loop(self):
        data_folder = Path(self.temp.name) / "data"
        data_folder.mkdir()
        (data_folder / "assets.json").write_text(
            json.dumps({"assets": ["junk", {"name": "Chair"}, LAPTOP, DESK]}), encoding="utf-8")
        with patch("src.organise_categories.PROJECT_ROOT", Path(self.temp.name)):
            self.assertEqual(organise_categories("Electronics"), [LAPTOP])

    # S4: covers lines 23, 32 (custom path, file is not an object)
    def test_s4_custom_path_data_not_dict(self):
        self.write_json([LAPTOP])
        self.assertIs(organise_categories("Electronics", self.path), False)

    # S5: covers line 35 (assets is not a list)
    def test_s5_assets_not_list(self):
        self.write_json({"assets": 5})
        self.assertIs(organise_categories("Electronics", self.path), False)

    # S6: covers lines 53-54 (missing file raises OSError)
    def test_s6_missing_file(self):
        self.assertIs(organise_categories("Electronics", Path(self.temp.name) / "missing.json"), False)

    # S7: covers lines 55-56 (invalid JSON raises JSONDecodeError)
    def test_s7_invalid_json(self):
        self.path.write_text("{invalid json}", encoding="utf-8")
        self.assertIs(organise_categories("Electronics", self.path), False)


if __name__ == "__main__":
    unittest.main()