# white box testing - loop testing
# tool: unittest
# compare_assets has 4 simple loops, one after the other:
#   loop 1, "for asset_id in (first_id, second_id)" checks both ids, it does 2 passes or stops after 1
#   loop 2, "for asset in assets" finds the two assets, tested with 0, 1, 2, m, n-1, n and n+1 passes (n = 10, m = 5)
#   loop 3, "for field in COMPARE_FIELDS" compares the details, it always does 5 passes or isnt reached at all
#   loop 4, "for value in ..." checks both values, it does 2 passes or stops after 1

import json
import tempfile
import unittest
from pathlib import Path

from src.compare_assets import compare_assets

N = 10
M = 5


class TestCompareAssetsLoop(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # writes a file with one asset for each value given, the ids start at 1
    def write_values(self, values):
        self.write_json({"assets": [
            {"asset_id": i, "name": f"Asset {i:02d}", "category": "Electronics",
             "status": "Available", "location": "Office", "value": value}
            for i, value in enumerate(values, 1)]})

    # writes a file with the given number of assets worth 100, 200, 300 and so on
    def write_assets(self, count):
        self.write_values([i * 100 for i in range(1, count + 1)])

    # compares the first asset with the last one, so loop 2 has to get to the end of the file
    def check_first_and_last(self, count):
        self.write_assets(count)
        missing, details, difference = compare_assets(1, count, self.path)
        self.assertEqual(missing, [])
        self.assertEqual(details[0], ("name", "Asset 01", f"Asset {count:02d}", False))
        self.assertEqual(difference, (count - 1) * 100)

    # loop 1, checking the ids

    # L1, 1 pass, it stops at the first id
    def test_l1_ids_one_pass(self):
        self.write_assets(2)
        self.assertIs(compare_assets(0, 2, self.path), False)

    # L2, 2 passes, it stops at the second id
    def test_l2_ids_stops_on_second_pass(self):
        self.write_assets(2)
        self.assertIs(compare_assets(1, 0, self.path), False)

    # L3, 2 passes, both ids are fine so it carries on
    def test_l3_ids_two_passes(self):
        self.write_assets(2)
        self.assertEqual(compare_assets(1, 2, self.path)[0], [])

    # loop 2, finding the two assets

    # L4, skip the loop (0 passes)
    def test_l4_assets_zero_passes(self):
        self.write_assets(0)
        self.assertEqual(compare_assets(1, 2, self.path), ([1, 2], [], None))

    # L5, 1 pass, only one of the assets can be found
    def test_l5_assets_one_pass(self):
        self.write_assets(1)
        self.assertEqual(compare_assets(1, 2, self.path), ([2], [], None))

    # L6, 2 passes
    def test_l6_assets_two_passes(self):
        self.check_first_and_last(2)

    # L7, m passes
    def test_l7_assets_m_passes(self):
        self.check_first_and_last(M)

    # L8, n - 1 passes
    def test_l8_assets_n_minus_one_passes(self):
        self.check_first_and_last(N - 1)

    # L9, n passes
    def test_l9_assets_n_passes(self):
        self.check_first_and_last(N)

    # L10, n + 1 passes
    def test_l10_assets_n_plus_one_passes(self):
        self.check_first_and_last(N + 1)

    # L11, n passes, the second asset is found in an earlier pass than the first
    def test_l11_assets_found_in_other_order(self):
        self.write_assets(N)
        missing, details, difference = compare_assets(N, 1, self.path)
        self.assertEqual(details[0], ("name", f"Asset {N:02d}", "Asset 01", False))

    # L12, n passes, nothing is found in any of them
    def test_l12_assets_never_found(self):
        self.write_assets(N)
        self.assertEqual(compare_assets(N + 1, N + 2, self.path), ([N + 1, N + 2], [], None))

    # L13, loop carries on after skipping junk with continue
    def test_l13_continue_inside_loop(self):
        laptop = {"asset_id": 1, "name": "Laptop", "value": 500}
        phone = {"asset_id": 2, "name": "Phone", "value": 100}
        self.write_json({"assets": ["junk", laptop, None, {"asset_id": "2"}, phone]})
        missing, details, difference = compare_assets(1, 2, self.path)
        self.assertEqual(missing, [])
        self.assertEqual(details[0], ("name", "Laptop", "Phone", False))
        self.assertEqual(difference, 400)

    # L14, every pass is skipped
    def test_l14_continue_every_pass(self):
        self.write_json({"assets": ["junk"] * N})
        self.assertEqual(compare_assets(1, 2, self.path), ([1, 2], [], None))

    # loop 3, comparing the details

    # L15, not reached, an asset is missing so there are no details
    def test_l15_details_not_reached(self):
        self.write_assets(2)
        self.assertEqual(compare_assets(1, 3, self.path), ([3], [], None))

    # L16, 5 passes, one for each detail in order
    def test_l16_details_five_passes(self):
        self.write_assets(2)
        self.assertEqual(compare_assets(1, 2, self.path)[1], [
            ("name", "Asset 01", "Asset 02", False),
            ("category", "Electronics", "Electronics", True),
            ("status", "Available", "Available", True),
            ("location", "Office", "Office", True),
            ("value", 100, 200, False),
        ])

    # loop 4, checking the values

    # L17, 1 pass, it stops at the first value
    def test_l17_values_one_pass(self):
        self.write_values(["cheap", 200])
        self.assertIsNone(compare_assets(1, 2, self.path)[2])

    # L18, 2 passes, it stops at the second value
    def test_l18_values_stops_on_second_pass(self):
        self.write_values([100, "cheap"])
        self.assertIsNone(compare_assets(1, 2, self.path)[2])

    # L19, 2 passes, both values are fine so there is a difference
    def test_l19_values_two_passes(self):
        self.write_values([100, 250])
        self.assertEqual(compare_assets(1, 2, self.path)[2], 150)


if __name__ == "__main__":
    unittest.main()