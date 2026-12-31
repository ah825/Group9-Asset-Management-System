# white box testing - concolic testing
# tool: unittest
# run 1 uses a real input, then each run after it flips one condition from the path, starting from the last
# n = file_name, F = fields, f = first field, g = second field, r = replace, p = file_path
# t = n with the spaces and .csv taken off, o = the csv path, D = file data, A = list of assets
# a = first asset in the file, v = its first detail, w = its second detail

import csv
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.export_assets import export_assets

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}

FIELDS = ["name", "value"]
ROWS = [["name", "value"], ["Dell Laptop", "750.0"]]


class TestExportAssetsConcolic(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.folder = Path(self.temp.name)
        self.path = self.folder / "assets.json"
        self.csv_path = self.folder / "report.csv"
        self.write_assets(LAPTOP)

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    def write_assets(self, *assets):
        self.write_json({"assets": list(assets)})

    # checks 1 asset was exported and the rows in the csv are right
    def check_csv(self, result, rows):
        self.assertEqual(result, (1, self.csv_path))
        with self.csv_path.open(newline="", encoding="utf-8-sig") as file:
            self.assertEqual(list(csv.reader(file)), rows)

    # run 1 (starting input), n = "report", F = ["name", "value"], r = False, A = [LAPTOP]
    # path: n is a str and n has no invalid characters and n doesnt end with .csv and t isnt blank
    #       and F is given and F is a list/tuple and F isnt empty
    #       and f is a real detail and g is a real detail and g isnt a repeat
    #       and p is given and p is str/Path and file opens and valid json
    #       and D is a dict and A is a list and A isnt empty and a is a dict and v isnt None and w isnt None
    #       and r is False and o doesnt exist and o opens and the rows can be saved
    def test_run1_starting_input(self):
        self.check_csv(export_assets("report", FIELDS, False, self.path), ROWS)

    # run 2, flip the rows can be saved -> v = half of an emoji
    def test_run2_rows_cannot_be_saved(self):
        self.write_assets(dict(LAPTOP, name="\ud83d"))
        self.assertIs(export_assets("report", FIELDS, False, self.path), False)

    # run 3, flip o opens -> n = 300 characters (too long for a file name)
    def test_run3_csv_does_not_open(self):
        self.assertIs(export_assets("a" * 300, FIELDS, False, self.path), False)

    # run 4, flip o doesnt exist -> report.csv is already there
    def test_run4_file_exists(self):
        self.csv_path.write_text("old report", encoding="utf-8")
        self.assertIsNone(export_assets("report", FIELDS, False, self.path))
        self.assertEqual(self.csv_path.read_text(encoding="utf-8"), "old report")

    # run 5, flip r is False -> r = True (report.csv is still there from run 4 so it is replaced)
    def test_run5_replace(self):
        self.csv_path.write_text("old report", encoding="utf-8")
        self.check_csv(export_assets("report", FIELDS, True, self.path), ROWS)

    # run 6, flip w isnt None -> w = None (left blank)
    def test_run6_second_detail_none(self):
        self.write_assets(dict(LAPTOP, value=None))
        self.check_csv(export_assets("report", FIELDS, False, self.path), [FIELDS, ["Dell Laptop", ""]])

    # run 7, flip v isnt None -> a has no name (left blank)
    def test_run7_first_detail_missing(self):
        self.write_assets({"asset_id": 1, "value": 750.0})
        self.check_csv(export_assets("report", FIELDS, False, self.path), [FIELDS, ["", "750.0"]])

    # run 8, flip a is a dict -> a = "Laptop" (skipped so there are no rows)
    def test_run8_asset_not_dict(self):
        self.write_assets("Laptop")
        self.assertEqual(export_assets("report", FIELDS, False, self.path), (0, self.csv_path))
        self.assertFalse(self.csv_path.exists())

    # run 9, flip A isnt empty -> A = [] (loop never runs)
    def test_run9_no_assets(self):
        self.write_assets()
        self.assertEqual(export_assets("report", FIELDS, False, self.path), (0, self.csv_path))
        self.assertFalse(self.csv_path.exists())

    # run 10, flip A is a list -> A = 5
    def test_run10_assets_not_list(self):
        self.write_json({"assets": 5})
        self.assertIs(export_assets("report", FIELDS, False, self.path), False)

    # run 11, flip D is a dict -> D = [LAPTOP]
    def test_run11_data_not_dict(self):
        self.write_json([LAPTOP])
        self.assertIs(export_assets("report", FIELDS, False, self.path), False)

    # run 12, flip valid json -> file holds "{assets"
    def test_run12_invalid_json(self):
        self.path.write_text("{assets", encoding="utf-8")
        self.assertIs(export_assets("report", FIELDS, False, self.path), False)

    # run 13, flip file opens -> p is a missing file
    def test_run13_file_missing(self):
        self.assertIs(export_assets("report", FIELDS, False, self.folder / "gone.json"), False)

    # run 14, flip p is str/Path -> p = 404
    def test_run14_path_wrong_type(self):
        self.assertIs(export_assets("report", FIELDS, False, 404), False)

    # run 15, flip p is given -> p = None (default file, PROJECT_ROOT patched)
    def test_run15_default_path(self):
        data = self.folder / "data"
        data.mkdir()
        (data / "assets.json").write_text(json.dumps({"assets": [LAPTOP]}), encoding="utf-8")
        self.csv_path = data / "report.csv"
        with patch("src.export_assets.PROJECT_ROOT", self.folder):
            self.check_csv(export_assets("report", FIELDS), ROWS)

    # run 16, flip g isnt a repeat -> g = "name"
    def test_run16_second_field_repeated(self):
        self.assertIs(export_assets("report", ["name", "name"], False, self.path), False)

    # run 17, flip g is a real detail -> g = "price"
    def test_run17_second_field_unknown(self):
        self.assertIs(export_assets("report", ["name", "price"], False, self.path), False)

    # run 18, flip f is a real detail -> f = "title"
    def test_run18_first_field_unknown(self):
        self.assertIs(export_assets("report", ["title", "value"], False, self.path), False)

    # run 19, flip F isnt empty -> F = []
    def test_run19_fields_empty(self):
        self.assertIs(export_assets("report", [], False, self.path), False)

    # run 20, flip F is a list/tuple -> F = "name"
    def test_run20_fields_not_list(self):
        self.assertIs(export_assets("report", "name", False, self.path), False)

    # run 21, flip F is given -> F = None (every detail is used)
    def test_run21_fields_not_given(self):
        self.check_csv(export_assets("report", None, False, self.path), [
            ["asset_id", "name", "category", "value", "status", "location"],
            ["1", "Dell Laptop", "Electronics", "750.0", "Available", "Office"]])

    # run 22, flip t isnt blank -> n = "  "
    def test_run22_name_blank(self):
        self.assertIs(export_assets("  ", FIELDS, False, self.path), False)

    # run 23, flip n doesnt end with .csv -> n = "report.csv" (not added twice)
    def test_run23_name_ends_with_csv(self):
        self.check_csv(export_assets("report.csv", FIELDS, False, self.path), ROWS)

    # run 24, run 23 checks t isnt blank as well, flip that -> n = ".csv"
    def test_run24_name_only_csv(self):
        self.assertIs(export_assets(".csv", FIELDS, False, self.path), False)

    # run 25, flip n has no invalid characters -> n = "report?"
    def test_run25_name_invalid_character(self):
        self.assertIs(export_assets("report?", FIELDS, False, self.path), False)

    # run 26, flip n is a str -> n = 5
    def test_run26_name_not_string(self):
        self.assertIs(export_assets(5, FIELDS, False, self.path), False)


if __name__ == "__main__":
    unittest.main()