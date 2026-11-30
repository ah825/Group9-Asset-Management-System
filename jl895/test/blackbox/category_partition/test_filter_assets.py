# black box testing - category partition
# test cases come from the spec in filter_assets.txt

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.filter_assets import filter_assets

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture",
        "value": 120.0, "status": "In Use", "location": "Office"}
MONITOR = {"asset_id": 3, "name": "Monitor", "category": "Electronics",
           "value": 200.0, "status": "In Use", "location": "Warehouse"}
CHAIR = {"asset_id": 4, "name": "Chair", "category": "Furniture",
         "value": 60.0, "status": "Available", "location": "Warehouse"}

ASSETS = [LAPTOP, DESK, MONITOR, CHAIR]


class TestFilterAssetsCategoryPartition(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_json({"assets": ASSETS})

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # combined cases, the file exists and is valid and no location filter is used

    # TC1 - no filters, should get every asset back
    def test_tc1_no_filters(self):
        self.assertEqual(filter_assets(file_path=self.path), ASSETS)

    # TC2 - just a value range
    def test_tc2_value_range_only(self):
        result = filter_assets(min_value=100, max_value=500, file_path=self.path)
        self.assertEqual(result, [DESK, MONITOR])

    # TC3 - just a status
    def test_tc3_status_only(self):
        result = filter_assets(status="Available", file_path=self.path)
        self.assertEqual(result, [LAPTOP, CHAIR])

    # TC4 - status and value range together
    def test_tc4_status_and_value_range(self):
        result = filter_assets(status="Available", min_value=100, max_value=1000, file_path=self.path)
        self.assertEqual(result, [LAPTOP])

    # TC5 - just a category
    def test_tc5_category_only(self):
        result = filter_assets(category="Electronics", file_path=self.path)
        self.assertEqual(result, [LAPTOP, MONITOR])

    # TC6 - category and value range together
    def test_tc6_category_and_value_range(self):
        result = filter_assets(category="Electronics", min_value=100, max_value=500, file_path=self.path)
        self.assertEqual(result, [MONITOR])

    # TC7 - category and status together
    def test_tc7_category_and_status(self):
        result = filter_assets(category="Electronics", status="Available", file_path=self.path)
        self.assertEqual(result, [LAPTOP])

    # TC8 - category, status and value range all together
    def test_tc8_category_status_and_value_range(self):
        result = filter_assets(category="Electronics", status="In Use",
                               min_value=100, max_value=500, file_path=self.path)
        self.assertEqual(result, [MONITOR])

    # single cases

    # TC9 - category with different capitals
    def test_tc9_category_different_capitalisation(self):
        result = filter_assets(category="eLeCtRoNiCs", file_path=self.path)
        self.assertEqual(result, [LAPTOP, MONITOR])

    # TC10 - category with extra spaces around it
    def test_tc10_category_extra_spaces(self):
        result = filter_assets(category="   Electronics  ", file_path=self.path)
        self.assertEqual(result, [LAPTOP, MONITOR])

    # TC11 - category that no asset has
    def test_tc11_no_matching_category(self):
        self.assertEqual(filter_assets(category="Vehicles", file_path=self.path), [])

    # TC12 - status that no asset has
    def test_tc12_no_matching_status(self):
        self.assertEqual(filter_assets(status="Lost", file_path=self.path), [])

    # TC13 - location that matches some assets
    def test_tc13_matching_location(self):
        result = filter_assets(location="Warehouse", file_path=self.path)
        self.assertEqual(result, [MONITOR, CHAIR])

    # TC14 - location that no asset has
    def test_tc14_no_matching_location(self):
        self.assertEqual(filter_assets(location="Garage", file_path=self.path), [])

    # TC15 - only a minimum value
    def test_tc15_minimum_only(self):
        result = filter_assets(min_value=150, file_path=self.path)
        self.assertEqual(result, [LAPTOP, MONITOR])

    # TC16 - only a maximum value
    def test_tc16_maximum_only(self):
        result = filter_assets(max_value=150, file_path=self.path)
        self.assertEqual(result, [DESK, CHAIR])

    # TC17 - minimum and maximum are the same
    def test_tc17_minimum_equals_maximum(self):
        result = filter_assets(min_value=200, max_value=200, file_path=self.path)
        self.assertEqual(result, [MONITOR])

    # TC18 - no file path given so it uses the default file
    def test_tc18_default_path(self):
        root = Path(self.temp.name)
        (root / "data").mkdir()
        (root / "data" / "assets.json").write_text(json.dumps({"assets": [DESK]}), encoding="utf-8")
        with patch("src.filter_assets.PROJECT_ROOT", root):
            self.assertEqual(filter_assets(), [DESK])

    # TC19 - file has an empty assets list
    def test_tc19_empty_assets_list(self):
        self.write_json({"assets": []})
        self.assertEqual(filter_assets(file_path=self.path), [])

    # TC20 - one of the records isnt a dictionary so it gets skipped
    def test_tc20_record_not_dictionary(self):
        self.write_json({"assets": [LAPTOP, "not an asset", 5]})
        self.assertEqual(filter_assets(file_path=self.path), [LAPTOP])

    # TC21 - a record has a number instead of text for its category
    def test_tc21_record_text_field_not_string(self):
        bad = dict(MONITOR, category=123)
        self.write_json({"assets": [LAPTOP, bad]})
        self.assertEqual(filter_assets(category="Electronics", file_path=self.path), [LAPTOP])

    # TC22 - a record has text instead of a number for its value
    def test_tc22_record_value_not_number(self):
        bad = dict(MONITOR, value="200")
        self.write_json({"assets": [LAPTOP, bad]})
        self.assertEqual(filter_assets(min_value=0, file_path=self.path), [LAPTOP])

    # error cases, these should all return False

    # TC23 - empty category
    def test_tc23_category_empty_string(self):
        self.assertIs(filter_assets(category="", file_path=self.path), False)

    # TC24 - category is only spaces
    def test_tc24_category_whitespace_only(self):
        self.assertIs(filter_assets(category="   ", file_path=self.path), False)

    # TC25 - category isnt a string
    def test_tc25_category_not_string(self):
        self.assertIs(filter_assets(category=5, file_path=self.path), False)

    # TC26 - empty status
    def test_tc26_status_empty_string(self):
        self.assertIs(filter_assets(status="", file_path=self.path), False)

    # TC27 - status isnt a string
    def test_tc27_status_not_string(self):
        self.assertIs(filter_assets(status=5, file_path=self.path), False)

    # TC28 - empty location
    def test_tc28_location_empty_string(self):
        self.assertIs(filter_assets(location="", file_path=self.path), False)

    # TC29 - location isnt a string
    def test_tc29_location_not_string(self):
        self.assertIs(filter_assets(location=["Office"], file_path=self.path), False)

    # TC30 - minimum is bigger than maximum
    def test_tc30_minimum_more_than_maximum(self):
        self.assertIs(filter_assets(min_value=500, max_value=100, file_path=self.path), False)

    # TC31 - negative value
    def test_tc31_negative_value(self):
        self.assertIs(filter_assets(min_value=-1, file_path=self.path), False)

    # TC32 - value isnt a number
    def test_tc32_value_not_number(self):
        self.assertIs(filter_assets(max_value="100", file_path=self.path), False)

    # TC33 - value is a boolean
    def test_tc33_boolean_value(self):
        self.assertIs(filter_assets(min_value=True, file_path=self.path), False)

    # TC34 - value is infinity or nan
    def test_tc34_infinity_or_nan(self):
        self.assertIs(filter_assets(max_value=float("inf"), file_path=self.path), False)
        self.assertIs(filter_assets(min_value=float("nan"), file_path=self.path), False)

    # TC35 - file doesnt exist
    def test_tc35_file_missing(self):
        missing = Path(self.temp.name) / "missing.json"
        self.assertIs(filter_assets(file_path=missing), False)

    # TC36 - path is a folder not a file
    def test_tc36_path_is_directory(self):
        self.assertIs(filter_assets(file_path=self.temp.name), False)

    # TC37 - path isnt a string or Path
    def test_tc37_path_not_text_or_path(self):
        self.assertIs(filter_assets(file_path=123), False)

    # TC38 - file has invalid json
    def test_tc38_invalid_json(self):
        self.path.write_text("{not valid json", encoding="utf-8")
        self.assertIs(filter_assets(file_path=self.path), False)

    # TC39 - json is a list instead of an object
    def test_tc39_json_not_object(self):
        self.write_json([LAPTOP, DESK])
        self.assertIs(filter_assets(file_path=self.path), False)

    # TC40 - no assets key in the file
    def test_tc40_missing_assets_key(self):
        self.write_json({"items": [LAPTOP]})
        self.assertIs(filter_assets(file_path=self.path), False)

    # TC41 - assets isnt a list
    def test_tc41_assets_not_list(self):
        self.write_json({"assets": "Dell Laptop"})
        self.assertIs(filter_assets(file_path=self.path), False)


if __name__ == "__main__":
    unittest.main()