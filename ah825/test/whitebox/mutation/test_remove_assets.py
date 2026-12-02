# White-box testing: Mutation Testing
# Tool: unittest (tests), Pynguin MUTATION_ANALYSIS

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.remove_asset import remove_asset


LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture",
        "value": 120.0, "status": "In use", "location": "Office"}


class TestRemoveAssetMutation(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def read_text(self):
        return self.path.read_text(encoding="utf-8")

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    def read_assets(self):
        return json.loads(self.read_text())["assets"]

    # M1: kills ROR "assetId <= 0" -> "assetId < 0"
    # ID 0 is rejected even if a record with asset_id 0 is in the file
    def test_m1_zero_id_rejected_even_if_in_file(self):
        zero = dict(LAPTOP, asset_id=0)
        self.write_json({"assets": [zero, DESK]})
        before = self.read_text()
        self.assertIs(remove_asset(0, self.path), False)
        self.assertEqual(self.read_text(), before)

    # M2: kills break -> continue
    # Only the first asset with a matching ID is removed, the loop stops there
    def test_m2_break_stops_at_first_match(self):
        duplicate = dict(DESK, name="Old Desk")
        self.write_json({"assets": [DESK, LAPTOP, duplicate]})
        self.assertIs(remove_asset(2, self.path), True)
        self.assertEqual(self.read_assets(), [LAPTOP, duplicate])

    # M3: kills indent=4 -> indent=5
    # The file is written with 4-space indentation, the same as save_asset
    def test_m3_file_written_with_indent_4(self):
        self.write_json({"assets": [LAPTOP, DESK]})
        self.assertIs(remove_asset(1, self.path), True)
        self.assertEqual(self.read_text(), json.dumps({"assets": [DESK]}, indent=4))

    # M4: kills COR "or" -> "and" on the ID check (text "1" would then crash on "<= 0")
    def test_m4_id_not_int(self):
        self.write_json({"assets": [LAPTOP]})
        self.assertIs(remove_asset("1", self.path), False)
        self.assertEqual(self.read_assets(), [LAPTOP])

    # M5: kills ROR "file_path is None" -> "file_path is not None" (default path)
    def test_m5_default_path(self):
        data_folder = Path(self.temp.name) / "data"
        data_folder.mkdir()
        default_file = data_folder / "assets.json"
        default_file.write_text(json.dumps({"assets": [LAPTOP, DESK]}), encoding="utf-8")
        with patch("src.remove_asset.PROJECT_ROOT", Path(self.temp.name)):
            self.assertIs(remove_asset(1), True)
        self.assertEqual(json.loads(default_file.read_text())["assets"], [DESK])

    # M6: kills ROR "==" -> "!=" in the ID match (the wrong asset would be removed)
    def test_m6_only_matching_id_removed(self):
        self.write_json({"assets": [LAPTOP, DESK]})
        self.assertIs(remove_asset(2, self.path), True)
        self.assertEqual(self.read_assets(), [LAPTOP])

    # M7: kills "if not found_asset" -> "if found_asset" (a missing ID would still save)
    def test_m7_id_not_found(self):
        self.write_json({"assets": [LAPTOP]})
        self.assertIs(remove_asset(2, self.path), False)
        self.assertEqual(self.read_assets(), [LAPTOP])

    # M8: kills "return False" -> "return True" in the read except
    def test_m8_invalid_json(self):
        self.path.write_text("{invalid json}", encoding="utf-8")
        self.assertIs(remove_asset(1, self.path), False)

    # M9: kills "return False" -> "return True" in the write except
    def test_m9_write_fails(self):
        self.write_json({"assets": [LAPTOP]})
        with patch("src.remove_asset.os.replace", side_effect=OSError):
            self.assertIs(remove_asset(1, self.path), False)
        self.assertEqual(self.read_assets(), [LAPTOP])

    # M10: kills "pass" -> "raise" in the cleanup except (a cleanup error must not crash the removal)
    def test_m10_cleanup_fails(self):
        self.write_json({"assets": [LAPTOP, DESK]})
        with patch("src.remove_asset.Path.unlink", side_effect=OSError):
            self.assertIs(remove_asset(1, self.path), True)
        self.assertEqual(self.read_assets(), [DESK])


if __name__ == "__main__":
    unittest.main()