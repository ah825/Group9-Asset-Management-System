# white box testing - loop testing
# tool: unittest, input() is faked with patch
# run_feature has 6 loops, n = 10 and m = 5:
#   loop 1, "for record in assets" looks for the asset and stops when it is found,
#           tested with 0, 1, 2, m, n-1, n and n+1 passes
#   loop 2, "for field in (...)" asks for the new details, it does 5 passes, or 3 if the value isnt a number
#   loop 3, "for group in find_duplicate_assets(...)" tested with 0, 1, 2 and m passes
#   loop 4, "for asset in group" is inside loop 3, tested with 2, 3 and m passes as a group always has 2 or more
#   loop 5, "for category, value in values.items()" tested with 0, 1, 2, m and n passes
#   loop 6, "for number in ids.split(...)" tested with 1, 2, m and n passes, it always does at least 1

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.main import run_feature

N = 10
M = 5


class TestRunFeatureLoop(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    # writes an asset for each name, the ids start at 1 and each value is 1000 more than the last
    def write_assets(self, names, category="Electronics"):
        assets = [{"asset_id": i, "name": name, "category": category, "value": i * 1000,
                   "status": "Available", "location": "Office"} for i, name in enumerate(names, start=1)]
        self.path.write_text(json.dumps({"assets": assets}), encoding="utf-8")
        return assets

    # writes the given number of assets, all with different names
    def write_count(self, count):
        return self.write_assets([f"Asset {i}" for i in range(1, count + 1)])

    # types the answers in and checks they were all asked for
    def run_it(self, name, *answers):
        with patch("builtins.input", side_effect=list(answers)) as typed:
            result = run_feature(name, self.path)
        self.assertEqual(typed.call_count, len(answers))
        return result

    def read_assets(self):
        return json.loads(self.path.read_text(encoding="utf-8"))["assets"]

    # loop 1, looking for the asset, electronics cost 5 percent to insure so each asset has a different cost

    # L1, skip the loop (0 passes)
    def test_l1_find_zero_passes(self):
        self.write_count(0)
        self.assertEqual(self.run_it("Calculate insurance cost", "1"), "No asset has that id")

    # L2, 1 pass, the first asset is the right one so the rest arent looked at
    def test_l2_find_one_pass(self):
        self.write_count(N)
        self.assertEqual(self.run_it("Calculate insurance cost", "1"), 50.0)

    # L3, 2 passes
    def test_l3_find_two_passes(self):
        self.write_count(N)
        self.assertEqual(self.run_it("Calculate insurance cost", "2"), 100.0)

    # L4, m passes
    def test_l4_find_m_passes(self):
        self.write_count(N)
        self.assertEqual(self.run_it("Calculate insurance cost", "5"), 250.0)

    # L5, n - 1 passes
    def test_l5_find_n_minus_one_passes(self):
        self.write_count(N)
        self.assertEqual(self.run_it("Calculate insurance cost", "9"), 450.0)

    # L6, n passes, the last asset is the right one
    def test_l6_find_n_passes(self):
        self.write_count(N)
        self.assertEqual(self.run_it("Calculate insurance cost", "10"), 500.0)

    # L7, n + 1 passes
    def test_l7_find_n_plus_one_passes(self):
        self.write_count(N + 1)
        self.assertEqual(self.run_it("Calculate insurance cost", "11"), 550.0)

    # L8, n passes and none of them are the right one
    def test_l8_find_n_passes_not_found(self):
        self.write_count(N)
        self.assertEqual(self.run_it("Calculate insurance cost", "11"), "No asset has that id")

    # loop 2, asking for the new details

    # L9, not reached because the asset doesnt exist
    def test_l9_details_not_reached(self):
        assets = self.write_count(2)
        self.assertEqual(self.run_it("Edit an asset", "3"), "No asset has that id")
        self.assertEqual(self.read_assets(), assets)

    # L10, 5 passes and every one is skipped
    def test_l10_details_every_pass_skipped(self):
        assets = self.write_count(2)
        self.assertIs(self.run_it("Edit an asset", "1", "", "", "", "", ""), True)
        self.assertEqual(self.read_assets(), assets)

    # L11, 5 passes and none are skipped
    def test_l11_details_no_passes_skipped(self):
        assets = self.write_count(2)
        self.assertIs(self.run_it("Edit an asset", "1", "Van", "Vehicles", "9000", "In Use", "Depot"), True)
        self.assertEqual(self.read_assets(), [
            {"asset_id": 1, "name": "Van", "category": "Vehicles", "value": 9000,
             "status": "In Use", "location": "Depot"}, assets[1]])

    # L12, 5 passes, only the first and last arent skipped
    def test_l12_details_first_and_last(self):
        assets = self.write_count(2)
        self.assertIs(self.run_it("Edit an asset", "2", "Van", "", "", "", "Depot"), True)
        self.assertEqual(self.read_assets(), [assets[0], dict(assets[1], name="Van", location="Depot")])

    # L13, 3 passes, the loop is left early because the value isnt a number
    def test_l13_details_left_early(self):
        assets = self.write_count(2)
        self.assertIs(self.run_it("Edit an asset", "1", "Van", "Vehicles", "lots"), False)
        self.assertEqual(self.read_assets(), assets)

    # loop 3 and loop 4, putting the groups of duplicates into one list

    # L14, loop 3 is skipped (0 passes)
    def test_l14_no_groups(self):
        self.write_count(N)
        self.assertEqual(self.run_it("Find duplicate assets"), [])

    # L15, loop 3 does 1 pass and loop 4 does 2
    def test_l15_one_group_of_two(self):
        assets = self.write_assets(["Desk", "Chair", "Desk"])
        self.assertEqual(self.run_it("Find duplicate assets"), [assets[0], assets[2]])

    # L16, loop 3 does 1 pass and loop 4 does m
    def test_l16_one_group_of_m(self):
        assets = self.write_assets(["Desk"] * M)
        self.assertEqual(self.run_it("Find duplicate assets"), assets)

    # L17, loop 3 does 2 passes and loop 4 does 2 then 3
    def test_l17_two_groups(self):
        assets = self.write_assets(["Desk", "Chair", "Chair", "Desk", "Chair"])
        self.assertEqual(self.run_it("Find duplicate assets"),
                         [assets[0], assets[3], assets[1], assets[2], assets[4]])

    # L18, loop 3 does m passes and loop 4 does 2 each time
    def test_l18_m_groups(self):
        names = [f"Asset {i}" for i in range(M)]
        assets = self.write_assets(names + names)
        expected = []
        for i in range(M):
            expected += [assets[i], assets[i + M]]
        self.assertEqual(self.run_it("Find duplicate assets"), expected)

    # loop 5, writing out the value of each category

    # makes a file with one asset in each category and checks they are all in the result
    def check_categories(self, count):
        assets = self.write_count(count)
        for i, asset in enumerate(assets, start=1):
            asset["category"] = f"type {i}"
        self.path.write_text(json.dumps({"assets": assets}), encoding="utf-8")
        self.assertEqual(self.run_it("Value by category"),
                         {f"type {i}": f"total {i},000.00, average {i},000.00" for i in range(1, count + 1)})

    # L19, skip the loop (0 passes)
    def test_l19_categories_zero_passes(self):
        self.check_categories(0)

    # L20, 1 pass
    def test_l20_categories_one_pass(self):
        self.check_categories(1)

    # L21, 2 passes
    def test_l21_categories_two_passes(self):
        self.check_categories(2)

    # L22, m passes
    def test_l22_categories_m_passes(self):
        self.check_categories(M)

    # L23, n passes
    def test_l23_categories_n_passes(self):
        self.check_categories(N)

    # loop 6, turning the ids into numbers

    # types in the ids from 1 up to the count and checks they were all used
    def check_budget(self, count):
        self.write_count(N)
        ids = ",".join(str(i) for i in range(1, count + 1))
        budget = self.run_it("Replacement budget", ids, "")
        self.assertEqual(budget["replacement_count"], count)
        self.assertEqual(budget["total_budget"], sum(i * 1000 for i in range(1, count + 1)))

    # L24, 1 pass
    def test_l24_ids_one_pass(self):
        self.check_budget(1)

    # L25, 2 passes
    def test_l25_ids_two_passes(self):
        self.check_budget(2)

    # L26, m passes
    def test_l26_ids_m_passes(self):
        self.check_budget(M)

    # L27, n passes
    def test_l27_ids_n_passes(self):
        self.check_budget(N)

    # L28, left on the second pass because the id isnt a number
    def test_l28_ids_left_early(self):
        self.write_count(N)
        self.assertIs(self.run_it("Replacement budget", "1,two,3", ""), False)


if __name__ == "__main__":
    unittest.main()