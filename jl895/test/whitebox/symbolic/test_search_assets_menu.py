# white box testing - symbolic execution
# tool: unittest
# one test per path in the symbolic tree, each comment gives the path condition (PC)
# symbols: ch = menu choice, q = search typed in, R = result from search_assets,
#          a = R[0], v = a["value"], whole(x) means x is all digits
# num(x) means x is an int or float (not bool) and finite
# the while loop is unrolled to 1 pass and then ch = "" to go back

import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from src.search_assets import search_assets_menu

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
MONITOR = {"asset_id": 2, "name": "Dell Monitor", "category": "Electronics",
           "value": 200.0, "status": "In Use", "location": "Warehouse"}


class TestSearchAssetsMenuSymbolic(unittest.TestCase):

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
            result = search_assets_menu(self.path)
        return result, output.getvalue()

    # P1, ch = "" -> True
    def test_p1_go_back(self):
        result, output = self.run_menu("")
        self.assertIs(result, True)
        self.assertNotIn("Enter the", output)

    # P2, ch not in {"", 1, 2} -> "Invalid option"
    def test_p2_invalid_choice(self):
        result, output = self.run_menu("x", "")
        self.assertIs(result, True)
        self.assertIn("Invalid option", output)

    # P3, ch in {1, 2} and q = "" -> "Search cannot be blank"
    def test_p3_blank_search(self):
        result, output = self.run_menu("1", "   ", "")
        self.assertIn("Search cannot be blank", output)

    # P4, ch = 2 and q != "" and not whole(q) -> "Asset id must be a positive whole number"
    def test_p4_id_not_whole(self):
        result, output = self.run_menu("2", "one", "")
        self.assertIn("Asset id must be a positive whole number", output)

    # P5, ch = 2 and whole(q) and int(q) <= 0 -> "Asset id must be a positive whole number"
    def test_p5_id_zero(self):
        result, output = self.run_menu("2", "0", "")
        self.assertIn("Asset id must be a positive whole number", output)

    # P6, ch in {1, 2} and q ok and not list(R) -> "Unable to load assets", False
    def test_p6_load_failed(self):
        self.write_json({"assets": "none"})
        result, output = self.run_menu("1", "dell")
        self.assertIs(result, False)
        self.assertIn("Unable to load assets", output)

    # P7, ch = 1 and q ok and list(R) and len(R) = 0 -> "No assets found"
    def test_p7_nothing_found(self):
        result, output = self.run_menu("1", "desk", "")
        self.assertIn("No assets found for name 'desk'", output)
        self.assertNotIn("Assets found", output)

    # P8, ch = 1 and len(R) = 1 and num(v) -> v to 2 decimal places, "Assets found: 1"
    def test_p8_name_found_number_value(self):
        result, output = self.run_menu("1", "dell", "")
        self.assertIn("      750.00\n", output)
        self.assertIn("Assets found: 1", output)

    # P9, ch = 1 and len(R) = 1 and not num(v) and v != None -> v as it is
    def test_p9_text_value(self):
        self.write_json({"assets": [dict(LAPTOP, value="free")]})
        result, output = self.run_menu("1", "dell", "")
        self.assertIn("free\n", output)
        self.assertIn("Assets found: 1", output)

    # P10, ch = 1 and len(R) = 1 and v = None -> N/A
    def test_p10_no_value(self):
        self.write_json({"assets": [dict(LAPTOP, value=None)]})
        result, output = self.run_menu("1", "dell", "")
        self.assertIn("N/A\n", output)

    # P11, ch = 1 and len(R) = 2 -> both rows in the file order, "Assets found: 2"
    def test_p11_two_found(self):
        self.write_json({"assets": [LAPTOP, MONITOR]})
        result, output = self.run_menu("1", "dell", "")
        self.assertLess(output.index("Dell Laptop"), output.index("Dell Monitor"))
        self.assertIn("Assets found: 2", output)

    # P12, ch = 2 and whole(q) and int(q) > 0 and len(R) = 1 -> that row, "Assets found: 1"
    def test_p12_id_found(self):
        self.write_json({"assets": [LAPTOP, MONITOR]})
        result, output = self.run_menu("2", "2", "")
        self.assertIn("Dell Monitor", output)
        self.assertNotIn("Dell Laptop", output)
        self.assertIn("Assets found: 1", output)


if __name__ == "__main__":
    unittest.main()