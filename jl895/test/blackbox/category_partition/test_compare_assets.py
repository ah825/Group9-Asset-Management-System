# black box testing - category partition
# test cases come from the spec in compare_assets.txt

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.compare_assets import compare_assets

LAPTOP = {"asset_id": 3, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
CHAIR = {"asset_id": 1, "name": "Office Chair", "category": "Furniture",
         "value": 60.0, "status": "In Use", "location": "Warehouse"}
MONITOR = {"asset_id": 2, "name": "Dell Monitor", "category": "Electronics",
           "value": 200.0, "status": "In Use", "location": "Office"}

# same details as the laptop but a different id
LAPTOP_2 = dict(LAPTOP, asset_id=5)

ALL_SAME = [True, True, True, True]
ALL_DIFFERENT = [False, False, False, False]


# the rows that should be returned, same has True or False for each detail
def rows(first, second, same):
    fields = ["name", "category", "status", "location", "value"]
    return [(field, first.get(field), second.get(field), result)
            for field, result in zip(fields, same)]


class TestCompareAssetsCategoryPartition(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_json({"assets": [LAPTOP, CHAIR, MONITOR]})

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # saves both assets then checks the rows and the difference in value
    def check(self, first, second, same, difference):
        self.write_json({"assets": [first, second]})
        self.assertEqual(compare_assets(first["asset_id"], second["asset_id"], self.path),
                         ([], rows(first, second, same), difference))

    # combined cases, both assets exist and every record is valid

    # TC1 - text all the same, same value
    def test_tc1_text_same_value_same(self):
        self.check(LAPTOP, LAPTOP_2, ALL_SAME + [True], 0)

    # TC2 - text all the same, first value is higher
    def test_tc2_text_same_first_higher(self):
        self.check(LAPTOP, dict(LAPTOP_2, value=500.0), ALL_SAME + [False], 250.0)

    # TC3 - text all the same, second value is higher
    def test_tc3_text_same_second_higher(self):
        self.check(LAPTOP, dict(LAPTOP_2, value=900.0), ALL_SAME + [False], 150.0)

    # TC4 - text all different, same value
    def test_tc4_text_different_value_same(self):
        self.check(LAPTOP, dict(CHAIR, value=750.0), ALL_DIFFERENT + [True], 0)

    # TC5 - text all different, first value is higher
    def test_tc5_text_different_first_higher(self):
        self.check(LAPTOP, CHAIR, ALL_DIFFERENT + [False], 690.0)

    # TC6 - text all different, second value is higher
    def test_tc6_text_different_second_higher(self):
        self.check(CHAIR, LAPTOP, ALL_DIFFERENT + [False], 690.0)

    # single cases

    # TC7 - first id doesnt exist
    def test_tc7_first_does_not_exist(self):
        self.assertEqual(compare_assets(99, 1, self.path), ([99], [], None))

    # TC8 - second id doesnt exist
    def test_tc8_second_does_not_exist(self):
        self.assertEqual(compare_assets(1, 99, self.path), ([99], [], None))

    # TC9 - both ids dont exist
    def test_tc9_neither_exists(self):
        self.assertEqual(compare_assets(98, 99, self.path), ([98, 99], [], None))

    # TC10 - no file path given so it uses the default file
    def test_tc10_default_path(self):
        root = Path(self.temp.name)
        (root / "data").mkdir()
        (root / "data" / "assets.json").write_text(json.dumps({"assets": [LAPTOP, LAPTOP_2]}), encoding="utf-8")
        with patch("src.compare_assets.PROJECT_ROOT", root):
            self.assertEqual(compare_assets(3, 5), ([], rows(LAPTOP, LAPTOP_2, ALL_SAME + [True]), 0))

    # TC11 - file has an empty assets list
    def test_tc11_empty_assets_list(self):
        self.write_json({"assets": []})
        self.assertEqual(compare_assets(3, 1, self.path), ([3, 1], [], None))

    # TC12 - some of the records arent dictionaries so they get skipped
    def test_tc12_record_not_dictionary(self):
        self.write_json({"assets": ["Dell Laptop", LAPTOP, 5, CHAIR]})
        self.assertEqual(compare_assets(3, 1, self.path),
                         ([], rows(LAPTOP, CHAIR, ALL_DIFFERENT + [False]), 690.0))

    # TC13 - record ids that are text, True or a decimal arent matched
    def test_tc13_record_id_not_whole_number(self):
        self.write_json({"assets": [dict(LAPTOP, asset_id="3"), dict(LAPTOP, asset_id=3.0),
                                    dict(CHAIR, asset_id=True)]})
        self.assertEqual(compare_assets(3, 1, self.path), ([3, 1], [], None))

    # TC14 - two records have the same id so the first one is used
    def test_tc14_two_records_same_id(self):
        self.write_json({"assets": [LAPTOP, CHAIR, dict(MONITOR, asset_id=3), dict(MONITOR, asset_id=1)]})
        self.assertEqual(compare_assets(3, 1, self.path),
                         ([], rows(LAPTOP, CHAIR, ALL_DIFFERENT + [False]), 690.0))

    # TC15 - category and location are the same, name and status are different
    def test_tc15_some_are_different(self):
        self.check(LAPTOP, MONITOR, [False, True, False, True, False], 550.0)

    # TC16 - capitals and spaces in the text are ignored
    def test_tc16_different_capitals_and_spaces(self):
        second = dict(LAPTOP_2, name=" dell LAPTOP ", category="ELECTRONICS",
                      status="avail able", location="office ")
        self.check(LAPTOP, second, ALL_SAME + [True], 0)

    # TC17 - second asset has no location
    def test_tc17_missing_from_one(self):
        second = dict(LAPTOP_2)
        del second["location"]
        self.check(LAPTOP, second, [True, True, True, False, True], 0)

    # TC18 - both assets have no location
    def test_tc18_missing_from_both(self):
        first = dict(LAPTOP)
        second = dict(LAPTOP_2)
        del first["location"]
        del second["location"]
        self.check(first, second, ALL_SAME + [True], 0)

    # TC19 - a value of zero is valid so there is a difference
    def test_tc19_value_zero(self):
        self.check(LAPTOP, dict(LAPTOP_2, value=0), ALL_SAME + [False], 750.0)

    # invalid values are still shown but there is no difference

    # TC20 - second asset has no value
    def test_tc20_value_missing(self):
        second = dict(LAPTOP_2)
        del second["value"]
        self.check(LAPTOP, second, ALL_SAME + [False], None)

    # TC21 - values that are text or True
    def test_tc21_value_not_number(self):
        self.check(LAPTOP, dict(LAPTOP_2, value="750"), ALL_SAME + [False], None)
        self.check(dict(LAPTOP, value=True), LAPTOP_2, ALL_SAME + [False], None)

    # TC22 - value is infinity
    def test_tc22_value_not_finite(self):
        self.check(LAPTOP, dict(LAPTOP_2, value=float("inf")), ALL_SAME + [False], None)

    # TC23 - value is negative
    def test_tc23_value_negative(self):
        self.check(dict(LAPTOP, value=-5), LAPTOP_2, ALL_SAME + [False], None)

    # error cases, these should all return False

    # TC24 - id is zero
    def test_tc24_id_zero(self):
        self.assertIs(compare_assets(0, 1, self.path), False)
        self.assertIs(compare_assets(1, 0, self.path), False)

    # TC25 - id is negative
    def test_tc25_id_negative(self):
        self.assertIs(compare_assets(-3, 1, self.path), False)
        self.assertIs(compare_assets(1, -3, self.path), False)

    # TC26 - id is text, a decimal or None
    def test_tc26_id_not_whole_number(self):
        self.assertIs(compare_assets("3", 1, self.path), False)
        self.assertIs(compare_assets(1, 3.0, self.path), False)
        self.assertIs(compare_assets(1, None, self.path), False)

    # TC27 - id is True so it isnt treated as asset 1
    def test_tc27_id_true(self):
        self.assertIs(compare_assets(True, 3, self.path), False)

    # TC28 - both ids are the same
    def test_tc28_ids_the_same(self):
        self.assertIs(compare_assets(3, 3, self.path), False)

    # TC29 - file doesnt exist
    def test_tc29_file_missing(self):
        missing = Path(self.temp.name) / "missing.json"
        self.assertIs(compare_assets(3, 1, missing), False)

    # TC30 - path is a folder not a file
    def test_tc30_path_is_directory(self):
        self.assertIs(compare_assets(3, 1, self.temp.name), False)

    # TC31 - path isnt a string or Path
    def test_tc31_path_not_text_or_path(self):
        self.assertIs(compare_assets(3, 1, 123), False)

    # TC32 - file has invalid json
    def test_tc32_invalid_json(self):
        self.path.write_text("{not valid json", encoding="utf-8")
        self.assertIs(compare_assets(3, 1, self.path), False)

    # TC33 - file isnt utf-8 text
    def test_tc33_not_utf8(self):
        self.path.write_bytes(b"\xff\xfe\xfa")
        self.assertIs(compare_assets(3, 1, self.path), False)

    # TC34 - json is a list instead of an object
    def test_tc34_json_not_object(self):
        self.write_json([LAPTOP, CHAIR])
        self.assertIs(compare_assets(3, 1, self.path), False)

    # TC35 - no assets key in the file
    def test_tc35_missing_assets_key(self):
        self.write_json({"items": [LAPTOP, CHAIR]})
        self.assertIs(compare_assets(3, 1, self.path), False)

    # TC36 - assets isnt a list
    def test_tc36_assets_not_list(self):
        self.write_json({"assets": "Dell Laptop"})
        self.assertIs(compare_assets(3, 1, self.path), False)


if __name__ == "__main__":
    unittest.main()