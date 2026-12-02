# White-box testing: Condition Testing
# Tool: unittest
# Each condition in edit_asset is made True and False at least once.
# Each error type listed in an except is treated as its own condition.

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


class TestEditAssetCondition(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    def read_assets(self):
        return json.loads(self.path.read_text(encoding="utf-8"))["assets"]

    # C1: not valid -> True
    def test_c1_invalid_asset_true(self):
        self.write_json({"assets": [DESK]})
        self.assertIs(edit_asset(dict(DESK, name=""), self.path), False)

    # C1: not valid -> False
    def test_c1_valid_asset_false(self):
        self.write_json({"assets": [DESK]})
        self.assertIs(edit_asset(NEW_DESK, self.path), True)

    # C2: file_path is None -> True (default path, PROJECT_ROOT patched to temp folder)
    def test_c2_default_path_true(self):
        data_folder = Path(self.temp.name) / "data"
        data_folder.mkdir()
        default_file = data_folder / "assets.json"
        default_file.write_text(json.dumps({"assets": [DESK]}), encoding="utf-8")
        with patch("src.edit_asset.PROJECT_ROOT", Path(self.temp.name)):
            self.assertIs(edit_asset(NEW_DESK), True)
        self.assertEqual(json.loads(default_file.read_text())["assets"], [NEW_DESK])

    # C2: file_path is None -> False
    def test_c2_custom_path_false(self):
        self.write_json({"assets": [DESK]})
        self.assertIs(edit_asset(NEW_DESK, self.path), True)
        self.assertEqual(self.read_assets(), [NEW_DESK])

    # C3: item['asset_id'] == asset['asset_id'] -> False then True (match is second)
    def test_c3_id_match_false_then_true(self):
        self.write_json({"assets": [LAPTOP, DESK]})
        self.assertIs(edit_asset(NEW_DESK, self.path), True)
        self.assertEqual(self.read_assets(), [LAPTOP, NEW_DESK])

    # C3 -> always False, C4: not found_asset -> True
    def test_c4_not_found_true(self):
        self.write_json({"assets": [LAPTOP]})
        self.assertIs(edit_asset(NEW_DESK, self.path), False)
        self.assertEqual(self.read_assets(), [LAPTOP])

    # C4: not found_asset -> False
    def test_c4_found_false(self):
        self.write_json({"assets": [DESK]})
        self.assertIs(edit_asset(NEW_DESK, self.path), True)

    # C5: read except, OSError -> True (missing file)
    def test_c5_os_error_true(self):
        self.assertIs(edit_asset(NEW_DESK, Path(self.temp.name) / "missing.json"), False)

    # C6: read except, JSONDecodeError -> True
    def test_c6_json_error_true(self):
        self.path.write_text("{invalid json}", encoding="utf-8")
        self.assertIs(edit_asset(NEW_DESK, self.path), False)

    # C7: read except, AttributeError -> True (file is a list, has no .get)
    def test_c7_attribute_error_true(self):
        self.write_json([DESK])
        self.assertIs(edit_asset(NEW_DESK, self.path), False)

    # C8: read except, TypeError -> True (assets is not a list)
    def test_c8_type_error_true(self):
        self.write_json({"assets": 5})
        self.assertIs(edit_asset(NEW_DESK, self.path), False)

    # C9: read except, KeyError -> True (record has no asset_id)
    def test_c9_key_error_true(self):
        self.write_json({"assets": [{"name": "Chair"}]})
        self.assertIs(edit_asset(NEW_DESK, self.path), False)

    # C5-C9: no read error -> all False
    def test_c5_to_c9_no_read_error_false(self):
        self.write_json({"assets": [DESK]})
        self.assertIs(edit_asset(NEW_DESK, self.path), True)

    # C10: write except, OSError -> True (os.replace fails)
    def test_c10_write_os_error_true(self):
        self.write_json({"assets": [DESK]})
        with patch("src.edit_asset.os.replace", side_effect=OSError):
            self.assertIs(edit_asset(NEW_DESK, self.path), False)
        self.assertEqual(self.read_assets(), [DESK])

    # C11: write except, TypeError -> True (json.dump fails)
    def test_c11_write_type_error_true(self):
        self.write_json({"assets": [DESK]})
        with patch("src.edit_asset.json.dump", side_effect=TypeError):
            self.assertIs(edit_asset(NEW_DESK, self.path), False)
        self.assertEqual(self.read_assets(), [DESK])

    # C12: write except, ValueError -> True (json.dump fails)
    def test_c12_write_value_error_true(self):
        self.write_json({"assets": [DESK]})
        with patch("src.edit_asset.json.dump", side_effect=ValueError):
            self.assertIs(edit_asset(NEW_DESK, self.path), False)
        self.assertEqual(self.read_assets(), [DESK])

    # C13: temp_path is not None -> False (temp file could not be created)
    def test_c13_temp_path_none_false(self):
        self.write_json({"assets": [DESK]})
        with patch("src.edit_asset.tempfile.NamedTemporaryFile", side_effect=OSError):
            self.assertIs(edit_asset(NEW_DESK, self.path), False)
        self.assertEqual(self.read_assets(), [DESK])

    # C13: temp_path is not None -> True, C14: unlink except, OSError -> False
    def test_c13_temp_path_set_true(self):
        self.write_json({"assets": [DESK]})
        self.assertIs(edit_asset(NEW_DESK, self.path), True)
        self.assertEqual(list(Path(self.temp.name).iterdir()), [self.path])

    # C14: unlink except, OSError -> True (cleanup fails, edit still saved)
    def test_c14_unlink_error_true(self):
        self.write_json({"assets": [DESK]})
        with patch("src.edit_asset.Path.unlink", side_effect=OSError):
            self.assertIs(edit_asset(NEW_DESK, self.path), True)
        self.assertEqual(self.read_assets(), [NEW_DESK])


if __name__ == "__main__":
    unittest.main()