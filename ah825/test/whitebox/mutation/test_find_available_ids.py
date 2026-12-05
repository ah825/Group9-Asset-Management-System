# White-box testing: Mutation Testing
# Tool: unittest (tests), Pynguin MUTATION_ANALYSIS (Lab 9 command, results in evidence/find_available_ids)
# Each test kills one mutant: a small change to available_ids.py, named in the comment above the test.
# Operators (Lecture 9): ROR = relational operator replacement, COR = conditional operator replacement,
# AOR = arithmetic operator replacement, SVR = scalar value replacement.
# Expected result: every test passes on the real code and fails on its mutant. Actual result: all passed.
# Equivalent mutants (cannot be killed):
#   ROR "asset_id <= 0" -> "asset_id < 0" (line 46): ID 0 gets added to used_ids, but the count starts at 1,
#   so 0 is never checked, and it can never be the highest ID unless there are no positive IDs (result [] either way).
#   AOR "max(used_ids) + 1" -> "max(used_ids)" (line 57): the highest ID is always used, so leaving it out
#   of the count never changes the result.

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import src.available_ids as module
from src.available_ids import find_available_ids


class TestFindAvailableIdsMutation(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    def write_ids(self, *ids):
        self.write_json({"assets": [{"asset_id": asset_id} for asset_id in ids]})

    # M1: kills PROJECT_ROOT = None
    def test_m1_project_root_is_project_folder(self):
        self.assertTrue((module.PROJECT_ROOT / "src" / "available_ids.py").is_file())

    # M2: kills COR "and" -> "or" on line 10 (a normal path would be rejected)
    def test_m2_text_path_accepted(self):
        self.write_ids(2)
        self.assertEqual(find_available_ids(str(self.path)), [1])

    # M3: kills "not isinstance(file_path, ...)" -> "isinstance(...)" on line 10 (a set would reach open())
    def test_m3_wrong_path_type(self):
        self.assertIs(find_available_ids({"assets.json"}), False)

    # M4: kills ROR "file_path is None" -> "file_path is not None" on line 14 (default path)
    def test_m4_default_path(self):
        data_folder = Path(self.temp.name) / "data"
        data_folder.mkdir()
        (data_folder / "assets.json").write_text(json.dumps({"assets": [{"asset_id": 2}]}), encoding="utf-8")
        with patch("src.available_ids.PROJECT_ROOT", Path(self.temp.name)):
            self.assertEqual(find_available_ids(), [1])

    # M5: kills "return False" -> "return None" in "except OSError" (line 25)
    def test_m5_missing_file(self):
        self.assertIs(find_available_ids(Path(self.temp.name) / "missing.json"), False)

    # M6: kills "return False" -> "return None" in "except JSONDecodeError" (line 28)
    def test_m6_invalid_json(self):
        self.path.write_text("{invalid json}", encoding="utf-8")
        self.assertIs(find_available_ids(self.path), False)

    # M7: kills "not isinstance(data, dict)" -> "isinstance(data, dict)" on line 31
    def test_m7_data_not_dict(self):
        self.write_json([{"asset_id": 2}])
        self.assertIs(find_available_ids(self.path), False)

    # M8: kills "not isinstance(assets, list)" -> "isinstance(assets, list)" on line 34
    def test_m8_assets_not_list(self):
        self.write_json({"assets": 5})
        self.assertIs(find_available_ids(self.path), False)

    # M9: kills "continue" -> "break" on line 42 (non-dict record)
    def test_m9_skips_non_dict_record(self):
        self.write_json({"assets": ["junk", {"asset_id": 2}]})
        self.assertEqual(find_available_ids(self.path), [1])

    # M10: kills "type(asset_id) is not int" -> "type(asset_id) is int" on line 46 (valid IDs would be skipped)
    def test_m10_int_ids_used(self):
        self.write_ids(3)
        self.assertEqual(find_available_ids(self.path), [1, 2])

    # M11: kills COR "or" -> "and" on line 46 (text "x" would then crash on "<= 0")
    def test_m11_text_id_skipped(self):
        self.write_ids("x", 2)
        self.assertEqual(find_available_ids(self.path), [1])

    # M12: kills SVR "asset_id <= 0" -> "asset_id <= 1" on line 46 (ID 1 would be treated as free)
    def test_m12_id_one_is_used(self):
        self.write_ids(1, 3)
        self.assertEqual(find_available_ids(self.path), [2])

    # M13: kills "continue" -> "break" on line 47 (invalid ID)
    def test_m13_skips_invalid_id(self):
        self.write_ids(0, 2)
        self.assertEqual(find_available_ids(self.path), [1])

    # M14: kills ROR "len(used_ids) == 0" -> "len(used_ids) != 0" on line 52
    def test_m14_ids_found_not_empty(self):
        self.write_ids(2)
        self.assertEqual(find_available_ids(self.path), [1])

    # M15: kills "return []" -> "return False" on line 53 (no IDs is not an error)
    def test_m15_no_ids_returns_empty_list(self):
        self.write_json({"assets": []})
        self.assertEqual(find_available_ids(self.path), [])
        self.assertIsNot(find_available_ids(self.path), False)

    # M16: kills SVR "range(1, ...)" -> "range(0, ...)" on line 57 (0 would be listed as free)
    def test_m16_count_starts_at_one(self):
        self.write_ids(3)
        self.assertEqual(find_available_ids(self.path), [1, 2])

    # M17: kills SVR "range(1, ...)" -> "range(2, ...)" on line 57 (1 would be missed)
    def test_m17_id_one_can_be_free(self):
        self.write_ids(2)
        self.assertEqual(find_available_ids(self.path), [1])

    # M18: kills "max(used_ids)" -> "min(used_ids)" on line 57 (count would stop at the lowest ID)
    def test_m18_counts_to_highest_id(self):
        self.write_ids(1, 4)
        self.assertEqual(find_available_ids(self.path), [2, 3])

    # M19: kills ROR "number not in used_ids" -> "number in used_ids" on line 58
    def test_m19_only_unused_ids_returned(self):
        self.write_ids(1, 3)
        self.assertEqual(find_available_ids(self.path), [2])


if __name__ == "__main__":
    unittest.main()