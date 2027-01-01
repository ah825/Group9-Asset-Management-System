# white box testing - concolic testing
# tool: unittest
# run 1 uses a real input, then each run after it flips one condition from the path, starting from the last
# c = count, l = location, p = file_path, D = file data, A = list of assets
# a = first asset, s = its status, k = its location, b = second asset
# the available assets are the ones that havent been skipped

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.pick_assets import pick_assets

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
CHAIR = {"asset_id": 2, "name": "Office Chair", "category": "Furniture",
         "value": 60.0, "status": "In Use", "location": "Office"}
VAN = {"asset_id": 3, "name": "Van", "category": "Vehicles",
       "value": 9000.0, "status": "In Use", "location": "Warehouse"}


class TestPickAssetsConcolic(unittest.TestCase):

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

    # run 1 (starting input), c = 2, l = "office", A = [LAPTOP, CHAIR], so s = "Available" and k = "Office"
    # path: c is an int and c isnt less than 1 and l is given and l is a str and l isnt blank
    #       and p is given and p is str/Path and file opens and valid json
    #       and D is a dict and A is a list and A isnt empty
    #       and a is a dict and s is a str and s isnt retired and k is a str and k matches l
    #       and b isnt skipped and c isnt less than the available assets
    def test_run1_starting_input(self):
        self.assertCountEqual(pick_assets(2, "office", self.path), [LAPTOP, CHAIR])

    # run 2, flip c isnt less than the available assets -> c = 1 (only one of them is picked)
    def test_run2_fewer_than_available(self):
        self.assertIn(pick_assets(1, "office", self.path), ([LAPTOP], [CHAIR]))

    # run 3, flip b isnt skipped -> b is retired
    def test_run3_second_asset_skipped(self):
        self.write_assets(LAPTOP, dict(CHAIR, status="Retired"))
        self.assertEqual(pick_assets(2, "office", self.path), [LAPTOP])

    # run 4, flip k matches l -> k = "Warehouse" (the laptop is skipped)
    def test_run4_location_different(self):
        self.write_assets(dict(LAPTOP, location="Warehouse"), CHAIR)
        self.assertEqual(pick_assets(2, "office", self.path), [CHAIR])

    # run 5, flip k is a str -> k = None
    def test_run5_asset_location_not_string(self):
        self.write_assets(dict(LAPTOP, location=None), CHAIR)
        self.assertEqual(pick_assets(2, "office", self.path), [CHAIR])

    # run 6, flip s isnt retired -> s = "Retired"
    def test_run6_asset_retired(self):
        self.write_assets(dict(LAPTOP, status="Retired"), CHAIR)
        self.assertEqual(pick_assets(2, "office", self.path), [CHAIR])

    # run 7, flip s is a str -> s = None (it isnt retired so it is still picked)
    def test_run7_status_not_string(self):
        laptop = dict(LAPTOP, status=None)
        self.write_assets(laptop, CHAIR)
        self.assertCountEqual(pick_assets(2, "office", self.path), [laptop, CHAIR])

    # run 8, flip a is a dict -> a = "Laptop"
    def test_run8_asset_not_dict(self):
        self.write_assets("Laptop", CHAIR)
        self.assertEqual(pick_assets(2, "office", self.path), [CHAIR])

    # run 9, flip A isnt empty -> A = [] (loop never runs)
    def test_run9_no_assets(self):
        self.write_assets()
        self.assertEqual(pick_assets(2, "office", self.path), [])

    # run 10, flip A is a list -> A = 5
    def test_run10_assets_not_list(self):
        self.write_json({"assets": 5})
        self.assertIs(pick_assets(2, "office", self.path), False)

    # run 11, flip D is a dict -> D = [LAPTOP]
    def test_run11_data_not_dict(self):
        self.write_json([LAPTOP])
        self.assertIs(pick_assets(2, "office", self.path), False)

    # run 12, flip valid json -> file holds "{assets"
    def test_run12_invalid_json(self):
        self.path.write_text("{assets", encoding="utf-8")
        self.assertIs(pick_assets(2, "office", self.path), False)

    # run 13, flip file opens -> p is a missing file
    def test_run13_file_missing(self):
        self.assertIs(pick_assets(2, "office", Path(self.temp.name) / "gone.json"), False)

    # run 14, flip p is str/Path -> p = 404
    def test_run14_path_wrong_type(self):
        self.assertIs(pick_assets(2, "office", 404), False)

    # run 15, flip p is given -> p = None (default file, PROJECT_ROOT patched)
    def test_run15_default_path(self):
        root = Path(self.temp.name)
        (root / "data").mkdir()
        (root / "data" / "assets.json").write_text(json.dumps({"assets": [CHAIR]}), encoding="utf-8")
        with patch("src.pick_assets.PROJECT_ROOT", root):
            self.assertEqual(pick_assets(2, "office"), [CHAIR])

    # run 16, flip l isnt blank -> l = "  "
    def test_run16_location_blank(self):
        self.assertIs(pick_assets(2, "  ", self.path), False)

    # run 17, flip l is a str -> l = 1
    def test_run17_location_not_string(self):
        self.assertIs(pick_assets(2, 1, self.path), False)

    # run 18, flip l is given -> l = None (every location is used so the van is picked as well)
    def test_run18_no_location(self):
        self.write_assets(LAPTOP, VAN)
        self.assertCountEqual(pick_assets(2, None, self.path), [LAPTOP, VAN])

    # run 19, flip c isnt less than 1 -> c = 0
    def test_run19_count_too_small(self):
        self.assertIs(pick_assets(0, "office", self.path), False)

    # run 20, flip c is an int -> c = "2"
    def test_run20_count_not_int(self):
        self.assertIs(pick_assets("2", "office", self.path), False)


if __name__ == "__main__":
    unittest.main()