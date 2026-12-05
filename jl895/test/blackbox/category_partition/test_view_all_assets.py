# black box testing - category partition
# test cases come from the spec in view_all_assets.txt

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.view_all_assets import view_all_assets

LAPTOP = {"asset_id": 3, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
DESK = {"asset_id": 1, "name": "Standing Desk", "category": "Furniture",
        "value": 120.0, "status": "In Use", "location": "Office"}
MONITOR = {"asset_id": 2, "name": "Monitor", "category": "Electronics",
           "value": 200.0, "status": "In Use", "location": "Warehouse"}
CHAIR = {"asset_id": 4, "name": "Chair", "category": "Furniture",
         "value": 60.0, "status": "Available", "location": "Warehouse"}

ASSETS = [LAPTOP, DESK, MONITOR, CHAIR]


class TestViewAllAssetsCategoryPartition(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_json({"assets": ASSETS})

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # combined cases, the file exists and every record is valid

    # TC1 - number field, lowest first
    def test_tc1_number_ascending(self):
        result = view_all_assets("value", False, self.path)
        self.assertEqual(result, [CHAIR, DESK, MONITOR, LAPTOP])

    # TC2 - number field, highest first
    def test_tc2_number_descending(self):
        result = view_all_assets("value", True, self.path)
        self.assertEqual(result, [LAPTOP, MONITOR, DESK, CHAIR])

    # TC3 - text field, a to z
    def test_tc3_text_ascending(self):
        result = view_all_assets("name", False, self.path)
        self.assertEqual(result, [CHAIR, LAPTOP, MONITOR, DESK])

    # TC4 - text field, z to a
    def test_tc4_text_descending(self):
        result = view_all_assets("name", True, self.path)
        self.assertEqual(result, [DESK, MONITOR, LAPTOP, CHAIR])

    # single cases

    # TC5 - no sort field given so it sorts by asset id
    def test_tc5_sort_field_not_given(self):
        self.assertEqual(view_all_assets(file_path=self.path), [DESK, MONITOR, LAPTOP, CHAIR])

    # TC6 - no file path given so it uses the default file
    def test_tc6_default_path(self):
        root = Path(self.temp.name)
        (root / "data").mkdir()
        (root / "data" / "assets.json").write_text(json.dumps({"assets": [DESK]}), encoding="utf-8")
        with patch("src.view_all_assets.PROJECT_ROOT", root):
            self.assertEqual(view_all_assets(), [DESK])

    # TC7 - file has an empty assets list
    def test_tc7_empty_assets_list(self):
        self.write_json({"assets": []})
        self.assertEqual(view_all_assets(file_path=self.path), [])

    # TC8 - some of the records arent dictionaries so they get skipped
    def test_tc8_record_not_dictionary(self):
        self.write_json({"assets": ["not an asset", LAPTOP, 5]})
        self.assertEqual(view_all_assets(file_path=self.path), [LAPTOP])

    # TC9 - record is missing the sort field so it goes at the end
    def test_tc9_sort_field_missing(self):
        box = {"name": "Box"}
        self.write_json({"assets": [box, LAPTOP, DESK]})
        self.assertEqual(view_all_assets(file_path=self.path), [DESK, LAPTOP, box])

    # TC10 - record has text instead of a number so it goes at the end
    def test_tc10_number_field_not_number(self):
        bad = dict(MONITOR, value="200")
        self.write_json({"assets": [bad, LAPTOP, DESK]})
        self.assertEqual(view_all_assets("value", False, self.path), [DESK, LAPTOP, bad])

    # TC11 - record value is infinity or nan so it goes at the end
    def test_tc11_number_field_infinity_or_nan(self):
        for number in (float("inf"), float("nan")):
            self.write_json({"assets": [dict(MONITOR, value=number), LAPTOP, DESK]})
            result = view_all_assets("value", False, self.path)
            self.assertEqual([asset["name"] for asset in result], ["Standing Desk", "Dell Laptop", "Monitor"])

    # TC12 - record has a number instead of text so it goes at the end
    def test_tc12_text_field_not_string(self):
        bad = dict(MONITOR, name=5)
        self.write_json({"assets": [bad, DESK, LAPTOP]})
        self.assertEqual(view_all_assets("name", False, self.path), [LAPTOP, DESK, bad])

    # TC13 - record has only spaces so it goes at the end, even when descending
    def test_tc13_text_field_blank(self):
        bad = dict(MONITOR, name="   ")
        self.write_json({"assets": [bad, LAPTOP, DESK]})
        self.assertEqual(view_all_assets("name", True, self.path), [DESK, LAPTOP, bad])

    # TC14 - capitals and spaces around the text dont change the order
    def test_tc14_different_capitals_and_spaces(self):
        lower = dict(MONITOR, name="  eraser ")
        self.write_json({"assets": [DESK, lower, LAPTOP]})
        self.assertEqual(view_all_assets("name", False, self.path), [LAPTOP, lower, DESK])

    # TC15 - same value so they stay in the order they are in the file
    def test_tc15_same_sort_value(self):
        self.assertEqual(view_all_assets("status", False, self.path), [LAPTOP, CHAIR, DESK, MONITOR])

    # error cases, these should all return False

    # TC16 - sort field doesnt exist
    def test_tc16_unknown_sort_field(self):
        self.assertIs(view_all_assets("colour", False, self.path), False)

    # TC17 - sort field isnt a string
    def test_tc17_sort_field_not_string(self):
        self.assertIs(view_all_assets(5, False, self.path), False)

    # TC18 - order isnt a boolean
    def test_tc18_order_not_boolean(self):
        self.assertIs(view_all_assets("name", "yes", self.path), False)

    # TC19 - file doesnt exist
    def test_tc19_file_missing(self):
        missing = Path(self.temp.name) / "missing.json"
        self.assertIs(view_all_assets(file_path=missing), False)

    # TC20 - path is a folder not a file
    def test_tc20_path_is_directory(self):
        self.assertIs(view_all_assets(file_path=self.temp.name), False)

    # TC21 - path isnt a string or Path
    def test_tc21_path_not_text_or_path(self):
        self.assertIs(view_all_assets(file_path=123), False)

    # TC22 - file has invalid json
    def test_tc22_invalid_json(self):
        self.path.write_text("{not valid json", encoding="utf-8")
        self.assertIs(view_all_assets(file_path=self.path), False)

    # TC23 - file isnt utf-8 text
    def test_tc23_not_utf8(self):
        self.path.write_bytes(b"\xff\xfe\xfa")
        self.assertIs(view_all_assets(file_path=self.path), False)

    # TC24 - json is a list instead of an object
    def test_tc24_json_not_object(self):
        self.write_json([LAPTOP, DESK])
        self.assertIs(view_all_assets(file_path=self.path), False)

    # TC25 - no assets key in the file
    def test_tc25_missing_assets_key(self):
        self.write_json({"items": [LAPTOP]})
        self.assertIs(view_all_assets(file_path=self.path), False)

    # TC26 - assets isnt a list
    def test_tc26_assets_not_list(self):
        self.write_json({"assets": "Dell Laptop"})
        self.assertIs(view_all_assets(file_path=self.path), False)


if __name__ == "__main__":
    unittest.main()