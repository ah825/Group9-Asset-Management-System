# White-box testing: Mutation Testing
# Tool: mutmut (mutants), unittest (tests)
# These tests kill the mutants that survived the category partition, condition and loop tests.

import json
import tempfile
import unittest
from pathlib import Path

import src.organise_categories as module
from src.organise_categories import organise_categories


class TestOrganiseCategoriesMutation(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    # M1: kills PROJECT_ROOT = None
    def test_m1_project_root_is_project_folder(self):
        self.assertTrue((module.PROJECT_ROOT / "src" / "organise_categories.py").is_file())

    # M2: kills category.strip() == '' -> category.strip() == 'XXXX'
    # assertIs is needed because an empty list [] would also pass assertFalse
    def test_m2_whitespace_category_returns_false(self):
        laptop = {"asset_id": 1, "name": "Laptop", "category": "Electronics"}
        self.path.write_text(json.dumps({"assets": [laptop]}), encoding="utf-8")
        self.assertIs(organise_categories("   ", self.path), False)


if __name__ == "__main__":
    unittest.main()