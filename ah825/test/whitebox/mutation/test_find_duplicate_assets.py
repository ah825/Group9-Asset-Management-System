# White-box testing: Mutation Testing
# Tool: unittest (tests), Pynguin MUTATION_ANALYSIS (Lab 9 command, results in evidence/find_duplicate_assets)
# Each test kills one mutant: a small change to find_duplicates.py, named in the comment above the test.
# Operators (Lecture 9): ROR = relational operator replacement, COR = conditional operator replacement.
# Expected result: every test passes on the real code and fails on its mutant. Actual result: all passed.

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import src.find_duplicates as module
from src.find_duplicates import find_duplicate_assets


def make_asset(asset_id, name, category="Electronics", location="Office"):
    return {"asset_id": asset_id, "name": name, "category": category,
            "value": 100.0, "status": "Available", "location": location}


LAPTOP = make_asset(1, "Dell Laptop")
LAPTOP_COPY = make_asset(2, "Dell Laptop")


class TestFindDuplicateAssetsMutation(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # M1: kills PROJECT_ROOT = None
    def test_m1_project_root_is_project_folder(self):
        self.assertTrue((module.PROJECT_ROOT / "src" / "find_duplicates.py").is_file())

    # M2: kills removing ".lower()" in clean (line 10)
    def test_m2_capitals_ignored(self):
        copy = make_asset(2, "DELL LAPTOP")
        self.write_json({"assets": [LAPTOP, copy]})
        self.assertEqual(find_duplicate_assets(self.path), [[LAPTOP, copy]])

    # M3: kills "''.join(text.split())" -> "text" in clean (line 10)
    def test_m3_spaces_ignored(self):
        copy = make_asset(2, " Dell  Laptop ")
        self.write_json({"assets": [LAPTOP, copy]})
        self.assertEqual(find_duplicate_assets(self.path), [[LAPTOP, copy]])

    # M4: kills COR "and" -> "or" on line 15 (a normal path would be rejected)
    def test_m4_text_path_accepted(self):
        self.write_json({"assets": [LAPTOP, LAPTOP_COPY]})
        self.assertEqual(find_duplicate_assets(str(self.path)), [[LAPTOP, LAPTOP_COPY]])

    # M5: kills "not isinstance(file_path, ...)" -> "isinstance(...)" on line 15 (a set would reach open())
    def test_m5_wrong_path_type(self):
        self.assertIs(find_duplicate_assets({"assets.json"}), False)

    # M6: kills ROR "file_path is None" -> "file_path is not None" on line 19 (default path)
    def test_m6_default_path(self):
        data_folder = Path(self.temp.name) / "data"
        data_folder.mkdir()
        (data_folder / "assets.json").write_text(json.dumps({"assets": [LAPTOP, LAPTOP_COPY]}), encoding="utf-8")
        with patch("src.find_duplicates.PROJECT_ROOT", Path(self.temp.name)):
            self.assertEqual(find_duplicate_assets(), [[LAPTOP, LAPTOP_COPY]])

    # M7: kills "return False" -> "return None" in "except OSError" (line 30)
    def test_m7_missing_file(self):
        self.assertIs(find_duplicate_assets(Path(self.temp.name) / "missing.json"), False)

    # M8: kills "return False" -> "return None" in "except JSONDecodeError" (line 33)
    def test_m8_invalid_json(self):
        self.path.write_text("{invalid json}", encoding="utf-8")
        self.assertIs(find_duplicate_assets(self.path), False)

    # M9: kills "not isinstance(data, dict)" -> "isinstance(data, dict)" on line 36
    def test_m9_data_not_dict(self):
        self.write_json([LAPTOP, LAPTOP_COPY])
        self.assertIs(find_duplicate_assets(self.path), False)

    # M10: kills "not isinstance(assets, list)" -> "isinstance(assets, list)" on line 39
    def test_m10_assets_not_list(self):
        self.write_json({"assets": 5})
        self.assertIs(find_duplicate_assets(self.path), False)

    # M11: kills "continue" -> "break" on line 47 (non-dict record)
    def test_m11_skips_non_dict_record(self):
        self.write_json({"assets": ["junk", LAPTOP, LAPTOP_COPY]})
        self.assertEqual(find_duplicate_assets(self.path), [[LAPTOP, LAPTOP_COPY]])

    # M12: kills COR first "or" -> "and" on line 54 (a number name would then crash in clean)
    def test_m12_name_not_text(self):
        self.write_json({"assets": [make_asset(3, 5), LAPTOP, LAPTOP_COPY]})
        self.assertEqual(find_duplicate_assets(self.path), [[LAPTOP, LAPTOP_COPY]])

    # M13: kills "continue" -> "break" on line 55 (field not text)
    def test_m13_skips_field_not_text(self):
        self.write_json({"assets": [make_asset(3, "Desk", None), LAPTOP, LAPTOP_COPY]})
        self.assertEqual(find_duplicate_assets(self.path), [[LAPTOP, LAPTOP_COPY]])

    # M14: kills removing location from the key on line 57 (different locations would match)
    def test_m14_location_must_match(self):
        self.write_json({"assets": [LAPTOP, make_asset(2, "Dell Laptop", "Electronics", "Lab")]})
        self.assertEqual(find_duplicate_assets(self.path), [])

    # M15: kills ROR "'' in key" -> "'' not in key" on line 60 (every valid asset would be skipped)
    def test_m15_valid_assets_kept(self):
        self.write_json({"assets": [LAPTOP, LAPTOP_COPY]})
        self.assertEqual(find_duplicate_assets(self.path), [[LAPTOP, LAPTOP_COPY]])

    # M16: kills "continue" -> "break" on line 61 (blank field)
    def test_m16_skips_blank_field(self):
        self.write_json({"assets": [make_asset(3, "  "), LAPTOP, LAPTOP_COPY]})
        self.assertEqual(find_duplicate_assets(self.path), [[LAPTOP, LAPTOP_COPY]])

    # M17: kills ROR "key in groups" -> "key not in groups" on line 64
    def test_m17_new_key_starts_group(self):
        self.write_json({"assets": [LAPTOP, LAPTOP_COPY]})
        self.assertEqual(find_duplicate_assets(self.path), [[LAPTOP, LAPTOP_COPY]])

    # M18: kills "groups[key] = [asset]" -> "groups[key] = []" on line 67 (first asset would be lost)
    def test_m18_first_asset_kept_in_group(self):
        third = make_asset(3, "Dell Laptop")
        self.write_json({"assets": [LAPTOP, LAPTOP_COPY, third]})
        self.assertEqual(find_duplicate_assets(self.path), [[LAPTOP, LAPTOP_COPY, third]])

    # M19: kills ROR "len(group) > 1" -> "len(group) >= 1" on line 72 (single assets would be returned)
    def test_m19_single_asset_not_duplicate(self):
        self.write_json({"assets": [LAPTOP]})
        self.assertEqual(find_duplicate_assets(self.path), [])

    # M20: kills "len(group) > 1" -> "len(group) > 2" on line 72 (pairs would be missed)
    def test_m20_pair_is_duplicate(self):
        self.write_json({"assets": [LAPTOP, LAPTOP_COPY]})
        self.assertEqual(find_duplicate_assets(self.path), [[LAPTOP, LAPTOP_COPY]])


if __name__ == "__main__":
    unittest.main()