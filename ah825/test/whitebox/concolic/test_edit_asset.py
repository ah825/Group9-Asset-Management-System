# White-box testing: Concolic Testing
# Tool: unittest
# Start from one concrete input, record its path condition (PC), then negate one
# condition at a time (last first) and pick a new input that satisfies the new PC.
# Symbols: a = edited asset, p = file_path, D = data in file, A = D["assets"]

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.edit_asset import edit_asset


LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture",
        "value": 120.0, "status": "In use", "location": "Office"}
NEW_DESK = dict(DESK, name="Standing Desk")
NEW_LAPTOP = dict(LAPTOP, name="Acer Laptop")


class TestEditAssetConcolic(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    def read_assets(self):
        return json.loads(self.path.read_text(encoding="utf-8"))["assets"]

    # Run 1 (initial concrete input): a = NEW_DESK, A = [LAPTOP, DESK]
    # PC: valid(a) ∧ p ≠ None ∧ file opens ∧ valid JSON ∧ dict(D) ∧ list(A)
    #     ∧ A[0] has asset_id ∧ A[0].id ≠ a.id ∧ A[1].id = a.id ∧ write ok ∧ cleanup ok
    def test_run1_initial_edit_second_asset(self):
        self.write_json({"assets": [LAPTOP, DESK]})
        self.assertIs(edit_asset(NEW_DESK, self.path), True)
        self.assertEqual(self.read_assets(), [LAPTOP, NEW_DESK])

    # Run 2: negate cleanup ok -> deleting the temp file raises OSError (edit still saved)
    def test_run2_cleanup_fails(self):
        self.write_json({"assets": [LAPTOP, DESK]})
        with patch("src.edit_asset.Path.unlink", side_effect=OSError):
            self.assertIs(edit_asset(NEW_DESK, self.path), True)
        self.assertEqual(self.read_assets(), [LAPTOP, NEW_DESK])

    # Run 3: negate write ok -> os.replace raises OSError
    def test_run3_write_fails(self):
        self.write_json({"assets": [LAPTOP, DESK]})
        with patch("src.edit_asset.os.replace", side_effect=OSError):
            self.assertIs(edit_asset(NEW_DESK, self.path), False)
        self.assertEqual(self.read_assets(), [LAPTOP, DESK])

    # Run 4: negate A[1].id = a.id -> no asset in A has a.id
    def test_run4_id_not_found(self):
        self.write_json({"assets": [LAPTOP, DESK]})
        self.assertIs(edit_asset(dict(DESK, asset_id=99), self.path), False)
        self.assertEqual(self.read_assets(), [LAPTOP, DESK])

    # Run 5: negate A[0].id ≠ a.id -> the first asset matches
    def test_run5_first_asset_matches(self):
        self.write_json({"assets": [LAPTOP, DESK]})
        self.assertIs(edit_asset(NEW_LAPTOP, self.path), True)
        self.assertEqual(self.read_assets(), [NEW_LAPTOP, DESK])

    # Run 6: negate A[0] has asset_id -> A[0] = {"name": "Chair"} (KeyError)
    def test_run6_record_no_asset_id(self):
        self.write_json({"assets": [{"name": "Chair"}, DESK]})
        self.assertIs(edit_asset(NEW_DESK, self.path), False)

    # Run 7: A[0] is not a dictionary -> A[0] = "junk" (TypeError)
    def test_run7_record_not_dict(self):
        self.write_json({"assets": ["junk", DESK]})
        self.assertIs(edit_asset(NEW_DESK, self.path), False)

    # Run 8: negate len(A) ≥ 1 -> A = [] (loop never runs, nothing found)
    def test_run8_empty_assets(self):
        self.write_json({"assets": []})
        self.assertIs(edit_asset(NEW_DESK, self.path), False)

    # Run 9: negate list(A) -> A = 5
    def test_run9_assets_not_list(self):
        self.write_json({"assets": 5})
        self.assertIs(edit_asset(NEW_DESK, self.path), False)

    # Run 10: negate dict(D) -> D = [LAPTOP, DESK]
    def test_run10_data_not_dict(self):
        self.write_json([LAPTOP, DESK])
        self.assertIs(edit_asset(NEW_DESK, self.path), False)

    # Run 11: negate valid JSON -> file contains "{invalid json}"
    def test_run11_invalid_json(self):
        self.path.write_text("{invalid json}", encoding="utf-8")
        self.assertIs(edit_asset(NEW_DESK, self.path), False)

    # Run 12: negate file opens -> p points to a missing file
    def test_run12_missing_file(self):
        missing = Path(self.temp.name) / "missing.json"
        self.assertIs(edit_asset(NEW_DESK, missing), False)

    # Run 13: negate p ≠ None -> p = None (default path, PROJECT_ROOT patched to temp folder)
    def test_run13_default_path(self):
        data_folder = Path(self.temp.name) / "data"
        data_folder.mkdir()
        default_file = data_folder / "assets.json"
        default_file.write_text(json.dumps({"assets": [LAPTOP, DESK]}), encoding="utf-8")
        with patch("src.edit_asset.PROJECT_ROOT", Path(self.temp.name)):
            self.assertIs(edit_asset(NEW_DESK), True)
        self.assertEqual(json.loads(default_file.read_text())["assets"], [LAPTOP, NEW_DESK])

    # Run 14: negate valid(a) -> a has a negative value
    def test_run14_invalid_asset(self):
        self.write_json({"assets": [LAPTOP, DESK]})
        self.assertIs(edit_asset(dict(DESK, value=-5), self.path), False)
        self.assertEqual(self.read_assets(), [LAPTOP, DESK])


if __name__ == "__main__":
    unittest.main()