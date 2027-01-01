# white box testing - concolic testing
# tool: unittest
# run 1 uses a real input, then each run after it flips one condition from the path, starting from the last
# i = first_id, j = second_id, p = file_path, D = file data, A = list of assets
# a = first asset in the file, x = its id, f = its name, v = its value
# b = second asset in the file, y = its id, g = its name, w = its value

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.compare_assets import compare_assets

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "status": "Available", "location": "Office", "value": 750.0}
MONITOR = {"asset_id": 2, "name": "Dell Monitor", "category": "Electronics",
           "status": "In Use", "location": "Warehouse", "value": 200.0}

# the details for the laptop and the monitor
DETAILS = [
    ("name", "Dell Laptop", "Dell Monitor", False),
    ("category", "Electronics", "Electronics", True),
    ("status", "Available", "In Use", False),
    ("location", "Office", "Warehouse", False),
    ("value", 750.0, 200.0, False),
]


class TestCompareAssetsConcolic(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_assets(LAPTOP, MONITOR)

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    def write_assets(self, *assets):
        self.write_json({"assets": list(assets)})

    # run 1 (starting input), i = 1, j = 2, A = [LAPTOP, MONITOR]
    # path: i is an int and i > 0 and j is an int and j > 0 and i != j and p is given and p is str/Path
    #       and file opens and valid json and D is a dict and A is a list and A isnt empty
    #       and a is a dict and x is an int and x = i and b is a dict and y is an int and y = j
    #       and f is a str and g is a str and f doesnt match g
    #       and v is a number and v is finite and v isnt negative
    #       and w is a number and w is finite and w isnt negative
    def test_run1_starting_input(self):
        self.assertEqual(compare_assets(1, 2, self.path), ([], DETAILS, 550.0))

    # run 2, flip w isnt negative -> w = -200
    def test_run2_second_value_negative(self):
        self.write_assets(LAPTOP, dict(MONITOR, value=-200))
        self.assertIsNone(compare_assets(1, 2, self.path)[2])

    # run 3, flip w is finite -> w = infinity
    def test_run3_second_value_not_finite(self):
        self.write_assets(LAPTOP, dict(MONITOR, value=float("inf")))
        self.assertIsNone(compare_assets(1, 2, self.path)[2])

    # run 4, flip w is a number -> w = "200"
    def test_run4_second_value_not_number(self):
        self.write_assets(LAPTOP, dict(MONITOR, value="200"))
        self.assertIsNone(compare_assets(1, 2, self.path)[2])

    # run 5, flip v isnt negative -> v = -750
    def test_run5_first_value_negative(self):
        self.write_assets(dict(LAPTOP, value=-750), MONITOR)
        self.assertIsNone(compare_assets(1, 2, self.path)[2])

    # run 6, flip v is finite -> v = infinity
    def test_run6_first_value_not_finite(self):
        self.write_assets(dict(LAPTOP, value=float("inf")), MONITOR)
        self.assertIsNone(compare_assets(1, 2, self.path)[2])

    # run 7, flip v is a number -> v = True (not treated as 1)
    def test_run7_first_value_not_number(self):
        self.write_assets(dict(LAPTOP, value=True), MONITOR)
        self.assertIsNone(compare_assets(1, 2, self.path)[2])

    # run 8, flip f doesnt match g -> g = " dell LAPTOP"
    def test_run8_same_name(self):
        self.write_assets(LAPTOP, dict(MONITOR, name=" dell LAPTOP"))
        self.assertEqual(compare_assets(1, 2, self.path)[1][0], ("name", "Dell Laptop", " dell LAPTOP", True))

    # run 9, flip g is a str -> g = None
    def test_run9_second_name_not_string(self):
        self.write_assets(LAPTOP, dict(MONITOR, name=None))
        self.assertEqual(compare_assets(1, 2, self.path)[1][0], ("name", "Dell Laptop", None, False))

    # run 10, flip f is a str -> f = None
    def test_run10_first_name_not_string(self):
        self.write_assets(dict(LAPTOP, name=None), MONITOR)
        self.assertEqual(compare_assets(1, 2, self.path)[1][0], ("name", None, "Dell Monitor", False))

    # run 11, run 10 checks f != g, flip that -> g = None as well
    def test_run11_both_names_not_strings(self):
        self.write_assets(dict(LAPTOP, name=None), dict(MONITOR, name=None))
        self.assertEqual(compare_assets(1, 2, self.path)[1][0], ("name", None, None, True))

    # run 12, flip y = j -> y = 3 (the second asset isnt found)
    def test_run12_second_not_found(self):
        self.write_assets(LAPTOP, dict(MONITOR, asset_id=3))
        self.assertEqual(compare_assets(1, 2, self.path), ([2], [], None))

    # run 13, flip y is an int -> y = "2" (skipped)
    def test_run13_second_asset_id_not_int(self):
        self.write_assets(LAPTOP, dict(MONITOR, asset_id="2"))
        self.assertEqual(compare_assets(1, 2, self.path), ([2], [], None))

    # run 14, flip b is a dict -> b = "Monitor" (skipped)
    def test_run14_second_asset_not_dict(self):
        self.write_assets(LAPTOP, "Monitor")
        self.assertEqual(compare_assets(1, 2, self.path), ([2], [], None))

    # run 15, flip x = i -> x = 3 (the first asset isnt found)
    def test_run15_first_not_found(self):
        self.write_assets(dict(LAPTOP, asset_id=3), MONITOR)
        self.assertEqual(compare_assets(1, 2, self.path), ([1], [], None))

    # run 16, run 15 checks x != j, flip that -> x = 2 and y = 1 (found the other way around)
    def test_run16_other_way_around(self):
        self.write_assets(MONITOR, LAPTOP)
        self.assertEqual(compare_assets(1, 2, self.path), ([], DETAILS, 550.0))

    # run 17, flip x is an int -> x = True (not treated as 1)
    def test_run17_first_asset_id_not_int(self):
        self.write_assets(dict(LAPTOP, asset_id=True), MONITOR)
        self.assertEqual(compare_assets(1, 2, self.path), ([1], [], None))

    # run 18, flip a is a dict -> a = "Laptop"
    def test_run18_first_asset_not_dict(self):
        self.write_assets("Laptop", MONITOR)
        self.assertEqual(compare_assets(1, 2, self.path), ([1], [], None))

    # run 19, flip A isnt empty -> A = [] (loop never runs)
    def test_run19_no_assets(self):
        self.write_assets()
        self.assertEqual(compare_assets(1, 2, self.path), ([1, 2], [], None))

    # run 20, flip A is a list -> A = 5
    def test_run20_assets_not_list(self):
        self.write_json({"assets": 5})
        self.assertIs(compare_assets(1, 2, self.path), False)

    # run 21, flip D is a dict -> D = [LAPTOP, MONITOR]
    def test_run21_data_not_dict(self):
        self.write_json([LAPTOP, MONITOR])
        self.assertIs(compare_assets(1, 2, self.path), False)

    # run 22, flip valid json -> file holds "{assets"
    def test_run22_invalid_json(self):
        self.path.write_text("{assets", encoding="utf-8")
        self.assertIs(compare_assets(1, 2, self.path), False)

    # run 23, flip file opens -> p is a missing file
    def test_run23_file_missing(self):
        self.assertIs(compare_assets(1, 2, Path(self.temp.name) / "gone.json"), False)

    # run 24, flip p is str/Path -> p = 404
    def test_run24_path_wrong_type(self):
        self.assertIs(compare_assets(1, 2, 404), False)

    # run 25, flip p is given -> p = None (default file, PROJECT_ROOT patched)
    def test_run25_default_path(self):
        root = Path(self.temp.name)
        (root / "data").mkdir()
        (root / "data" / "assets.json").write_text(json.dumps({"assets": [LAPTOP, MONITOR]}), encoding="utf-8")
        with patch("src.compare_assets.PROJECT_ROOT", root):
            self.assertEqual(compare_assets(1, 2), ([], DETAILS, 550.0))

    # run 26, flip i != j -> j = 1
    def test_run26_same_id(self):
        self.assertIs(compare_assets(1, 1, self.path), False)

    # run 27, flip j > 0 -> j = 0
    def test_run27_second_id_not_positive(self):
        self.assertIs(compare_assets(1, 0, self.path), False)

    # run 28, flip j is an int -> j = "2"
    def test_run28_second_id_not_int(self):
        self.assertIs(compare_assets(1, "2", self.path), False)

    # run 29, flip i > 0 -> i = -1
    def test_run29_first_id_not_positive(self):
        self.assertIs(compare_assets(-1, 2, self.path), False)

    # run 30, flip i is an int -> i = 1.0
    def test_run30_first_id_not_int(self):
        self.assertIs(compare_assets(1.0, 2, self.path), False)


if __name__ == "__main__":
    unittest.main()