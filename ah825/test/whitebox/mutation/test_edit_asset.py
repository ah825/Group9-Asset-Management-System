# White-box testing: Mutation Testing
# Tool: unittest (tests), Pynguin MUTATION_ANALYSIS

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


class TestEditAssetMutation(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    def read_assets(self):
        return json.loads(self.path.read_text(encoding="utf-8"))["assets"]

    # M1: kills break -> continue
    # Only the first asset with a matching ID is edited, the loop stops there
    def test_m1_break_stops_at_first_match(self):
        duplicate = dict(DESK, name="Old Desk")
        self.write_json({"assets": [DESK, duplicate]})
        self.assertIs(edit_asset(NEW_DESK, self.path), True)
        self.assertEqual(self.read_assets(), [NEW_DESK, duplicate])

    # M2: kills indent=4 -> indent=5
    # The file is written with 4-space indentation, the same as save_asset
    def test_m2_file_written_with_indent_4(self):
        self.write_json({"assets": [DESK]})
        self.assertIs(edit_asset(NEW_DESK, self.path), True)
        expected = json.dumps({"assets": [NEW_DESK]}, indent=4)
        self.assertEqual(self.path.read_text(encoding="utf-8"), expected)

    # M3: kills "if not valid" -> "if valid" (an invalid asset would be saved)
    def test_m3_invalid_asset_rejected(self):
        self.write_json({"assets": [DESK]})
        self.assertIs(edit_asset(dict(DESK, value=-1), self.path), False)
        self.assertEqual(self.read_assets(), [DESK])

    # M4: kills ROR "file_path is None" -> "file_path is not None" (default path)
    def test_m4_default_path(self):
        data_folder = Path(self.temp.name) / "data"
        data_folder.mkdir()
        default_file = data_folder / "assets.json"
        default_file.write_text(json.dumps({"assets": [DESK]}), encoding="utf-8")
        with patch("src.edit_asset.PROJECT_ROOT", Path(self.temp.name)):
            self.assertIs(edit_asset(NEW_DESK), True)
        self.assertEqual(json.loads(default_file.read_text())["assets"], [NEW_DESK])

    # M5: kills ROR "==" -> "!=" in the ID match (the wrong asset would be replaced)
    def test_m5_only_matching_id_replaced(self):
        self.write_json({"assets": [LAPTOP, DESK]})
        self.assertIs(edit_asset(NEW_DESK, self.path), True)
        self.assertEqual(self.read_assets(), [LAPTOP, NEW_DESK])

    # M6: kills "if not found_asset" -> "if found_asset" (a missing ID would still save)
    def test_m6_id_not_found(self):
        self.write_json({"assets": [LAPTOP]})
        self.assertIs(edit_asset(NEW_DESK, self.path), False)
        self.assertEqual(self.read_assets(), [LAPTOP])

    # M7: kills "return False" -> "return True" in the read except
    def test_m7_invalid_json(self):
        self.path.write_text("{invalid json}", encoding="utf-8")
        self.assertIs(edit_asset(NEW_DESK, self.path), False)

    # M8: kills "return False" -> "return True" in the write except
    def test_m8_write_fails(self):
        self.write_json({"assets": [DESK]})
        with patch("src.edit_asset.os.replace", side_effect=OSError):
            self.assertIs(edit_asset(NEW_DESK, self.path), False)
        self.assertEqual(self.read_assets(), [DESK])

    # M9: kills "pass" -> "raise" in the cleanup except (a cleanup error must not crash the edit)
    def test_m9_cleanup_fails(self):
        self.write_json({"assets": [DESK]})
        with patch("src.edit_asset.Path.unlink", side_effect=OSError):
            self.assertIs(edit_asset(NEW_DESK, self.path), True)
        self.assertEqual(self.read_assets(), [NEW_DESK])


if __name__ == "__main__":
    unittest.main()