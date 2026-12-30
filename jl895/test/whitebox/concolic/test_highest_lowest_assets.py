# white box testing - concolic testing
# tool: unittest
# run 1 uses a real input, then each run after it flips one condition from the path, starting from the last
# c = category, p = file_path, D = file data, A = list of assets
# a = first asset, k = its category, v = its value, w = the value of the second asset

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.highest_lowest_assets import highest_lowest_assets

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
MONITOR = {"asset_id": 2, "name": "Dell Monitor", "category": "Electronics",
           "value": 200.0, "status": "In Use", "location": "Warehouse"}
DESK = {"asset_id": 3, "name": "Desk", "category": "Furniture",
        "value": 120.0, "status": "In Use", "location": "Office"}


class TestHighestLowestAssetsConcolic(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_json({"assets": [LAPTOP, MONITOR]})

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # run 1 (starting input), c = "electronics", A = [LAPTOP, MONITOR], so v = 750 and w = 200
    # path: c is given and c is a str and c isnt blank and p is given and p is str/Path and file opens
    #       and valid json and D is a dict and A is a list and A isnt empty and a is a dict
    #       and k is a str and k matches c and v is a number and v is finite and v isnt negative
    #       and w isnt > v and w != v and w < v
    def test_run1_starting_input(self):
        self.assertEqual(highest_lowest_assets("electronics", self.path), ([LAPTOP], [MONITOR]))

    # flipping w < v isnt possible, w has to be lower when it isnt higher or the same

    # run 2, flip w != v -> w = 750 (both are the highest and the lowest)
    def test_run2_same_value(self):
        same = dict(MONITOR, value=750)
        self.write_json({"assets": [LAPTOP, same]})
        self.assertEqual(highest_lowest_assets("electronics", self.path), ([LAPTOP, same], [LAPTOP, same]))

    # run 3, flip w isnt > v -> w = 900
    def test_run3_second_is_higher(self):
        higher = dict(MONITOR, value=900)
        self.write_json({"assets": [LAPTOP, higher]})
        self.assertEqual(highest_lowest_assets("electronics", self.path), ([higher], [LAPTOP]))

    # run 4, flip v isnt negative -> v = -750 (the laptop is skipped)
    def test_run4_value_negative(self):
        self.write_json({"assets": [dict(LAPTOP, value=-750), MONITOR]})
        self.assertEqual(highest_lowest_assets("electronics", self.path), ([MONITOR], [MONITOR]))

    # run 5, flip v is finite -> v = infinity
    def test_run5_value_not_finite(self):
        self.write_json({"assets": [dict(LAPTOP, value=float("inf")), MONITOR]})
        self.assertEqual(highest_lowest_assets("electronics", self.path), ([MONITOR], [MONITOR]))

    # run 6, flip v is a number -> v = True (not treated as 1)
    def test_run6_value_not_number(self):
        self.write_json({"assets": [dict(LAPTOP, value=True), MONITOR]})
        self.assertEqual(highest_lowest_assets("electronics", self.path), ([MONITOR], [MONITOR]))

    # run 7, flip k matches c -> k = "Furniture" (the desk is skipped)
    def test_run7_category_different(self):
        self.write_json({"assets": [DESK, MONITOR]})
        self.assertEqual(highest_lowest_assets("electronics", self.path), ([MONITOR], [MONITOR]))

    # run 8, flip k is a str -> k = None
    def test_run8_asset_category_not_string(self):
        self.write_json({"assets": [dict(LAPTOP, category=None), MONITOR]})
        self.assertEqual(highest_lowest_assets("electronics", self.path), ([MONITOR], [MONITOR]))

    # run 9, flip a is a dict -> a = "Laptop"
    def test_run9_asset_not_dict(self):
        self.write_json({"assets": ["Laptop", MONITOR]})
        self.assertEqual(highest_lowest_assets("electronics", self.path), ([MONITOR], [MONITOR]))

    # run 10, flip A isnt empty -> A = [] (loop never runs)
    def test_run10_no_assets(self):
        self.write_json({"assets": []})
        self.assertEqual(highest_lowest_assets("electronics", self.path), ([], []))

    # run 11, flip A is a list -> A = 5
    def test_run11_assets_not_list(self):
        self.write_json({"assets": 5})
        self.assertIs(highest_lowest_assets("electronics", self.path), False)

    # run 12, flip D is a dict -> D = [LAPTOP]
    def test_run12_data_not_dict(self):
        self.write_json([LAPTOP])
        self.assertIs(highest_lowest_assets("electronics", self.path), False)

    # run 13, flip valid json -> file holds "{assets"
    def test_run13_invalid_json(self):
        self.path.write_text("{assets", encoding="utf-8")
        self.assertIs(highest_lowest_assets("electronics", self.path), False)

    # run 14, flip file opens -> p is a missing file
    def test_run14_file_missing(self):
        self.assertIs(highest_lowest_assets("electronics", Path(self.temp.name) / "gone.json"), False)

    # run 15, flip p is str/Path -> p = 404
    def test_run15_path_wrong_type(self):
        self.assertIs(highest_lowest_assets("electronics", 404), False)

    # run 16, flip p is given -> p = None (default file, PROJECT_ROOT patched)
    def test_run16_default_path(self):
        root = Path(self.temp.name)
        (root / "data").mkdir()
        (root / "data" / "assets.json").write_text(json.dumps({"assets": [MONITOR]}), encoding="utf-8")
        with patch("src.highest_lowest_assets.PROJECT_ROOT", root):
            self.assertEqual(highest_lowest_assets("electronics"), ([MONITOR], [MONITOR]))

    # run 17, flip c isnt blank -> c = "  "
    def test_run17_category_blank(self):
        self.assertIs(highest_lowest_assets("  ", self.path), False)

    # run 18, flip c is a str -> c = 1
    def test_run18_category_not_string(self):
        self.assertIs(highest_lowest_assets(1, self.path), False)

    # run 19, flip c is given -> c = None (every category is checked so the desk is the lowest)
    def test_run19_no_category(self):
        self.write_json({"assets": [LAPTOP, MONITOR, DESK]})
        self.assertEqual(highest_lowest_assets(None, self.path), ([LAPTOP], [DESK]))


if __name__ == "__main__":
    unittest.main()