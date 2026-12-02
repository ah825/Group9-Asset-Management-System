# White-box testing: Mutation Testing
# Tool: unittest (tests), Pynguin MUTATION_ANALYSIS

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import src.organise_categories as module
from src.organise_categories import organise_categories


LAPTOP = {"asset_id": 1, "name": "Laptop", "category": "Electronics"}
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture"}


class TestOrganiseCategoriesMutation(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # M1: kills PROJECT_ROOT = None
    def test_m1_project_root_is_project_folder(self):
        self.assertTrue((module.PROJECT_ROOT / "src" / "organise_categories.py").is_file())

    # M2: kills category.strip() == '' -> category.strip() == 'XXXX'
    # assertIs is needed because an empty list [] would also pass assertFalse
    def test_m2_whitespace_category_returns_false(self):
        self.write_json({"assets": [LAPTOP]})
        self.assertIs(organise_categories("   ", self.path), False)

    # M3: kills COR "or" -> "and" on the category check (a number would then crash on .strip())
    def test_m3_category_not_string(self):
        self.write_json({"assets": [LAPTOP]})
        self.assertIs(organise_categories(5, self.path), False)

    # M4: kills deleting "category = category.replace(' ', '').lower()"
    def test_m4_category_spaces_and_case_ignored(self):
        self.write_json({"assets": [LAPTOP]})
        self.assertEqual(organise_categories(" ELEC tronics ", self.path), [LAPTOP])

    # M5: kills COR "and" -> "or" on the file_path check (a normal text path would be rejected)
    def test_m5_text_path_accepted(self):
        self.write_json({"assets": [LAPTOP]})
        self.assertEqual(organise_categories("Electronics", str(self.path)), [LAPTOP])

    # M6: kills "not isinstance(file_path, (str, Path))" -> "isinstance(...)" (a set would reach open())
    def test_m6_path_wrong_type(self):
        self.assertIs(organise_categories("Electronics", {"assets.json"}), False)

    # M7: kills ROR "file_path is None" -> "file_path is not None" (default path)
    def test_m7_default_path(self):
        data_folder = Path(self.temp.name) / "data"
        data_folder.mkdir()
        (data_folder / "assets.json").write_text(json.dumps({"assets": [LAPTOP]}), encoding="utf-8")
        with patch("src.organise_categories.PROJECT_ROOT", Path(self.temp.name)):
            self.assertEqual(organise_categories("Electronics"), [LAPTOP])

    # M8: kills "not isinstance(data, dict)" -> "isinstance(data, dict)"
    def test_m8_data_not_dict(self):
        self.write_json([LAPTOP])
        self.assertIs(organise_categories("Electronics", self.path), False)

    # M9: kills "not isinstance(assets, list)" -> "isinstance(assets, list)"
    def test_m9_assets_not_list(self):
        self.write_json({"assets": 5})
        self.assertIs(organise_categories("Electronics", self.path), False)

    # M10: kills "continue" -> "break" after the non-dict record check
    def test_m10_skips_non_dict_record(self):
        self.write_json({"assets": ["junk", LAPTOP]})
        self.assertEqual(organise_categories("Electronics", self.path), [LAPTOP])

    # M11: kills "continue" -> "break" after the non-string category check
    def test_m11_skips_non_string_category(self):
        self.write_json({"assets": [{"asset_id": 3, "category": 5}, LAPTOP]})
        self.assertEqual(organise_categories("Electronics", self.path), [LAPTOP])

    # M12: kills ROR "asset_category == category" -> "asset_category != category"
    def test_m12_only_matching_category_returned(self):
        self.write_json({"assets": [LAPTOP, DESK]})
        self.assertEqual(organise_categories("Electronics", self.path), [LAPTOP])

    # M13: kills "return False" -> "return None" in "except OSError" (missing file)
    def test_m13_missing_file(self):
        self.assertIs(organise_categories("Electronics", Path(self.temp.name) / "missing.json"), False)

    # M14: kills "return False" -> "return None" in "except JSONDecodeError"
    def test_m14_invalid_json(self):
        self.path.write_text("{invalid json}", encoding="utf-8")
        self.assertIs(organise_categories("Electronics", self.path), False)


if __name__ == "__main__":
    unittest.main()