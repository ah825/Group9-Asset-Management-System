# White-box testing: Mutation Testing
# Tool: unittest (tests), Pynguin MUTATION_ANALYSIS (Lab 9 command, results in evidence/find_unrecognised_statuses)
# Each test kills one mutant: a small change to unrecognised_statuses.py, named in the comment above the test.
# Operators (Lecture 9): ROR = relational operator replacement, COR = conditional operator replacement,
# SVR = scalar value replacement.
# Expected result: every test passes on the real code and fails on its mutant. Actual result: all passed.
# Equivalent mutant (cannot be killed):
#   ROR "standardise_status(status) is False" -> "standardise_status(status) == False" (line 52):
#   standardise_status only ever returns False or a non-empty status, so "is" and "==" always agree.

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import src.unrecognised_statuses as module
from src.unrecognised_statuses import find_unrecognised_statuses


BUSY = {"asset_id": 1, "status": "busy"}
IN_USE = {"asset_id": 2, "status": "In Use"}


class TestFindUnrecognisedStatusesMutation(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_assets(self, assets):
        self.path.write_text(json.dumps({"assets": assets}), encoding="utf-8")

    # M1: kills PROJECT_ROOT = None
    def test_m1_project_root_is_project_folder(self):
        self.assertTrue((module.PROJECT_ROOT / "src" / "unrecognised_statuses.py").is_file())

    # M2: kills COR "and" -> "or" on line 12 (a normal path would be rejected)
    def test_m2_text_path_accepted(self):
        self.write_assets([BUSY])
        self.assertEqual(find_unrecognised_statuses(str(self.path)), [BUSY])

    # M3: kills "not isinstance(file_path, ...)" -> "isinstance(...)" on line 12 (a set would reach open())
    def test_m3_wrong_path_type(self):
        self.assertIs(find_unrecognised_statuses({"assets.json"}), False)

    # M4: kills ROR "file_path is None" -> "file_path is not None" on line 16 (default path)
    def test_m4_default_path(self):
        data_folder = Path(self.temp.name) / "data"
        data_folder.mkdir()
        (data_folder / "assets.json").write_text(json.dumps({"assets": [BUSY]}), encoding="utf-8")
        with patch("src.unrecognised_statuses.PROJECT_ROOT", Path(self.temp.name)):
            self.assertEqual(find_unrecognised_statuses(), [BUSY])

    # M5: kills "return False" -> "return None" in "except OSError" (line 27)
    def test_m5_missing_file(self):
        self.assertIs(find_unrecognised_statuses(Path(self.temp.name) / "missing.json"), False)

    # M6: kills "return False" -> "return None" in "except JSONDecodeError" (line 30)
    def test_m6_invalid_json(self):
        self.path.write_text("{invalid json}", encoding="utf-8")
        self.assertIs(find_unrecognised_statuses(self.path), False)

    # M7: kills "not isinstance(data, dict)" -> "isinstance(data, dict)" on line 33
    def test_m7_data_not_dict(self):
        self.path.write_text(json.dumps([BUSY]), encoding="utf-8")
        self.assertIs(find_unrecognised_statuses(self.path), False)

    # M8: kills "not isinstance(assets, list)" -> "isinstance(assets, list)" on line 36
    def test_m8_assets_not_list(self):
        self.path.write_text(json.dumps({"assets": 5}), encoding="utf-8")
        self.assertIs(find_unrecognised_statuses(self.path), False)

    # M9: kills "continue" -> "break" on line 43 (non-dict record)
    def test_m9_skips_non_dict_record(self):
        self.write_assets(["junk", BUSY])
        self.assertEqual(find_unrecognised_statuses(self.path), [BUSY])

    # M10: kills SVR "asset.get('status')" -> "asset.get('Status')" on line 45 (no status would ever be found)
    def test_m10_reads_status_field(self):
        self.write_assets([BUSY])
        self.assertEqual(find_unrecognised_statuses(self.path), [BUSY])

    # M11: kills "not isinstance(status, str)" -> "isinstance(status, str)" on line 48 (text statuses skipped)
    def test_m11_text_status_checked(self):
        self.write_assets([IN_USE, BUSY])
        self.assertEqual(find_unrecognised_statuses(self.path), [BUSY])

    # M12: kills "continue" -> "break" on line 49 (status not text)
    def test_m12_skips_status_not_text(self):
        self.write_assets([{"asset_id": 3, "status": 5}, BUSY])
        self.assertEqual(find_unrecognised_statuses(self.path), [BUSY])

    # M13: kills ROR "is False" -> "is not False" on line 52 (recognised statuses would be returned)
    def test_m13_recognised_not_returned(self):
        self.write_assets([IN_USE])
        self.assertEqual(find_unrecognised_statuses(self.path), [])

    # M14: kills "unrecognised.append(asset)" -> "unrecognised.append(status)" on line 53 (whole asset returned)
    def test_m14_whole_asset_returned(self):
        self.write_assets([{"asset_id": 5, "name": "Desk", "status": "Lost"}])
        self.assertEqual(find_unrecognised_statuses(self.path), [{"asset_id": 5, "name": "Desk", "status": "Lost"}])

    # M15: kills "return unrecognised" -> "return []" on line 55
    def test_m15_list_returned(self):
        self.write_assets([IN_USE, BUSY, {"asset_id": 3, "status": "gone"}])
        self.assertEqual(find_unrecognised_statuses(self.path), [BUSY, {"asset_id": 3, "status": "gone"}])


if __name__ == "__main__":
    unittest.main()