# white box testing - concolic testing
# tool: unittest
# run 1 uses real answers, then each run after it flips one condition from the path, starting from the last
# i = first id typed in, j = second id typed in
# R = result from compare_assets, M = the missing ids in R, d = the difference in R
# f = location of the first asset, g = location of the second asset

import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from src.compare_assets import compare_assets_menu

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "status": "Available", "location": "Office", "value": 750.0}
MONITOR = {"asset_id": 2, "name": "Dell Monitor", "category": "Electronics",
           "status": "In Use", "location": "Warehouse", "value": 200.0}

NOT_POSITIVE = "Asset ids must be positive whole numbers"


class TestCompareAssetsMenuConcolic(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_assets(LAPTOP, MONITOR)

    def tearDown(self):
        self.temp.cleanup()

    def write_assets(self, *assets):
        self.path.write_text(json.dumps({"assets": list(assets)}), encoding="utf-8")

    def run_menu(self, *answers):
        output = io.StringIO()
        with patch("builtins.input", side_effect=list(answers)), redirect_stdout(output):
            result = compare_assets_menu(self.path)
        return result, output.getvalue()

    # the row for the location, split into the detail, both assets and the result
    def location_row(self, output):
        line = next(line for line in output.splitlines() if line.startswith("Location"))
        return [part.strip() for part in line.split("  ") if part.strip()]

    # run 1 (starting input), i = "1", j = "2", then enter to go back
    # path: i != "" and i is digits and j is digits and int(i) > 0 and int(j) > 0 and int(i) != int(j)
    #       and R is a tuple and M is empty and f is given and g is given and f doesnt match g and d is given
    def test_run1_starting_input(self):
        result, output = self.run_menu("1", "2", "")
        self.assertIs(result, True)
        self.assertEqual(self.location_row(output), ["Location", "Office", "Warehouse", "Different"])
        self.assertIn("Difference in value: 550.00\n", output)

    # run 2, flip d is given -> the monitor has no value
    def test_run2_no_difference(self):
        self.write_assets(LAPTOP, dict(MONITOR, value=None))
        result, output = self.run_menu("1", "2", "")
        self.assertIs(result, True)
        self.assertIn("Difference in value: N/A\n", output)

    # run 3, flip f doesnt match g -> g = "Office"
    def test_run3_same_location(self):
        self.write_assets(LAPTOP, dict(MONITOR, location="Office"))
        result, output = self.run_menu("1", "2", "")
        self.assertEqual(self.location_row(output), ["Location", "Office", "Office", "Same"])

    # run 4, flip g is given -> g = None
    def test_run4_second_location_missing(self):
        self.write_assets(LAPTOP, dict(MONITOR, location=None))
        result, output = self.run_menu("1", "2", "")
        self.assertEqual(self.location_row(output), ["Location", "Office", "N/A", "Different"])

    # run 5, flip f is given -> f = None
    def test_run5_first_location_missing(self):
        self.write_assets(dict(LAPTOP, location=None), MONITOR)
        result, output = self.run_menu("1", "2", "")
        self.assertEqual(self.location_row(output), ["Location", "N/A", "Warehouse", "Different"])

    # run 6, flip M is empty -> j = "9"
    # new path: ... and M isnt empty and M only has one id
    def test_run6_one_missing(self):
        result, output = self.run_menu("1", "9", "")
        self.assertIs(result, True)
        self.assertIn("No asset found with id 9\n", output)
        self.assertEqual(output.count("No asset found"), 1)

    # run 7, flip M only has one id -> i = "8" and j = "9"
    def test_run7_both_missing(self):
        result, output = self.run_menu("8", "9", "")
        self.assertIs(result, True)
        self.assertIn("No asset found with id 8\nNo asset found with id 9\n", output)

    # run 8, flip R is a tuple -> the file is broken, back to the run 1 answers
    def test_run8_load_failed(self):
        self.path.write_text("{assets", encoding="utf-8")
        result, output = self.run_menu("1", "2")
        self.assertIs(result, False)
        self.assertIn("Unable to load assets", output)

    # run 9, flip int(i) != int(j) -> j = "01"
    def test_run9_same_id(self):
        result, output = self.run_menu("1", "01", "")
        self.assertIs(result, True)
        self.assertIn("Enter two different asset ids", output)

    # run 10, flip int(j) > 0 -> j = "0"
    def test_run10_second_id_zero(self):
        result, output = self.run_menu("1", "0", "")
        self.assertIs(result, True)
        self.assertIn(NOT_POSITIVE, output)

    # run 11, flip int(i) > 0 -> i = "0"
    def test_run11_first_id_zero(self):
        result, output = self.run_menu("0", "2", "")
        self.assertIs(result, True)
        self.assertIn(NOT_POSITIVE, output)

    # run 12, flip j is digits -> j = "2.0"
    def test_run12_second_id_not_digits(self):
        result, output = self.run_menu("1", "2.0", "")
        self.assertIs(result, True)
        self.assertIn(NOT_POSITIVE, output)

    # run 13, flip i is digits -> i = "one"
    def test_run13_first_id_not_digits(self):
        result, output = self.run_menu("one", "2", "")
        self.assertIs(result, True)
        self.assertIn(NOT_POSITIVE, output)

    # run 14, flip i != "" -> i = "" (go back straight away)
    def test_run14_go_back(self):
        result, output = self.run_menu("")
        self.assertIs(result, True)
        self.assertEqual(output, "\n Compare Two Assets\n")


if __name__ == "__main__":
    unittest.main()