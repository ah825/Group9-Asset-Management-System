# white box testing - concolic testing
# tool: unittest
# run 1 uses real answers, then each run after it flips one condition from the path, starting from the last
# ch = menu choice, c = category typed in, A = list of assets
# R = result from highest_lowest_assets, H = the highest assets in R

import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from src.highest_lowest_assets import highest_lowest_assets_menu

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture",
        "value": 120.0, "status": "In Use", "location": "Office"}
CHAIR = {"asset_id": 3, "name": "Chair", "category": "Furniture",
         "value": 60.0, "status": "Available", "location": "Warehouse"}


class TestHighestLowestAssetsMenuConcolic(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_json({"assets": [LAPTOP, DESK, CHAIR]})

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    def run_menu(self, *answers):
        output = io.StringIO()
        with patch("builtins.input", side_effect=list(answers)), redirect_stdout(output):
            result = highest_lowest_assets_menu(self.path)
        return result, output.getvalue()

    # the first row of the highest table and the first row of the lowest table
    def first_rows(self, output):
        tables = output.split("-\n")
        return tables[1].splitlines()[0], tables[2].splitlines()[0]

    # run 1 (starting input), ch = "2", c = "furniture", then enter to go back
    # path: ch != "" and ch in {1, 2} and ch = 2 and c != "" and R is a tuple and H isnt empty
    def test_run1_starting_input(self):
        result, output = self.run_menu("2", "furniture", "")
        self.assertIs(result, True)
        highest, lowest = self.first_rows(output)
        self.assertIn("Desk", highest)
        self.assertTrue(highest.endswith("120.00"))
        self.assertIn("Chair", lowest)
        self.assertTrue(lowest.endswith("60.00"))

    # run 2, flip H isnt empty -> c = "vehicles"
    # new path: ... and H is empty and c is given
    def test_run2_category_nothing_found(self):
        result, output = self.run_menu("2", "vehicles", "")
        self.assertIs(result, True)
        self.assertIn("No assets with a valid value found in 'vehicles'", output)

    # run 3, flip c is given -> ch = "1" and A = []
    def test_run3_all_nothing_found(self):
        self.write_json({"assets": []})
        result, output = self.run_menu("1", "")
        self.assertIs(result, True)
        self.assertIn("No assets with a valid value found\n", output)

    # run 4, flip R is a tuple -> the file is broken, back to the run 1 answers
    def test_run4_load_failed(self):
        self.path.write_text("{assets", encoding="utf-8")
        result, output = self.run_menu("2", "furniture")
        self.assertIs(result, False)
        self.assertIn("Unable to load assets", output)

    # run 5, flip c != "" -> c = ""
    def test_run5_blank_category(self):
        result, output = self.run_menu("2", "", "")
        self.assertIs(result, True)
        self.assertIn("Category cannot be blank", output)

    # run 6, flip ch = 2 -> ch = "1"
    # new path: ch != "" and ch in {1, 2} and ch = 1 and R is a tuple and H isnt empty
    def test_run6_all_assets(self):
        result, output = self.run_menu("1", "")
        self.assertIs(result, True)
        highest, lowest = self.first_rows(output)
        self.assertIn("Dell Laptop", highest)
        self.assertIn("Chair", lowest)

    # run 7, flip ch in {1, 2} -> ch = "5"
    def test_run7_invalid_choice(self):
        result, output = self.run_menu("5", "")
        self.assertIs(result, True)
        self.assertIn("Invalid option", output)

    # run 8, flip ch != "" -> ch = "" (go back straight away)
    def test_run8_go_back(self):
        result, output = self.run_menu("")
        self.assertIs(result, True)
        self.assertNotIn("Highest value\n", output)


if __name__ == "__main__":
    unittest.main()