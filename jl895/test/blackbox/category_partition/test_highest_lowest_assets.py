# black box testing - category partition
# test cases come from the spec in highest_lowest_assets.txt

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.highest_lowest_assets import highest_lowest_assets

LAPTOP = {"asset_id": 3, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
DESK = {"asset_id": 1, "name": "Standing Desk", "category": "Furniture",
        "value": 120.0, "status": "In Use", "location": "Office"}
MONITOR = {"asset_id": 2, "name": "Dell Monitor", "category": "Electronics",
           "value": 200.0, "status": "In Use", "location": "Warehouse"}
CHAIR = {"asset_id": 4, "name": "Office Chair", "category": "Furniture",
         "value": 60.0, "status": "Available", "location": "Warehouse"}

ASSETS = [LAPTOP, DESK, MONITOR, CHAIR]

# copies with the same value, used for the tied cases
LAPTOP_2 = dict(LAPTOP, asset_id=5)
DESK_2 = dict(DESK, asset_id=6)
MONITOR_2 = dict(MONITOR, asset_id=7)
CHAIR_2 = dict(CHAIR, asset_id=8)


class TestHighestLowestAssetsCategoryPartition(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_json({"assets": ASSETS})

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # combined cases, the file exists and every record is valid

    # TC1 - no category, one highest, one lowest
    def test_tc1_all_one_highest_one_lowest(self):
        self.assertEqual(highest_lowest_assets(None, self.path), ([LAPTOP], [CHAIR]))

    # TC2 - no category, one highest, tied lowest
    def test_tc2_all_one_highest_tied_lowest(self):
        self.write_json({"assets": ASSETS + [CHAIR_2]})
        self.assertEqual(highest_lowest_assets(None, self.path), ([LAPTOP], [CHAIR, CHAIR_2]))

    # TC3 - no category, tied highest, one lowest
    def test_tc3_all_tied_highest_one_lowest(self):
        self.write_json({"assets": ASSETS + [LAPTOP_2]})
        self.assertEqual(highest_lowest_assets(None, self.path), ([LAPTOP, LAPTOP_2], [CHAIR]))

    # TC4 - no category, tied highest, tied lowest
    def test_tc4_all_tied_highest_tied_lowest(self):
        self.write_json({"assets": ASSETS + [LAPTOP_2, CHAIR_2]})
        self.assertEqual(highest_lowest_assets(None, self.path), ([LAPTOP, LAPTOP_2], [CHAIR, CHAIR_2]))

    # TC5 - one category, one highest, one lowest
    def test_tc5_category_one_highest_one_lowest(self):
        self.assertEqual(highest_lowest_assets("Furniture", self.path), ([DESK], [CHAIR]))

    # TC6 - one category, one highest, tied lowest
    def test_tc6_category_one_highest_tied_lowest(self):
        self.write_json({"assets": ASSETS + [MONITOR_2]})
        self.assertEqual(highest_lowest_assets("Electronics", self.path), ([LAPTOP], [MONITOR, MONITOR_2]))

    # TC7 - one category, tied highest, one lowest
    def test_tc7_category_tied_highest_one_lowest(self):
        self.write_json({"assets": ASSETS + [DESK_2]})
        self.assertEqual(highest_lowest_assets("Furniture", self.path), ([DESK, DESK_2], [CHAIR]))

    # TC8 - one category, tied highest, tied lowest
    def test_tc8_category_tied_highest_tied_lowest(self):
        self.write_json({"assets": ASSETS + [LAPTOP_2, MONITOR_2]})
        self.assertEqual(highest_lowest_assets("Electronics", self.path),
                         ([LAPTOP, LAPTOP_2], [MONITOR, MONITOR_2]))

    # single cases

    # TC9 - capitals and spaces in the category are ignored
    def test_tc9_different_capitals_and_spaces(self):
        self.assertEqual(highest_lowest_assets("  fURNI ture ", self.path), ([DESK], [CHAIR]))

    # TC10 - no assets are in the category
    def test_tc10_no_assets_match(self):
        self.assertEqual(highest_lowest_assets("Vehicles", self.path), ([], []))

    # TC11 - no file path given so it uses the default file
    def test_tc11_default_path(self):
        root = Path(self.temp.name)
        (root / "data").mkdir()
        (root / "data" / "assets.json").write_text(json.dumps({"assets": [DESK, MONITOR]}), encoding="utf-8")
        with patch("src.highest_lowest_assets.PROJECT_ROOT", root):
            self.assertEqual(highest_lowest_assets(), ([MONITOR], [DESK]))

    # TC12 - only one asset so it is both the highest and the lowest
    def test_tc12_one_asset(self):
        self.write_json({"assets": [DESK]})
        self.assertEqual(highest_lowest_assets(None, self.path), ([DESK], [DESK]))

    # TC13 - file has an empty assets list
    def test_tc13_empty_assets_list(self):
        self.write_json({"assets": []})
        self.assertEqual(highest_lowest_assets(None, self.path), ([], []))

    # TC14 - some of the records arent dictionaries so they get skipped
    def test_tc14_record_not_dictionary(self):
        self.write_json({"assets": ["Dell Laptop", LAPTOP, 5, CHAIR]})
        self.assertEqual(highest_lowest_assets(None, self.path), ([LAPTOP], [CHAIR]))

    # TC15 - record category is a number so it gets skipped
    def test_tc15_category_not_string(self):
        self.write_json({"assets": [dict(LAPTOP, category=5), DESK, CHAIR]})
        self.assertEqual(highest_lowest_assets("Furniture", self.path), ([DESK], [CHAIR]))

    # TC16 - a value of zero is valid so it is the lowest
    def test_tc16_value_zero(self):
        free = dict(CHAIR, value=0)
        self.write_json({"assets": [LAPTOP, free, DESK]})
        self.assertEqual(highest_lowest_assets(None, self.path), ([LAPTOP], [free]))

    # TC17 - record has no value so it gets skipped
    def test_tc17_value_missing(self):
        self.write_json({"assets": [{"asset_id": 9, "name": "Box"}, LAPTOP, CHAIR]})
        self.assertEqual(highest_lowest_assets(None, self.path), ([LAPTOP], [CHAIR]))

    # TC18 - values that are text or True get skipped
    def test_tc18_value_not_number(self):
        self.write_json({"assets": [dict(MONITOR, value="900"), dict(DESK, value=True), LAPTOP, CHAIR]})
        self.assertEqual(highest_lowest_assets(None, self.path), ([LAPTOP], [CHAIR]))

    # TC19 - values that are infinity or nan get skipped
    def test_tc19_value_not_finite(self):
        self.write_json({"assets": [dict(MONITOR, value=float("inf")), dict(DESK, value=float("nan")),
                                    LAPTOP, CHAIR]})
        self.assertEqual(highest_lowest_assets(None, self.path), ([LAPTOP], [CHAIR]))

    # TC20 - negative value gets skipped
    def test_tc20_value_negative(self):
        self.write_json({"assets": [dict(DESK, value=-5), LAPTOP, CHAIR]})
        self.assertEqual(highest_lowest_assets(None, self.path), ([LAPTOP], [CHAIR]))

    # error cases, these should all return False

    # TC21 - category is blank
    def test_tc21_blank_category(self):
        self.assertIs(highest_lowest_assets("   ", self.path), False)

    # TC22 - category isnt a string
    def test_tc22_category_not_string(self):
        self.assertIs(highest_lowest_assets(5, self.path), False)

    # TC23 - file doesnt exist
    def test_tc23_file_missing(self):
        missing = Path(self.temp.name) / "missing.json"
        self.assertIs(highest_lowest_assets(None, missing), False)

    # TC24 - path is a folder not a file
    def test_tc24_path_is_directory(self):
        self.assertIs(highest_lowest_assets(None, self.temp.name), False)

    # TC25 - path isnt a string or Path
    def test_tc25_path_not_text_or_path(self):
        self.assertIs(highest_lowest_assets(None, 123), False)

    # TC26 - file has invalid json
    def test_tc26_invalid_json(self):
        self.path.write_text("{not valid json", encoding="utf-8")
        self.assertIs(highest_lowest_assets(None, self.path), False)

    # TC27 - file isnt utf-8 text
    def test_tc27_not_utf8(self):
        self.path.write_bytes(b"\xff\xfe\xfa")
        self.assertIs(highest_lowest_assets(None, self.path), False)

    # TC28 - json is a list instead of an object
    def test_tc28_json_not_object(self):
        self.write_json([LAPTOP, DESK])
        self.assertIs(highest_lowest_assets(None, self.path), False)

    # TC29 - no assets key in the file
    def test_tc29_missing_assets_key(self):
        self.write_json({"items": [LAPTOP]})
        self.assertIs(highest_lowest_assets(None, self.path), False)

    # TC30 - assets isnt a list
    def test_tc30_assets_not_list(self):
        self.write_json({"assets": "Dell Laptop"})
        self.assertIs(highest_lowest_assets(None, self.path), False)


if __name__ == "__main__":
    unittest.main()