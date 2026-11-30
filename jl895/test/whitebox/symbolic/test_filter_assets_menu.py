# white box testing - symbolic execution
# tool: unittest
# one test per path in the symbolic tree, each comment gives the path condition (PC)
# symbols: ch = menu choice, A = assets loaded for the options, O = options list, pk = number picked,
#          mn / mx = min / max text typed, R = results from filter_assets, r = R[0], v = r["value"]
# the while loop is unrolled to 1 pass and then ch = "" to go back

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


class TestFilterAssetsMenuSymbolic(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_json({"assets": [LAPTOP]})

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    def run_menu(self, *answers):
        output = io.StringIO()
        with patch("builtins.input", side_effect=list(answers)), redirect_stdout(output):
            result = filter_assets_menu(self.path)
        return result, output.getvalue()

    # P1, ch = "" -> True
    def test_p1_go_back(self):
        result, output = self.run_menu("")
        self.assertIs(result, True)

    # P2, ch ∉ {"", 1, 2, 3, 4, 5} -> "Invalid option"
    def test_p2_invalid_choice(self):
        result, output = self.run_menu("x", "")
        self.assertIn("Invalid option", output)

    # P3, ch ∈ {1, 2, 3} ∧ ¬list(A) -> "Unable to load assets"
    def test_p3_load_failed(self):
        self.write_json({"assets": "none"})
        result, output = self.run_menu("1", "")
        self.assertIn("Unable to load assets", output)

    # P4, ch ∈ {1, 2, 3} ∧ list(A) ∧ len(O) = 0 -> "There are no ... values"
    def test_p4_no_options(self):
        self.write_json({"assets": []})
        result, output = self.run_menu("2", "")
        self.assertIn("There are no status values to filter by", output)

    # P5, ch ∈ {1, 2, 3} ∧ len(O) > 0 ∧ pk ≠ "" ∧ ¬(pk is a number from 1 to len(O)) -> "Invalid option"
    def test_p5_bad_pick(self):
        result, output = self.run_menu("1", "2", "")
        self.assertIn("Invalid option", output)

    # P6, ch ∈ {1, 2, 3} ∧ len(O) > 0 ∧ pk = "" -> filter removed, all assets shown
    def test_p6_blank_pick(self):
        result, output = self.run_menu("3", "", "")
        self.assertIn("Matching assets: 1", output)
        self.assertIn("Current filters: none", output.split("Matching assets")[1])

    # P7, ch ∈ {1, 2, 3} ∧ 1 ≤ pk ≤ len(O) ∧ len(R) > 0 ∧ num(v) -> table with v to 2 decimal places
    def test_p7_good_pick_number_value(self):
        result, output = self.run_menu("1", "1", "")
        self.assertIn("750.00", output)
        self.assertIn("Matching assets: 1", output)

    # P8, ch ∈ {1, 2, 3} ∧ 1 ≤ pk ≤ len(O) ∧ len(R) > 0 ∧ ¬num(v) ∧ v ≠ None -> table with v as it is
    def test_p8_good_pick_text_value(self):
        self.write_json({"assets": [dict(LAPTOP, value="free")]})
        result, output = self.run_menu("1", "1", "")
        self.assertIn("free", output)

    # P9, ch ∈ {1, 2, 3} ∧ 1 ≤ pk ≤ len(O) ∧ len(R) > 0 ∧ v = None -> table with N/A
    def test_p9_good_pick_no_value(self):
        self.write_json({"assets": [dict(LAPTOP, value=None)]})
        result, output = self.run_menu("1", "1", "")
        self.assertIn("N/A", output)

    # P10, ch = 4 ∧ float(mn) or float(mx) fails -> "Values must be non-negative numbers"
    def test_p10_value_not_number(self):
        result, output = self.run_menu("4", "ten", "", "")
        self.assertIn("Values must be non-negative numbers", output)

    # P11, ch = 4 ∧ numbers ∧ (¬finite(mn) ∨ ¬finite(mx) ∨ mn < 0 ∨ mx < 0) -> "Values must be non-negative numbers"
    def test_p11_value_negative_or_not_finite(self):
        result, output = self.run_menu("4", "-1", "", "")
        self.assertIn("Values must be non-negative numbers", output)

    # P12, ch = 4 ∧ valid numbers ∧ mn > mx -> "Minimum value cannot be more than maximum value"
    def test_p12_min_more_than_max(self):
        result, output = self.run_menu("4", "9", "1", "")
        self.assertIn("Minimum value cannot be more than maximum value", output)

    # P13, ch = 4 ∧ valid range ∧ ¬list(R) -> "Unable to filter assets"
    def test_p13_results_failed(self):
        self.path.write_text("not json", encoding="utf-8")
        result, output = self.run_menu("4", "1", "2", "")
        self.assertIn("Unable to filter assets", output)

    # P14, ch = 4 ∧ valid range ∧ list(R) ∧ len(R) = 0 -> "No assets match"
    def test_p14_no_results(self):
        result, output = self.run_menu("4", "1", "2", "")
        self.assertIn("No assets match the current filters.\nMatching assets: 0", output)

    # P15, ch = 4 ∧ valid range ∧ len(R) > 0 -> table
    def test_p15_results(self):
        result, output = self.run_menu("4", "700", "800", "")
        self.assertIn("Dell Laptop", output)
        self.assertIn("Matching assets: 1", output)

    # P16, ch = 5 -> "Filters cleared"
    def test_p16_clear(self):
        result, output = self.run_menu("5", "")
        self.assertIn("Filters cleared", output)
        self.assertNotIn("Matching assets", output)


if __name__ == "__main__":
    unittest.main()