# white box testing - symbolic execution
# tool: unittest
# one test per path in the symbolic tree, each comment gives the path condition (PC)
# symbols: ch = menu choice, c = category typed in, R = result from highest_lowest_assets,
#          H = R[0] the highest assets, L = R[1] the lowest assets
# H and L are always both empty or both not empty, so only H is checked for being empty
# the while loop is unrolled to 1 pass and then ch = "" to go back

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
        "value": 120, "status": "In Use", "location": "Office"}
CHAIR = {"asset_id": 3, "name": "Chair", "category": "Furniture",
         "value": 60, "status": "Available", "location": "Warehouse"}


class TestHighestLowestAssetsMenuSymbolic(unittest.TestCase):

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

    # the asset ids shown in the highest table and in the lowest table
    def shown_ids(self, output):
        highest, lowest = output.split("Highest value\n")[1].split("Lowest value\n")
        return tuple([line.split()[0] for line in table.splitlines() if line.endswith(".00")]
                     for table in (highest, lowest))

    # P1, ch = "" -> True
    def test_p1_go_back(self):
        result, output = self.run_menu("")
        self.assertIs(result, True)
        self.assertNotIn("Highest value\n", output)

    # P2, ch not in {"", 1, 2} -> "Invalid option"
    def test_p2_invalid_choice(self):
        result, output = self.run_menu("x", "")
        self.assertIs(result, True)
        self.assertIn("Invalid option", output)

    # P3, ch = 2 and c = "" -> "Category cannot be blank"
    def test_p3_blank_category(self):
        result, output = self.run_menu("2", "   ", "")
        self.assertIs(result, True)
        self.assertIn("Category cannot be blank", output)

    # P4, ch = 1 and not tuple(R) -> "Unable to load assets", False
    def test_p4_all_load_failed(self):
        self.write_json({"assets": "none"})
        result, output = self.run_menu("1")
        self.assertIs(result, False)
        self.assertIn("Unable to load assets", output)

    # P5, ch = 2 and c != "" and not tuple(R) -> "Unable to load assets", False
    def test_p5_category_load_failed(self):
        self.write_json({"assets": "none"})
        result, output = self.run_menu("2", "furniture")
        self.assertIs(result, False)
        self.assertIn("Unable to load assets", output)

    # P6, ch = 1 and tuple(R) and len(H) = 0 -> "No assets with a valid value found"
    def test_p6_all_nothing_found(self):
        self.write_json({"assets": []})
        result, output = self.run_menu("1", "")
        self.assertIs(result, True)
        self.assertIn("No assets with a valid value found\n", output)

    # P7, ch = 2 and c != "" and tuple(R) and len(H) = 0 -> the same message with the category in it
    def test_p7_category_nothing_found(self):
        result, output = self.run_menu("2", "vehicles", "")
        self.assertIs(result, True)
        self.assertIn("No assets with a valid value found in 'vehicles'", output)

    # P8, ch = 1 and tuple(R) and len(H) = 1 and len(L) = 1 -> one row in each table
    def test_p8_all_one_of_each(self):
        result, output = self.run_menu("1", "")
        self.assertIs(result, True)
        self.assertEqual(self.shown_ids(output), (["1"], ["3"]))

    # P9, ch = 1 and tuple(R) and len(H) = 2 and len(L) = 1 -> two rows then one row
    def test_p9_all_two_highest(self):
        self.write_json({"assets": [LAPTOP, dict(DESK, value=750), CHAIR]})
        result, output = self.run_menu("1", "")
        self.assertEqual(self.shown_ids(output), (["1", "2"], ["3"]))

    # P10, ch = 1 and tuple(R) and len(H) = 1 and len(L) = 2 -> one row then two rows
    def test_p10_all_two_lowest(self):
        self.write_json({"assets": [LAPTOP, dict(DESK, value=60), CHAIR]})
        result, output = self.run_menu("1", "")
        self.assertEqual(self.shown_ids(output), (["1"], ["2", "3"]))

    # P11, ch = 2 and c != "" and tuple(R) and len(H) = 1 and len(L) = 1 -> one row in each table
    def test_p11_category_one_of_each(self):
        result, output = self.run_menu("2", "furniture", "")
        self.assertIs(result, True)
        self.assertEqual(self.shown_ids(output), (["2"], ["3"]))


if __name__ == "__main__":
    unittest.main()