# white box testing - concolic testing
# tool: unittest
# run 1 uses real answers, then each run after it flips one condition from the path, starting from the last
# ch = menu choice, q = search typed in, R = result from search_assets
# a = first asset found, v = its value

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
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture",
        "value": 120.0, "status": "In Use", "location": "Office"}


class TestSearchAssetsMenuConcolic(unittest.TestCase):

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
            result = search_assets_menu(self.path)
        return result, output.getvalue()

    # how the first row found ends
    def first_row(self, output):
        return output.split("-\n")[1].splitlines()[0]

    # run 1 (starting input), ch = "2", q = "1", then enter to go back
    # path: ch != "" and ch in {1, 2} and q != "" and ch = 2 and q is whole and int(q) > 0
    #       and R is a list and R isnt empty and v is a number and v is finite
    def test_run1_starting_input(self):
        result, output = self.run_menu("2", "1", "")
        self.assertIs(result, True)
        self.assertIn("Dell Laptop", self.first_row(output))
        self.assertTrue(self.first_row(output).endswith("750.00"))
        self.assertIn("Assets found: 1", output)

    # run 2, flip v is finite -> v = infinity (shown as it is)
    def test_run2_value_not_finite(self):
        self.write_json({"assets": [dict(LAPTOP, value=float("inf"))]})
        result, output = self.run_menu("2", "1", "")
        self.assertTrue(self.first_row(output).endswith("inf"))

    # run 3, flip v is a number -> v = "free"
    # new path: ... and v isnt a number and v != None (shown as it is)
    def test_run3_value_not_number(self):
        self.write_json({"assets": [dict(LAPTOP, value="free")]})
        result, output = self.run_menu("2", "1", "")
        self.assertTrue(self.first_row(output).endswith("free"))

    # run 4, flip v != None -> v = None (shown as N/A)
    def test_run4_value_none(self):
        self.write_json({"assets": [dict(LAPTOP, value=None)]})
        result, output = self.run_menu("2", "1", "")
        self.assertTrue(self.first_row(output).endswith("N/A"))

    # run 5, flip R isnt empty -> q = "9"
    def test_run5_nothing_found(self):
        result, output = self.run_menu("2", "9", "")
        self.assertIs(result, True)
        self.assertIn("No assets found for asset id '9'", output)

    # run 6, flip R is a list -> the file is broken
    def test_run6_load_failed(self):
        self.path.write_text("{assets", encoding="utf-8")
        result, output = self.run_menu("2", "1")
        self.assertIs(result, False)
        self.assertIn("Unable to load assets", output)

    # run 7, flip int(q) > 0 -> q = "0"
    def test_run7_id_zero(self):
        result, output = self.run_menu("2", "0", "")
        self.assertIn("Asset id must be a positive whole number", output)

    # run 8, flip q is whole -> q = "1.0"
    def test_run8_id_not_whole(self):
        result, output = self.run_menu("2", "1.0", "")
        self.assertIn("Asset id must be a positive whole number", output)

    # run 9, flip ch = 2 -> ch = "1", q = "dell"
    # new path: ... and ch = 1 and R is a list and R isnt empty and v is a number and v is finite
    def test_run9_name_search(self):
        result, output = self.run_menu("1", "dell", "")
        self.assertIn("Dell Laptop", self.first_row(output))
        self.assertIn("Assets found: 1", output)

    # run 10, flip q != "" -> q = ""
    def test_run10_blank_search(self):
        result, output = self.run_menu("2", "", "")
        self.assertIn("Search cannot be blank", output)

    # run 11, flip ch in {1, 2} -> ch = "5"
    def test_run11_invalid_choice(self):
        result, output = self.run_menu("5", "")
        self.assertIn("Invalid option", output)

    # run 12, flip ch != "" -> ch = "" (go back straight away)
    def test_run12_go_back(self):
        result, output = self.run_menu("")
        self.assertIs(result, True)
        self.assertNotIn("Enter the", output)


if __name__ == "__main__":
    unittest.main()