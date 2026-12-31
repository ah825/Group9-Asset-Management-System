# black box testing - category partition
# test cases come from the spec in page_assets.txt

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.page_assets import page_assets

# 8 assets, a page size of 2 gives 4 full pages and a page size of 3 gives 3 pages with 2 on the last one
ASSETS = [{"asset_id": i, "name": f"Asset {i}", "category": "Electronics",
           "value": i * 100, "status": "Available", "location": "Office"} for i in range(1, 9)]


class TestPageAssetsCategoryPartition(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_json({"assets": ASSETS})

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # combined cases, the file exists and every record is valid

    # TC1 - first page, every page is full
    def test_tc1_first_page_full(self):
        self.assertEqual(page_assets(1, 2, self.path), (ASSETS[0:2], 4))

    # TC2 - first page, last page isnt full
    def test_tc2_first_page_last_not_full(self):
        self.assertEqual(page_assets(1, 3, self.path), (ASSETS[0:3], 3))

    # TC3 - middle page, every page is full
    def test_tc3_middle_page_full(self):
        self.assertEqual(page_assets(3, 2, self.path), (ASSETS[4:6], 4))

    # TC4 - middle page, last page isnt full
    def test_tc4_middle_page_last_not_full(self):
        self.assertEqual(page_assets(2, 3, self.path), (ASSETS[3:6], 3))

    # TC5 - last page, every page is full
    def test_tc5_last_page_full(self):
        self.assertEqual(page_assets(4, 2, self.path), (ASSETS[6:8], 4))

    # TC6 - last page, it isnt full
    def test_tc6_last_page_not_full(self):
        self.assertEqual(page_assets(3, 3, self.path), (ASSETS[6:8], 3))

    # single cases

    # TC7 - page after the last one doesnt exist so None is returned
    def test_tc7_after_last_page(self):
        self.assertIsNone(page_assets(5, 2, self.path))

    # TC8 - one asset on each page
    def test_tc8_page_size_one(self):
        self.assertEqual(page_assets(8, 1, self.path), ([ASSETS[7]], 8))

    # TC9 - page size is the same as the number of assets so there is only 1 page
    def test_tc9_page_size_same_as_assets(self):
        self.assertEqual(page_assets(1, 8, self.path), (ASSETS, 1))

    # TC10 - page size is more than the number of assets
    def test_tc10_page_size_more_than_assets(self):
        self.assertEqual(page_assets(1, 50, self.path), (ASSETS, 1))

    # TC11 - no file path given so it uses the default file
    def test_tc11_default_path(self):
        data = Path(self.temp.name) / "data"
        data.mkdir()
        (data / "assets.json").write_text(json.dumps({"assets": ASSETS[:3]}), encoding="utf-8")
        with patch("src.page_assets.PROJECT_ROOT", Path(self.temp.name)):
            self.assertEqual(page_assets(2, 2), ([ASSETS[2]], 2))

    # TC12 - file has an empty assets list so there are no pages
    def test_tc12_empty_assets_list(self):
        self.write_json({"assets": []})
        self.assertEqual(page_assets(1, 2, self.path), ([], 0))

    # TC13 - some of the records arent dictionaries so they get skipped
    def test_tc13_some_records_not_dictionaries(self):
        self.write_json({"assets": ["Laptop", ASSETS[0], 5, None, ASSETS[1], ASSETS[2]]})
        self.assertEqual(page_assets(1, 2, self.path), (ASSETS[0:2], 2))

    # TC14 - none of the records are dictionaries so there are no pages
    def test_tc14_no_records_are_dictionaries(self):
        self.write_json({"assets": ["Laptop", 5, None]})
        self.assertEqual(page_assets(1, 2, self.path), ([], 0))

    # error cases, these should all return False

    # TC15 - page is zero
    def test_tc15_page_zero(self):
        self.assertIs(page_assets(0, 2, self.path), False)

    # TC16 - page is negative
    def test_tc16_page_negative(self):
        self.assertIs(page_assets(-1, 2, self.path), False)

    # TC17 - page is a decimal number, even if it ends in .0
    def test_tc17_page_decimal(self):
        self.assertIs(page_assets(1.5, 2, self.path), False)
        self.assertIs(page_assets(1.0, 2, self.path), False)

    # TC18 - page isnt a number
    def test_tc18_page_not_number(self):
        for page in ("1", None, True, [1]):
            with self.subTest(page=page):
                self.assertIs(page_assets(page, 2, self.path), False)

    # TC19 - page size is zero
    def test_tc19_page_size_zero(self):
        self.assertIs(page_assets(1, 0, self.path), False)

    # TC20 - page size is negative
    def test_tc20_page_size_negative(self):
        self.assertIs(page_assets(1, -2, self.path), False)

    # TC21 - page size is a decimal number, even if it ends in .0
    def test_tc21_page_size_decimal(self):
        self.assertIs(page_assets(1, 2.5, self.path), False)
        self.assertIs(page_assets(1, 2.0, self.path), False)

    # TC22 - page size isnt a number
    def test_tc22_page_size_not_number(self):
        for page_size in ("2", None, True, [2]):
            with self.subTest(page_size=page_size):
                self.assertIs(page_assets(1, page_size, self.path), False)

    # TC23 - file doesnt exist
    def test_tc23_file_missing(self):
        self.path.unlink()
        self.assertIs(page_assets(1, 2, self.path), False)

    # TC24 - path is a folder not a file
    def test_tc24_path_is_directory(self):
        self.assertIs(page_assets(1, 2, self.temp.name), False)

    # TC25 - path isnt a string or Path
    def test_tc25_path_not_text_or_path(self):
        self.assertIs(page_assets(1, 2, 123), False)

    # TC26 - file has invalid json
    def test_tc26_invalid_json(self):
        self.path.write_text("{not valid json", encoding="utf-8")
        self.assertIs(page_assets(1, 2, self.path), False)

    # TC27 - file isnt utf-8 text
    def test_tc27_not_utf8(self):
        self.path.write_bytes(b"\xff\xfe\xfa")
        self.assertIs(page_assets(1, 2, self.path), False)

    # TC28 - json is a list instead of an object
    def test_tc28_json_not_object(self):
        self.write_json(ASSETS)
        self.assertIs(page_assets(1, 2, self.path), False)

    # TC29 - no assets key in the file
    def test_tc29_missing_assets_key(self):
        self.write_json({"items": ASSETS})
        self.assertIs(page_assets(1, 2, self.path), False)

    # TC30 - assets isnt a list
    def test_tc30_assets_not_list(self):
        self.write_json({"assets": "Laptop"})
        self.assertIs(page_assets(1, 2, self.path), False)


if __name__ == "__main__":
    unittest.main()