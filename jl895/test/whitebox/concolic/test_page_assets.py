# white box testing - concolic testing
# tool: unittest
# run 1 uses a real input, then each run after it flips one condition from the path, starting from the last
# g = page, s = page_size, p = file_path, D = file data, A = list of assets
# a = first asset, b = second asset, n = the number of pages

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.page_assets import page_assets

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
CHAIR = {"asset_id": 2, "name": "Office Chair", "category": "Furniture",
         "value": 60.0, "status": "In Use", "location": "Office"}


class TestPageAssetsConcolic(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_assets(LAPTOP, CHAIR)

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    def write_assets(self, *assets):
        self.write_json({"assets": list(assets)})

    # run 1 (starting input), g = 1, s = 2, A = [LAPTOP, CHAIR], so n = 1
    # path: g is an int and g isnt less than 1 and s is an int and s isnt less than 1
    #       and p is given and p is str/Path and file opens and valid json
    #       and D is a dict and A is a list and A isnt empty
    #       and a is a dict and b is a dict and some assets were kept and g isnt more than n
    def test_run1_starting_input(self):
        self.assertEqual(page_assets(1, 2, self.path), ([LAPTOP, CHAIR], 1))

    # run 2, flip g isnt more than n -> g = 2 (there is no page 2)
    def test_run2_page_not_there(self):
        self.assertIsNone(page_assets(2, 2, self.path))

    # some assets were kept cant be flipped here, a and b are dicts so they are always kept
    # run 5 gets to the other side of it

    # run 3, flip b is a dict -> b = "Chair"
    def test_run3_second_asset_not_dict(self):
        self.write_assets(LAPTOP, "Chair")
        self.assertEqual(page_assets(1, 2, self.path), ([LAPTOP], 1))

    # run 4, flip a is a dict -> a = "Laptop"
    def test_run4_first_asset_not_dict(self):
        self.write_assets("Laptop", CHAIR)
        self.assertEqual(page_assets(1, 2, self.path), ([CHAIR], 1))

    # run 5, flip A isnt empty -> A = [] (loop never runs so nothing is kept)
    def test_run5_no_assets(self):
        self.write_assets()
        self.assertEqual(page_assets(1, 2, self.path), ([], 0))

    # run 6, flip A is a list -> A = 5
    def test_run6_assets_not_list(self):
        self.write_json({"assets": 5})
        self.assertIs(page_assets(1, 2, self.path), False)

    # run 7, flip D is a dict -> D = [LAPTOP]
    def test_run7_data_not_dict(self):
        self.write_json([LAPTOP])
        self.assertIs(page_assets(1, 2, self.path), False)

    # run 8, flip valid json -> file holds "{assets"
    def test_run8_invalid_json(self):
        self.path.write_text("{assets", encoding="utf-8")
        self.assertIs(page_assets(1, 2, self.path), False)

    # run 9, flip file opens -> p is a missing file
    def test_run9_file_missing(self):
        self.assertIs(page_assets(1, 2, Path(self.temp.name) / "gone.json"), False)

    # run 10, flip p is str/Path -> p = 404
    def test_run10_path_wrong_type(self):
        self.assertIs(page_assets(1, 2, 404), False)

    # run 11, flip p is given -> p = None (default file, PROJECT_ROOT patched)
    def test_run11_default_path(self):
        root = Path(self.temp.name)
        (root / "data").mkdir()
        (root / "data" / "assets.json").write_text(json.dumps({"assets": [CHAIR, LAPTOP]}), encoding="utf-8")
        with patch("src.page_assets.PROJECT_ROOT", root):
            self.assertEqual(page_assets(1, 2), ([CHAIR, LAPTOP], 1))

    # run 12, flip s isnt less than 1 -> s = 0
    def test_run12_page_size_too_small(self):
        self.assertIs(page_assets(1, 0, self.path), False)

    # run 13, flip s is an int -> s = "2"
    def test_run13_page_size_not_int(self):
        self.assertIs(page_assets(1, "2", self.path), False)

    # run 14, flip g isnt less than 1 -> g = 0
    def test_run14_page_too_small(self):
        self.assertIs(page_assets(0, 2, self.path), False)

    # run 15, flip g is an int -> g = "1"
    def test_run15_page_not_int(self):
        self.assertIs(page_assets("1", 2, self.path), False)


if __name__ == "__main__":
    unittest.main()