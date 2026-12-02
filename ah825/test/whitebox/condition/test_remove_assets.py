# White-box testing: Condition Testing
# Tool: unittest
# Each condition in remove_asset is made True and False at least once.
# Each error type listed in an except is treated as its own condition.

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


class TestRemoveAssetCondition(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    def read_assets(self):
        return json.loads(self.path.read_text(encoding="utf-8"))["assets"]

    # C1: type(assetId) is not int -> True
    def test_c1_not_int_true(self):
        self.write_json({"assets": [LAPTOP]})
        self.assertIs(remove_asset("1", self.path), False)

    # C1 -> True for a bool (type of True is bool, not int)
    def test_c1_bool_true(self):
        self.write_json({"assets": [LAPTOP]})
        self.assertIs(remove_asset(True, self.path), False)

    # C1 -> False, C2: assetId <= 0 -> True
    def test_c2_not_positive_true(self):
        self.write_json({"assets": [LAPTOP]})
        self.assertIs(remove_asset(0, self.path), False)

    # C1 -> False, C2: assetId <= 0 -> False
    def test_c1_c2_valid_id_false(self):
        self.write_json({"assets": [LAPTOP]})
        self.assertIs(remove_asset(1, self.path), True)

    # C3: file_path is None -> True (default path, PROJECT_ROOT patched to temp folder)
    def test_c3_default_path_true(self):
        data_folder = Path(self.temp.name) / "data"
        data_folder.mkdir()
        default_file = data_folder / "assets.json"
        default_file.write_text(json.dumps({"assets": [LAPTOP, DESK]}), encoding="utf-8")
        with patch("src.remove_asset.PROJECT_ROOT", Path(self.temp.name)):
            self.assertIs(remove_asset(1), True)
        self.assertEqual(json.loads(default_file.read_text())["assets"], [DESK])

    # C3: file_path is None -> False
    def test_c3_custom_path_false(self):
        self.write_json({"assets": [LAPTOP, DESK]})
        self.assertIs(remove_asset(1, self.path), True)
        self.assertEqual(self.read_assets(), [DESK])

    # C4: item['asset_id'] == assetId -> False then True (match is second)
    def test_c4_id_match_false_then_true(self):
        self.write_json({"assets": [LAPTOP, DESK]})
        self.assertIs(remove_asset(2, self.path), True)
        self.assertEqual(self.read_assets(), [LAPTOP])

    # C4 -> always False, C5: not found_asset -> True
    def test_c5_not_found_true(self):
        self.write_json({"assets": [LAPTOP]})
        self.assertIs(remove_asset(2, self.path), False)
        self.assertEqual(self.read_assets(), [LAPTOP])

    # C5: not found_asset -> False
    def test_c5_found_false(self):
        self.write_json({"assets": [LAPTOP]})
        self.assertIs(remove_asset(1, self.path), True)

    # C6: read except, OSError -> True (missing file)
    def test_c6_os_error_true(self):
        self.assertIs(remove_asset(1, Path(self.temp.name) / "missing.json"), False)

    # C7: read except, JSONDecodeError -> True
    def test_c7_json_error_true(self):
        self.path.write_text("{invalid json}", encoding="utf-8")
        self.assertIs(remove_asset(1, self.path), False)

    # C8: read except, AttributeError -> True (file is a list, has no .get)
    def test_c8_attribute_error_true(self):
        self.write_json([LAPTOP])
        self.assertIs(remove_asset(1, self.path), False)

    # C9: read except, TypeError -> True (assets is not a list)
    def test_c9_type_error_true(self):
        self.write_json({"assets": 5})
        self.assertIs(remove_asset(1, self.path), False)

    # C10: read except, KeyError -> True (record has no asset_id)
    def test_c10_key_error_true(self):
        self.write_json({"assets": [{"name": "Chair"}]})
        self.assertIs(remove_asset(1, self.path), False)

    # C6-C10: no read error -> all False
    def test_c6_to_c10_no_read_error_false(self):
        self.write_json({"assets": [LAPTOP]})
        self.assertIs(remove_asset(1, self.path), True)

    # C11: write except, OSError -> True (os.replace fails)
    def test_c11_write_os_error_true(self):
        self.write_json({"assets": [LAPTOP]})
        with patch("src.remove_asset.os.replace", side_effect=OSError):
            self.assertIs(remove_asset(1, self.path), False)
        self.assertEqual(self.read_assets(), [LAPTOP])

    # C12: write except, TypeError -> True (json.dump fails)
    def test_c12_write_type_error_true(self):
        self.write_json({"assets": [LAPTOP]})
        with patch("src.remove_asset.json.dump", side_effect=TypeError):
            self.assertIs(remove_asset(1, self.path), False)
        self.assertEqual(self.read_assets(), [LAPTOP])

    # C13: write except, ValueError -> True (json.dump fails)
    def test_c13_write_value_error_true(self):
        self.write_json({"assets": [LAPTOP]})
        with patch("src.remove_asset.json.dump", side_effect=ValueError):
            self.assertIs(remove_asset(1, self.path), False)
        self.assertEqual(self.read_assets(), [LAPTOP])

    # C14: temp_path is not None -> False (temp file could not be created)
    def test_c14_temp_path_none_false(self):
        self.write_json({"assets": [LAPTOP]})
        with patch("src.remove_asset.tempfile.NamedTemporaryFile", side_effect=OSError):
            self.assertIs(remove_asset(1, self.path), False)
        self.assertEqual(self.read_assets(), [LAPTOP])

    # C14: temp_path is not None -> True, C15: unlink except, OSError -> False
    def test_c14_temp_path_set_true(self):
        self.write_json({"assets": [LAPTOP]})
        self.assertIs(remove_asset(1, self.path), True)
        self.assertEqual(list(Path(self.temp.name).iterdir()), [self.path])

    # C15: unlink except, OSError -> True (cleanup fails, removal still saved)
    def test_c15_unlink_error_true(self):
        self.write_json({"assets": [LAPTOP, DESK]})
        with patch("src.remove_asset.Path.unlink", side_effect=OSError):
            self.assertIs(remove_asset(1, self.path), True)
        self.assertEqual(self.read_assets(), [DESK])


if __name__ == "__main__":
    unittest.main()