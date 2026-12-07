# black box testing - category partition
# test cases come from the spec in search_assets.txt

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.search_assets import search_assets

LAPTOP = {"asset_id": 3, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
DESK = {"asset_id": 1, "name": "Standing Desk", "category": "Furniture",
        "value": 120.0, "status": "In Use", "location": "Office"}
MONITOR = {"asset_id": 2, "name": "Dell Monitor", "category": "Electronics",
           "value": 200.0, "status": "In Use", "location": "Warehouse"}
CHAIR = {"asset_id": 4, "name": "Office Chair", "category": "Furniture",
         "value": 60.0, "status": "Available", "location": "Warehouse"}

ASSETS = [LAPTOP, DESK, MONITOR, CHAIR]


class TestSearchAssetsCategoryPartition(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_json({"assets": ASSETS})

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # combined cases, the file exists and every record is valid

    # TC1 - name, part of a name, one match
    def test_tc1_part_of_name_one_match(self):
        self.assertEqual(search_assets("chair", "name", self.path), [CHAIR])

    # TC2 - name, part of a name, more than one match
    def test_tc2_part_of_name_more_than_one(self):
        self.assertEqual(search_assets("dell", "name", self.path), [LAPTOP, MONITOR])

    # TC3 - name, part of a name, no match
    def test_tc3_part_of_name_no_match(self):
        self.assertEqual(search_assets("sofa", "name", self.path), [])

    # TC4 - name, whole name, one match
    def test_tc4_whole_name_one_match(self):
        self.assertEqual(search_assets("Standing Desk", "name", self.path), [DESK])

    # TC5 - name, whole name, more than one match
    def test_tc5_whole_name_more_than_one(self):
        spare = dict(LAPTOP, asset_id=5)
        self.write_json({"assets": [LAPTOP, DESK, spare]})
        self.assertEqual(search_assets("Dell Laptop", "name", self.path), [LAPTOP, spare])

    # TC6 - name, whole name, no match
    def test_tc6_whole_name_no_match(self):
        self.assertEqual(search_assets("Dell Laptop Pro", "name", self.path), [])

    # TC7 - asset id, positive whole number, one match
    def test_tc7_id_one_match(self):
        self.assertEqual(search_assets("2", "asset_id", self.path), [MONITOR])

    # TC8 - asset id, positive whole number, no match
    def test_tc8_id_no_match(self):
        self.assertEqual(search_assets("9", "asset_id", self.path), [])

    # single cases

    # TC9 - no search field given so it searches by name
    def test_tc9_search_field_not_given(self):
        self.assertEqual(search_assets("desk", file_path=self.path), [DESK])

    # TC10 - capitals and extra spaces in the search are ignored
    def test_tc10_different_capitals_and_spaces(self):
        self.assertEqual(search_assets("  dELL   laP ", "name", self.path), [LAPTOP])

    # TC11 - no file path given so it uses the default file
    def test_tc11_default_path(self):
        root = Path(self.temp.name)
        (root / "data").mkdir()
        (root / "data" / "assets.json").write_text(json.dumps({"assets": [DESK]}), encoding="utf-8")
        with patch("src.search_assets.PROJECT_ROOT", root):
            self.assertEqual(search_assets("desk"), [DESK])

    # TC12 - file has an empty assets list
    def test_tc12_empty_assets_list(self):
        self.write_json({"assets": []})
        self.assertEqual(search_assets("desk", "name", self.path), [])

    # TC13 - some of the records arent dictionaries so they get skipped
    def test_tc13_record_not_dictionary(self):
        self.write_json({"assets": ["Dell Laptop", LAPTOP, 5]})
        self.assertEqual(search_assets("dell", "name", self.path), [LAPTOP])

    # TC14 - record has no name so it gets skipped
    def test_tc14_search_field_missing(self):
        self.write_json({"assets": [{"asset_id": 7}, LAPTOP]})
        self.assertEqual(search_assets("dell", "name", self.path), [LAPTOP])

    # TC15 - record name is a number so it gets skipped
    def test_tc15_name_not_string(self):
        self.write_json({"assets": [dict(MONITOR, name=5), LAPTOP]})
        self.assertEqual(search_assets("dell", "name", self.path), [LAPTOP])

    # TC16 - record ids that are text or True arent matched
    def test_tc16_id_not_whole_number(self):
        self.write_json({"assets": [dict(MONITOR, asset_id="2"), dict(DESK, asset_id=True)]})
        self.assertEqual(search_assets("2", "asset_id", self.path), [])
        self.assertEqual(search_assets("1", "asset_id", self.path), [])

    # error cases, these should all return False

    # TC17 - search field doesnt exist
    def test_tc17_unknown_search_field(self):
        self.assertIs(search_assets("desk", "category", self.path), False)

    # TC18 - search field isnt a string
    def test_tc18_search_field_not_string(self):
        self.assertIs(search_assets("desk", 5, self.path), False)

    # TC19 - asset id is zero
    def test_tc19_id_zero(self):
        self.assertIs(search_assets("0", "asset_id", self.path), False)

    # TC20 - asset id is negative
    def test_tc20_id_negative(self):
        self.assertIs(search_assets("-2", "asset_id", self.path), False)

    # TC21 - asset id isnt a whole number
    def test_tc21_id_not_whole_number(self):
        self.assertIs(search_assets("2.5", "asset_id", self.path), False)
        self.assertIs(search_assets("two", "asset_id", self.path), False)

    # TC22 - search is blank
    def test_tc22_blank_search(self):
        self.assertIs(search_assets("   ", "name", self.path), False)

    # TC23 - search isnt a string
    def test_tc23_search_not_string(self):
        self.assertIs(search_assets(2, "asset_id", self.path), False)

    # TC24 - file doesnt exist
    def test_tc24_file_missing(self):
        missing = Path(self.temp.name) / "missing.json"
        self.assertIs(search_assets("desk", "name", missing), False)

    # TC25 - path is a folder not a file
    def test_tc25_path_is_directory(self):
        self.assertIs(search_assets("desk", "name", self.temp.name), False)

    # TC26 - path isnt a string or Path
    def test_tc26_path_not_text_or_path(self):
        self.assertIs(search_assets("desk", "name", 123), False)

    # TC27 - file has invalid json
    def test_tc27_invalid_json(self):
        self.path.write_text("{not valid json", encoding="utf-8")
        self.assertIs(search_assets("desk", "name", self.path), False)

    # TC28 - file isnt utf-8 text
    def test_tc28_not_utf8(self):
        self.path.write_bytes(b"\xff\xfe\xfa")
        self.assertIs(search_assets("desk", "name", self.path), False)

    # TC29 - json is a list instead of an object
    def test_tc29_json_not_object(self):
        self.write_json([LAPTOP, DESK])
        self.assertIs(search_assets("desk", "name", self.path), False)

    # TC30 - no assets key in the file
    def test_tc30_missing_assets_key(self):
        self.write_json({"items": [LAPTOP]})
        self.assertIs(search_assets("desk", "name", self.path), False)

    # TC31 - assets isnt a list
    def test_tc31_assets_not_list(self):
        self.write_json({"assets": "Dell Laptop"})
        self.assertIs(search_assets("desk", "name", self.path), False)


if __name__ == "__main__":
    unittest.main()