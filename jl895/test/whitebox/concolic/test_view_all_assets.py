# white box testing - concolic testing
# tool: unittest
# run 1 uses a real input, then each run after it flips one condition from the path, starting from the last
# s = sort_by, d = descending, p = file_path, D = file data, A = list of assets
# a and b = first two assets, v and w = their values for the sort field

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.view_all_assets import view_all_assets

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture",
        "value": 120.0, "status": "In Use", "location": "Office"}


class TestViewAllAssetsConcolic(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_json({"assets": [LAPTOP, DESK]})

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # run 1 (starting input), s = "value", d = False, A = [LAPTOP, DESK]
    # path: s is a field and d is a bool and p is given and p is str/Path and file opens and valid json
    #       and D is a dict and A is a list and A isnt empty and a is a dict and s is a number field
    #       and v is a number and v is finite and v > w and d is False
    def test_run1_starting_input(self):
        self.assertEqual(view_all_assets("value", False, self.path), [DESK, LAPTOP])

    # run 2, flip d is False -> d = True
    def test_run2_descending(self):
        self.assertEqual(view_all_assets("value", True, self.path), [LAPTOP, DESK])

    # run 3, flip v > w -> v = 100
    def test_run3_first_value_smaller(self):
        cheap = dict(LAPTOP, value=100)
        self.write_json({"assets": [cheap, DESK]})
        self.assertEqual(view_all_assets("value", False, self.path), [cheap, DESK])

    # run 4, flip v is finite -> v = infinity (goes at the end)
    def test_run4_value_not_finite(self):
        bad = dict(LAPTOP, value=float("inf"))
        self.write_json({"assets": [bad, DESK]})
        self.assertEqual(view_all_assets("value", False, self.path), [DESK, bad])

    # run 5, flip v is a number -> v = "750" (goes at the end)
    def test_run5_value_not_number(self):
        bad = dict(LAPTOP, value="750")
        self.write_json({"assets": [bad, DESK]})
        self.assertEqual(view_all_assets("value", False, self.path), [DESK, bad])

    # run 6, flip s is a number field -> s = "name"
    # new path: ... and s is a text field and v is a str and v isnt blank
    def test_run6_text_field(self):
        self.assertEqual(view_all_assets("name", False, self.path), [LAPTOP, DESK])

    # run 7, flip v isnt blank -> v = "   " (goes at the end)
    def test_run7_text_blank(self):
        bad = dict(LAPTOP, name="   ")
        self.write_json({"assets": [bad, DESK]})
        self.assertEqual(view_all_assets("name", False, self.path), [DESK, bad])

    # run 8, flip v is a str -> v = 5 (goes at the end)
    def test_run8_text_not_string(self):
        bad = dict(LAPTOP, name=5)
        self.write_json({"assets": [bad, DESK]})
        self.assertEqual(view_all_assets("name", False, self.path), [DESK, bad])

    # run 9, flip a is a dict -> a = "Laptop" (skipped)
    def test_run9_asset_not_dict(self):
        self.write_json({"assets": ["Laptop", DESK]})
        self.assertEqual(view_all_assets("value", False, self.path), [DESK])

    # run 10, flip A isnt empty -> A = [] (loop never runs)
    def test_run10_no_assets(self):
        self.write_json({"assets": []})
        self.assertEqual(view_all_assets("value", False, self.path), [])

    # run 11, flip A is a list -> A = 5
    def test_run11_assets_not_list(self):
        self.write_json({"assets": 5})
        self.assertIs(view_all_assets("value", False, self.path), False)

    # run 12, flip D is a dict -> D = [LAPTOP]
    def test_run12_data_not_dict(self):
        self.write_json([LAPTOP])
        self.assertIs(view_all_assets("value", False, self.path), False)

    # run 13, flip valid json -> file holds "{assets"
    def test_run13_invalid_json(self):
        self.path.write_text("{assets", encoding="utf-8")
        self.assertIs(view_all_assets("value", False, self.path), False)

    # run 14, flip file opens -> p is a missing file
    def test_run14_file_missing(self):
        self.assertIs(view_all_assets("value", False, Path(self.temp.name) / "gone.json"), False)

    # run 15, flip p is str/Path -> p = 404
    def test_run15_path_wrong_type(self):
        self.assertIs(view_all_assets("value", False, 404), False)

    # run 16, flip p is given -> p = None (uses the default path)
    def test_run16_default_path(self):
        root = Path(self.temp.name)
        (root / "data").mkdir()
        (root / "data" / "assets.json").write_text(json.dumps({"assets": [LAPTOP, DESK]}), encoding="utf-8")
        with patch("src.view_all_assets.PROJECT_ROOT", root):
            self.assertEqual(view_all_assets("value", False), [DESK, LAPTOP])

    # run 17, flip d is a bool -> d = "no"
    def test_run17_descending_not_bool(self):
        self.assertIs(view_all_assets("value", "no", self.path), False)

    # run 18, flip s is a field -> s = "price"
    def test_run18_unknown_field(self):
        self.assertIs(view_all_assets("price", False, self.path), False)


if __name__ == "__main__":
    unittest.main()