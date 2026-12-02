# white box testing - concolic testing
# tool: unittest
# run 1 uses a real input, then each run after it flips one condition from the path, starting from the last
# q = query, s = search_by, p = file_path, D = file data, A = list of assets
# a = first asset, v = its value for the search field, wanted = q as an id or tidied name

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.search_assets import search_assets

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture",
        "value": 120.0, "status": "In Use", "location": "Office"}


class TestSearchAssetsConcolic(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_json({"assets": [LAPTOP, DESK]})

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # run 1 (starting input), q = "1", s = "asset_id", A = [LAPTOP, DESK]
    # path: s is a field and q is a str and q isnt blank and s = asset_id and q is whole and int(q) > 0
    #       and p is given and p is str/Path and file opens and valid json and D is a dict
    #       and A is a list and A isnt empty and a is a dict and v is an int and v = wanted
    def test_run1_starting_input(self):
        self.assertEqual(search_assets("1", "asset_id", self.path), [LAPTOP])

    # run 2, flip v = wanted -> q = "2" (only the desk matches)
    def test_run2_id_not_equal(self):
        self.assertEqual(search_assets("2", "asset_id", self.path), [DESK])

    # run 3, flip v is an int -> v = True (not treated as asset 1)
    def test_run3_id_not_int(self):
        self.write_json({"assets": [dict(LAPTOP, asset_id=True), DESK]})
        self.assertEqual(search_assets("1", "asset_id", self.path), [])

    # run 4, flip s = asset_id -> s = "name", q = "dell"
    # new path: ... and s = name and a is a dict and v is a str and wanted in v
    def test_run4_name_search(self):
        self.assertEqual(search_assets("dell", "name", self.path), [LAPTOP])

    # run 5, flip wanted in v -> q = "desk" (only the desk matches)
    def test_run5_name_not_in(self):
        self.assertEqual(search_assets("desk", "name", self.path), [DESK])

    # run 6, flip v is a str -> v = None
    def test_run6_name_not_string(self):
        self.write_json({"assets": [dict(LAPTOP, name=None), DESK]})
        self.assertEqual(search_assets("dell", "name", self.path), [])

    # run 7, flip a is a dict -> a = "Laptop" (skipped), back to run 1 input
    def test_run7_asset_not_dict(self):
        self.write_json({"assets": ["Laptop", LAPTOP]})
        self.assertEqual(search_assets("1", "asset_id", self.path), [LAPTOP])

    # run 8, flip A isnt empty -> A = [] (loop never runs)
    def test_run8_no_assets(self):
        self.write_json({"assets": []})
        self.assertEqual(search_assets("1", "asset_id", self.path), [])

    # run 9, flip A is a list -> A = 5
    def test_run9_assets_not_list(self):
        self.write_json({"assets": 5})
        self.assertIs(search_assets("1", "asset_id", self.path), False)

    # run 10, flip D is a dict -> D = [LAPTOP]
    def test_run10_data_not_dict(self):
        self.write_json([LAPTOP])
        self.assertIs(search_assets("1", "asset_id", self.path), False)

    # run 11, flip valid json -> file holds "{assets"
    def test_run11_invalid_json(self):
        self.path.write_text("{assets", encoding="utf-8")
        self.assertIs(search_assets("1", "asset_id", self.path), False)

    # run 12, flip file opens -> p is a missing file
    def test_run12_file_missing(self):
        self.assertIs(search_assets("1", "asset_id", Path(self.temp.name) / "gone.json"), False)

    # run 13, flip p is str/Path -> p = 404
    def test_run13_path_wrong_type(self):
        self.assertIs(search_assets("1", "asset_id", 404), False)

    # run 14, flip p is given -> p = None (default file, PROJECT_ROOT patched)
    def test_run14_default_path(self):
        root = Path(self.temp.name)
        (root / "data").mkdir()
        (root / "data" / "assets.json").write_text(json.dumps({"assets": [LAPTOP]}), encoding="utf-8")
        with patch("src.search_assets.PROJECT_ROOT", root):
            self.assertEqual(search_assets("1", "asset_id"), [LAPTOP])

    # run 15, flip int(q) > 0 -> q = "0"
    def test_run15_id_zero(self):
        self.assertIs(search_assets("0", "asset_id", self.path), False)

    # run 16, flip q is whole -> q = "one"
    def test_run16_id_not_whole(self):
        self.assertIs(search_assets("one", "asset_id", self.path), False)

    # run 17, flip q isnt blank -> q = "  "
    def test_run17_query_blank(self):
        self.assertIs(search_assets("  ", "asset_id", self.path), False)

    # run 18, flip q is a str -> q = 1
    def test_run18_query_not_string(self):
        self.assertIs(search_assets(1, "asset_id", self.path), False)

    # run 19, flip s is a field -> s = "value"
    def test_run19_unknown_field(self):
        self.assertIs(search_assets("1", "value", self.path), False)


if __name__ == "__main__":
    unittest.main()