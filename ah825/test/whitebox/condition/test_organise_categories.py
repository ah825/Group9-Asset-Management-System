# White-box testing: Condition Testing
# Tool: unittest
# Each condition in organise_categories is made True and False at least once.

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.organise_categories import organise_categories


LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics"}
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture"}


class TestOrganiseCategoriesCondition(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # C1: not isinstance(category, str) -> True
    def test_c1_category_not_string_true(self):
        self.assertFalse(organise_categories(5, self.path))

    # C1: not isinstance(category, str) -> False, C2: category.strip() == '' -> True
    def test_c2_category_blank_true(self):
        self.assertFalse(organise_categories("   ", self.path))

    # C1 -> False, C2: category.strip() == '' -> False
    def test_c1_c2_category_valid_false(self):
        self.write_json({"assets": [LAPTOP]})
        self.assertEqual(organise_categories("Electronics", self.path), [LAPTOP])

    # C3: file_path is not None -> True, C4: not isinstance(file_path, (str, Path)) -> True
    def test_c4_file_path_wrong_type_true(self):
        self.assertFalse(organise_categories("Electronics", 42))

    # C3 -> True, C4: not isinstance(file_path, (str, Path)) -> False
    def test_c4_file_path_string_false(self):
        self.write_json({"assets": [LAPTOP]})
        self.assertEqual(organise_categories("Electronics", str(self.path)), [LAPTOP])

    # C3: file_path is not None -> False, C5: file_path is None -> True (default path)
    def test_c3_c5_default_path(self):
        data_folder = Path(self.temp.name) / "data"
        data_folder.mkdir()
        (data_folder / "assets.json").write_text(json.dumps({"assets": [LAPTOP]}))
        with patch("src.organise_categories.PROJECT_ROOT", Path(self.temp.name)):
            self.assertEqual(organise_categories("Electronics"), [LAPTOP])

    # C5: file_path is None -> False
    def test_c5_custom_path_false(self):
        self.write_json({"assets": [DESK]})
        self.assertEqual(organise_categories("Furniture", self.path), [DESK])

    # C6: not isinstance(data, dict) -> True
    def test_c6_data_not_dict_true(self):
        self.write_json([LAPTOP])
        self.assertFalse(organise_categories("Electronics", self.path))

    # C6 -> False, C7: not isinstance(assets, list) -> True
    def test_c7_assets_not_list_true(self):
        self.write_json({"assets": {"laptop": LAPTOP}})
        self.assertFalse(organise_categories("Electronics", self.path))

    # C7: not isinstance(assets, list) -> False
    def test_c7_assets_is_list_false(self):
        self.write_json({"assets": []})
        self.assertEqual(organise_categories("Electronics", self.path), [])

    # C8: not isinstance(asset, dict) -> True
    def test_c8_asset_not_dict_true(self):
        self.write_json({"assets": ["junk"]})
        self.assertEqual(organise_categories("Electronics", self.path), [])

    # C8 -> False, C9: not isinstance(asset_category, str) -> True
    def test_c9_category_not_string_true(self):
        self.write_json({"assets": [{"name": "Chair", "category": None}]})
        self.assertEqual(organise_categories("Electronics", self.path), [])

    # C9 -> False, C10: asset_category == category -> True
    def test_c10_category_matches_true(self):
        self.write_json({"assets": [LAPTOP]})
        self.assertEqual(organise_categories("electronics", self.path), [LAPTOP])

    # C10: asset_category == category -> False
    def test_c10_category_matches_false(self):
        self.write_json({"assets": [DESK]})
        self.assertEqual(organise_categories("Electronics", self.path), [])

    # C11: OSError raised -> True (missing file)
    def test_c11_os_error_true(self):
        missing = Path(self.temp.name) / "missing.json"
        self.assertFalse(organise_categories("Electronics", missing))

    # C12: JSONDecodeError raised -> True (invalid JSON)
    def test_c12_json_error_true(self):
        self.path.write_text("{invalid json}", encoding="utf-8")
        self.assertFalse(organise_categories("Electronics", self.path))


if __name__ == "__main__":
    unittest.main()