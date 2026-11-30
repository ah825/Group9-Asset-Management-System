# white box testing - concolic testing
# tool: unittest
# start with one concrete input, write down its path condition (PC), then flip one condition
# at a time (last one first) and pick a new input that makes the new PC true
# symbols: ch = menu choice, A = assets loaded for the options, O = options list, pk = number picked,
#          mn / mx = min / max text typed, R = results from filter_assets, v = R[0]["value"]
# each run makes one real menu choice and then presses enter to go back

import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from src.filter_assets import filter_assets_menu

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture",
        "value": 120.0, "status": "In Use", "location": "Office"}


class TestFilterAssetsMenuConcolic(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_json({"assets": [LAPTOP, DESK]})

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    def run_menu(self, *answers):
        output = io.StringIO()
        with patch("builtins.input", side_effect=list(answers)), redirect_stdout(output):
            result = filter_assets_menu(self.path)
        return result, output.getvalue()

    # run 1 (starting input), ch = "1", pk = "1", then ch = ""
    # PC: ch ≠ "" ∧ ch ∈ {1, 2, 3} ∧ list(A) ∧ len(O) > 0 ∧ pk ≠ "" ∧ pk is a number ∧ 1 ≤ pk ≤ len(O)
    #     ∧ list(R) ∧ len(R) > 0 ∧ num(v)
    def test_run1_starting_input(self):
        result, output = self.run_menu("1", "1", "")
        self.assertIs(result, True)
        self.assertIn("Dell Laptop", output)
        self.assertIn("750.00", output)
        self.assertIn("Matching assets: 1", output)

    # run 2, flip num(v) -> v = "cheap"
    def test_run2_value_not_number(self):
        self.write_json({"assets": [dict(LAPTOP, value="cheap"), DESK]})
        result, output = self.run_menu("1", "1", "")
        self.assertIn("cheap", output)

    # run 3, flip len(R) > 0 -> needs another filter first so nothing matches, ch = "4" with 0 to 1 then ch = "1"
    def test_run3_no_results(self):
        result, output = self.run_menu("4", "0", "1", "1", "1", "")
        self.assertIn("No assets match the current filters.", output.split("Existing category options:")[1])

    # run 4, flip pk ≤ len(O) -> pk = "3"
    def test_run4_pick_too_big(self):
        result, output = self.run_menu("1", "3", "")
        self.assertIn("Invalid option", output)

    # run 5, flip 1 ≤ pk -> pk = "0"
    def test_run5_pick_too_small(self):
        result, output = self.run_menu("1", "0", "")
        self.assertIn("Invalid option", output)

    # run 6, flip pk is a number -> pk = "first"
    def test_run6_pick_not_number(self):
        result, output = self.run_menu("1", "first", "")
        self.assertIn("Invalid option", output)

    # run 7, flip pk ≠ "" -> pk = "" (removes the filter so both assets show)
    def test_run7_pick_blank(self):
        result, output = self.run_menu("1", "", "")
        self.assertIn("Matching assets: 2", output)

    # run 8, flip len(O) > 0 -> no asset has a category
    def test_run8_no_options(self):
        self.write_json({"assets": [{"asset_id": 1, "name": "Box"}]})
        result, output = self.run_menu("1", "")
        self.assertIn("There are no category values to filter by", output)

    # run 9, flip list(A) -> the file is missing
    def test_run9_load_failed(self):
        self.path.unlink()
        result, output = self.run_menu("1", "")
        self.assertIn("Unable to load assets", output)

    # run 10, flip ch ∈ {1, 2, 3} -> ch = "4" with mn = "100", mx = "800"
    # new PC: ch = 4 ∧ mn, mx are numbers ∧ finite ∧ ≥ 0 ∧ mn ≤ mx ∧ list(R) ∧ len(R) > 0
    def test_run10_value_range(self):
        result, output = self.run_menu("4", "100", "800", "")
        self.assertIn("Matching assets: 2", output)

    # run 11, flip len(R) > 0 -> mn = "800", mx = "900"
    def test_run11_value_range_no_results(self):
        result, output = self.run_menu("4", "800", "900", "")
        self.assertIn("No assets match the current filters.", output)

    # run 12, flip list(R) -> the file is broken
    def test_run12_value_range_results_failed(self):
        self.path.write_text("[", encoding="utf-8")
        result, output = self.run_menu("4", "100", "800", "")
        self.assertIn("Unable to filter assets", output)

    # run 13, flip mn ≤ mx -> mn = "900", mx = "100"
    def test_run13_min_more_than_max(self):
        result, output = self.run_menu("4", "900", "100", "")
        self.assertIn("Minimum value cannot be more than maximum value", output)

    # run 14, flip ≥ 0 -> mx = "-100"
    def test_run14_negative(self):
        result, output = self.run_menu("4", "100", "-100", "")
        self.assertIn("Values must be non-negative numbers", output)

    # run 15, flip finite -> mn = "inf"
    def test_run15_not_finite(self):
        result, output = self.run_menu("4", "inf", "800", "")
        self.assertIn("Values must be non-negative numbers", output)

    # run 16, flip mn, mx are numbers -> mn = "hundred"
    def test_run16_not_number(self):
        result, output = self.run_menu("4", "hundred", "800", "")
        self.assertIn("Values must be non-negative numbers", output)

    # run 17, flip ch = 4 -> ch = "5"
    def test_run17_clear(self):
        result, output = self.run_menu("5", "")
        self.assertIn("Filters cleared", output)

    # run 18, flip ch = 5 -> ch = "6"
    def test_run18_invalid_choice(self):
        result, output = self.run_menu("6", "")
        self.assertIn("Invalid option", output)

    # run 19, flip ch ≠ "" -> ch = "" (go straight back)
    def test_run19_go_back(self):
        result, output = self.run_menu("")
        self.assertIs(result, True)
        self.assertNotIn("Matching assets", output)


if __name__ == "__main__":
    unittest.main()