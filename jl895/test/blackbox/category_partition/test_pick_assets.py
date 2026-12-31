# black box testing - category partition
# test cases come from the spec in pick_assets.txt

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.pick_assets import pick_assets

LAPTOP = {"asset_id": 3, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
CHAIR = {"asset_id": 1, "name": "Office Chair", "category": "Furniture",
         "value": 60.0, "status": "In Use", "location": "Office"}
PHONE = {"asset_id": 5, "name": "Desk Phone", "category": "Electronics",
         "value": 40.0, "status": "In Repair", "location": "Office"}
DESK = {"asset_id": 2, "name": "Standing Desk", "category": "Furniture",
        "value": 120.0, "status": "Available", "location": "Warehouse"}
VAN = {"asset_id": 4, "name": "Van", "category": "Vehicles",
       "value": 9000.0, "status": "In Use", "location": "Warehouse"}

ASSETS = [LAPTOP, CHAIR, PHONE, DESK, VAN]
OFFICE = [LAPTOP, CHAIR, PHONE]


class TestPickAssetsCategoryPartition(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_json({"assets": ASSETS})

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # the assets are random so this checks how many were picked,
    # that they were all allowed to be picked and that none are repeated
    def check(self, count, expected, allowed, location=None):
        picked = pick_assets(count, location, self.path)
        self.assertEqual(len(picked), expected)
        self.assertEqual(len({asset["asset_id"] for asset in picked}), expected)
        for asset in picked:
            self.assertIn(asset, allowed)

    # combined cases, the file exists and every record is valid

    # TC1 - fewer than there are, all locations
    def test_tc1_fewer_all_locations(self):
        self.check(2, 2, ASSETS)

    # TC2 - fewer than there are, one location
    def test_tc2_fewer_one_location(self):
        self.check(2, 2, OFFICE, "Office")

    # TC3 - same as there are, all locations
    def test_tc3_same_all_locations(self):
        self.check(5, 5, ASSETS)

    # TC4 - same as there are, one location
    def test_tc4_same_one_location(self):
        self.check(3, 3, OFFICE, "Office")

    # TC5 - more than there are so all of them are picked, all locations
    def test_tc5_more_all_locations(self):
        self.check(10, 5, ASSETS)

    # TC6 - more than there are so all of them are picked, one location
    def test_tc6_more_one_location(self):
        self.check(10, 3, OFFICE, "Office")

    # single cases

    # TC7 - only one asset
    def test_tc7_one_asset(self):
        self.check(1, 1, ASSETS)

    # TC8 - location has different capitals and spaces
    def test_tc8_location_capitals_and_spaces(self):
        self.check(10, 3, OFFICE, "  OFF ice ")

    # TC9 - no assets in that location
    def test_tc9_location_no_match(self):
        self.assertEqual(pick_assets(2, "Garage", self.path), [])

    # TC10 - no file path given so it uses the default file
    def test_tc10_default_path(self):
        data = Path(self.temp.name) / "data"
        data.mkdir()
        (data / "assets.json").write_text(json.dumps({"assets": [VAN]}), encoding="utf-8")
        with patch("src.pick_assets.PROJECT_ROOT", Path(self.temp.name)):
            self.assertEqual(pick_assets(1), [VAN])

    # TC11 - file has an empty assets list
    def test_tc11_empty_assets_list(self):
        self.write_json({"assets": []})
        self.assertEqual(pick_assets(2, None, self.path), [])

    # TC12 - some of the assets are retired so they get skipped
    def test_tc12_some_retired(self):
        self.write_json({"assets": [dict(LAPTOP, status="Retired"), CHAIR, dict(DESK, status="Retired"), VAN]})
        self.check(10, 2, [CHAIR, VAN])

    # TC13 - all of the assets are retired
    def test_tc13_all_retired(self):
        self.write_json({"assets": [dict(asset, status="Retired") for asset in ASSETS]})
        self.assertEqual(pick_assets(2, None, self.path), [])

    # TC14 - retired is written with different capitals and spaces
    def test_tc14_retired_capitals_and_spaces(self):
        self.write_json({"assets": [dict(LAPTOP, status=" RETIRED "), dict(DESK, status="retired"), VAN]})
        self.check(10, 1, [VAN])

    # TC15 - asset has no status so it can still be picked
    def test_tc15_status_missing(self):
        laptop = dict(LAPTOP)
        del laptop["status"]
        self.write_json({"assets": [laptop, VAN]})
        self.check(10, 2, [laptop, VAN])

    # TC16 - location isnt a string so it cant match the one chosen
    def test_tc16_asset_location_not_string(self):
        self.write_json({"assets": [dict(LAPTOP, location=5), dict(PHONE, location=None), CHAIR]})
        self.check(10, 1, [CHAIR], "Office")

    # TC17 - some of the records arent dictionaries so they get skipped
    def test_tc17_record_not_dictionary(self):
        self.write_json({"assets": ["Dell Laptop", CHAIR, 5, None, VAN]})
        self.check(10, 2, [CHAIR, VAN])

    # error cases, these should all return False

    # TC18 - zero assets
    def test_tc18_count_zero(self):
        self.assertIs(pick_assets(0, None, self.path), False)

    # TC19 - negative number
    def test_tc19_count_negative(self):
        self.assertIs(pick_assets(-1, None, self.path), False)

    # TC20 - decimal number, even if it ends in .0
    def test_tc20_count_decimal(self):
        self.assertIs(pick_assets(2.5, None, self.path), False)
        self.assertIs(pick_assets(2.0, None, self.path), False)

    # TC21 - not a number
    def test_tc21_count_not_number(self):
        for count in ("2", None, True, [2]):
            with self.subTest(count=count):
                self.assertIs(pick_assets(count, None, self.path), False)

    # TC22 - location is blank
    def test_tc22_location_blank(self):
        self.assertIs(pick_assets(2, "", self.path), False)
        self.assertIs(pick_assets(2, "   ", self.path), False)

    # TC23 - location isnt a string
    def test_tc23_location_not_string(self):
        self.assertIs(pick_assets(2, 5, self.path), False)

    # TC24 - file doesnt exist
    def test_tc24_file_missing(self):
        self.path.unlink()
        self.assertIs(pick_assets(2, None, self.path), False)

    # TC25 - path is a folder not a file
    def test_tc25_path_is_directory(self):
        self.assertIs(pick_assets(2, None, self.temp.name), False)

    # TC26 - path isnt a string or Path
    def test_tc26_path_not_text_or_path(self):
        self.assertIs(pick_assets(2, None, 123), False)

    # TC27 - file has invalid json
    def test_tc27_invalid_json(self):
        self.path.write_text("{not valid json", encoding="utf-8")
        self.assertIs(pick_assets(2, None, self.path), False)

    # TC28 - file isnt utf-8 text
    def test_tc28_not_utf8(self):
        self.path.write_bytes(b"\xff\xfe\xfa")
        self.assertIs(pick_assets(2, None, self.path), False)

    # TC29 - json is a list instead of an object
    def test_tc29_json_not_object(self):
        self.write_json(ASSETS)
        self.assertIs(pick_assets(2, None, self.path), False)

    # TC30 - no assets key in the file
    def test_tc30_missing_assets_key(self):
        self.write_json({"items": ASSETS})
        self.assertIs(pick_assets(2, None, self.path), False)

    # TC31 - assets isnt a list
    def test_tc31_assets_not_list(self):
        self.write_json({"assets": "Dell Laptop"})
        self.assertIs(pick_assets(2, None, self.path), False)


if __name__ == "__main__":
    unittest.main()