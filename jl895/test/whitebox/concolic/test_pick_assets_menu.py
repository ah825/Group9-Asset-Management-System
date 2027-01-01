# white box testing - concolic testing
# tool: unittest
# run 1 uses real answers, then each run after it flips one condition from the path, starting from the last
# n = number typed in, c = n as an int, l = location typed in, A = list of assets in the file
# R = the assets that pick_assets returns

import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from src.pick_assets import pick_assets_menu

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
CHAIR = {"asset_id": 2, "name": "Office Chair", "category": "Furniture",
         "value": 60.0, "status": "In Use", "location": "Office"}
VAN = {"asset_id": 3, "name": "Van", "category": "Vehicles",
       "value": 9000.0, "status": "In Use", "location": "Warehouse"}

BAD_NUMBER = "Enter a whole number of at least 1\n"


class TestPickAssetsMenuConcolic(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_assets(LAPTOP, CHAIR)

    def tearDown(self):
        self.temp.cleanup()

    def write_assets(self, *assets):
        self.path.write_text(json.dumps({"assets": list(assets)}), encoding="utf-8")

    def run_menu(self, *answers):
        output = io.StringIO()
        with patch("builtins.input", side_effect=list(answers)), redirect_stdout(output):
            result = pick_assets_menu(self.path)
        return result, output.getvalue()

    # the names in the first table, they are sorted because the order is random
    def picked_names(self, output):
        rows = output.split("-\n")[1].split("\n\n")[0].splitlines()
        return sorted(row[6:31].strip() for row in rows)

    # run 1 (starting input), n = "2", l = "office", A = [LAPTOP, CHAIR], then n = "" to go back
    # path: n isnt blank and n is a whole number and c isnt less than 1 and l isnt blank
    #       and R is a list and R isnt empty and R doesnt have fewer than c and the next n is blank
    def test_run1_starting_input(self):
        result, output = self.run_menu("2", "office", "")
        self.assertIs(result, True)
        self.assertIn("Assets to check: 2\n", output)
        self.assertEqual(self.picked_names(output), ["Dell Laptop", "Office Chair"])
        self.assertNotIn("You asked for", output)

    # run 2, flip the next n is blank -> next n = "1" (there is a second pick)
    def test_run2_second_pick(self):
        result, output = self.run_menu("2", "office", "1", "office", "")
        self.assertIs(result, True)
        self.assertEqual(self.picked_names(output), ["Dell Laptop", "Office Chair"])
        self.assertIn("Assets to check: 1\n", output)

    # run 3, flip R doesnt have fewer than c -> n = "3"
    def test_run3_fewer_than_asked(self):
        result, output = self.run_menu("3", "office", "")
        self.assertIs(result, True)
        self.assertIn("You asked for 3 but only 2 could be picked\n", output)
        self.assertEqual(self.picked_names(output), ["Dell Laptop", "Office Chair"])

    # run 4, flip R isnt empty -> l = "garage"
    # new path: ... and R is empty and l is given
    def test_run4_nothing_in_location(self):
        result, output = self.run_menu("2", "garage", "")
        self.assertIs(result, True)
        self.assertIn("No assets to pick from in 'garage'\n", output)

    # run 5, flip l is given -> l = "" and A = []
    def test_run5_nothing_in_file(self):
        self.write_assets()
        result, output = self.run_menu("2", "", "")
        self.assertIs(result, True)
        self.assertIn("No assets to pick from\n", output)

    # run 6, flip R is a list -> the file is broken, back to the run 1 answers
    def test_run6_load_failed(self):
        self.path.write_text("{assets", encoding="utf-8")
        result, output = self.run_menu("2", "office")
        self.assertIs(result, False)
        self.assertIn("Unable to load assets\n", output)

    # run 7, flip l isnt blank -> l = "" and A = [LAPTOP, VAN] (every location is used so the van is picked)
    def test_run7_all_locations(self):
        self.write_assets(LAPTOP, VAN)
        result, output = self.run_menu("2", "", "")
        self.assertIs(result, True)
        self.assertEqual(self.picked_names(output), ["Dell Laptop", "Van"])

    # run 8, flip c isnt less than 1 -> n = "0"
    def test_run8_number_too_small(self):
        result, output = self.run_menu("0", "")
        self.assertIs(result, True)
        self.assertIn(BAD_NUMBER, output)

    # run 9, flip n is a whole number -> n = "two"
    def test_run9_not_a_number(self):
        result, output = self.run_menu("two", "")
        self.assertIs(result, True)
        self.assertIn(BAD_NUMBER, output)

    # run 10, flip n isnt blank -> n = "" (go back straight away)
    def test_run10_go_back(self):
        result, output = self.run_menu("")
        self.assertIs(result, True)
        self.assertEqual(output, "\n Pick Assets for Audit\n")


if __name__ == "__main__":
    unittest.main()