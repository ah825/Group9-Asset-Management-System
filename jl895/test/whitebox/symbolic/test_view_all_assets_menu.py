# white box testing - symbolic execution
# tool: unittest
# one test per path in the symbolic tree, each comment gives the path condition (PC)
# symbols: A = assets loaded, a = A[0], v = a["value"], ch = menu choice, f = field number, dr = direction,
#          O = categories list, pk = category number picked, C = result from organise_categories
# num(x) means x is an int or float (not bool) and finite
# the while loop is unrolled to 1 pass and then ch = "" to go back, the second pass shows what changed

import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from src.view_all_assets import view_all_assets_menu

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture",
        "value": 120.0, "status": "In Use", "location": "Office"}


class TestViewAllAssetsMenuSymbolic(unittest.TestCase):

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
            result = view_all_assets_menu(self.path)
        return result, output.getvalue()

    # P1, not list(A) -> "Unable to load assets", False
    def test_p1_load_failed(self):
        self.write_json({"assets": "none"})
        result, output = self.run_menu()
        self.assertIs(result, False)
        self.assertIn("Unable to load assets", output)

    # P2, list(A) and len(A) = 0 and ch = "" -> "There are no assets to view", True
    def test_p2_no_assets(self):
        self.write_json({"assets": []})
        result, output = self.run_menu("")
        self.assertIs(result, True)
        self.assertIn("There are no assets to view\nTotal assets: 0\nTotal value: 0.00", output)

    # P3, len(A) > 0 and num(v) and ch = "" -> v to 2 decimal places and added to the total, True
    def test_p3_number_value(self):
        result, output = self.run_menu("")
        self.assertIs(result, True)
        self.assertIn("      750.00\n", output)
        self.assertIn("Total assets: 1\nTotal value: 750.00", output)

    # P4, len(A) > 0 and not num(v) and v != None and ch = "" -> v as it is and not added to the total
    def test_p4_text_value(self):
        self.write_json({"assets": [dict(LAPTOP, value="free")]})
        result, output = self.run_menu("")
        self.assertIn("free", output)
        self.assertIn("Total value: 0.00", output)

    # P5, len(A) > 0 and v = None and ch = "" -> N/A and not added to the total
    def test_p5_no_value(self):
        self.write_json({"assets": [dict(LAPTOP, value=None)]})
        result, output = self.run_menu("")
        self.assertIn("N/A", output)
        self.assertIn("Total value: 0.00", output)

    # P6, list(A) and ch not in {"", 1, 2, 3} -> "Invalid option"
    def test_p6_invalid_choice(self):
        result, output = self.run_menu("x", "")
        self.assertIs(result, True)
        self.assertIn("Invalid option", output)

    # P7, ch = 1 and f not in {1, ..., 6} -> "Invalid option"
    def test_p7_bad_field(self):
        result, output = self.run_menu("1", "7", "")
        self.assertIn("Invalid option", output)

    # P8, ch = 1 and f in {1, ..., 6} and dr not in {1, 2} -> "Invalid option"
    def test_p8_bad_direction(self):
        result, output = self.run_menu("1", "1", "0", "")
        self.assertIn("Invalid option", output)

    # P9, ch = 1 and f in {1, ..., 6} and dr = 1 -> sorted ascending
    def test_p9_sort_ascending(self):
        self.write_json({"assets": [LAPTOP, DESK]})
        result, output = self.run_menu("1", "4", "1", "")
        table = output.split("Sorted by: value (ascending)")[1]
        self.assertLess(table.index("Desk"), table.index("Dell Laptop"))

    # P10, ch = 1 and f in {1, ..., 6} and dr = 2 -> sorted descending
    def test_p10_sort_descending(self):
        self.write_json({"assets": [LAPTOP, DESK]})
        result, output = self.run_menu("1", "4", "2", "")
        table = output.split("Sorted by: value (descending)")[1]
        self.assertLess(table.index("Dell Laptop"), table.index("Desk"))

    # P11, ch = 2 and len(O) = 0 -> "There are no categories to view"
    def test_p11_no_categories(self):
        self.write_json({"assets": [dict(LAPTOP, category="")]})
        result, output = self.run_menu("2", "")
        self.assertIn("There are no categories to view", output)

    # P12, ch = 2 and len(O) > 0 and pk = "" -> all the categories shown
    def test_p12_blank_pick(self):
        result, output = self.run_menu("2", "", "")
        self.assertEqual(output.count("Category: all"), 2)

    # P13, ch = 2 and len(O) > 0 and pk != "" and not (pk is a number from 1 to len(O)) -> "Invalid option"
    def test_p13_bad_pick(self):
        result, output = self.run_menu("2", "2", "")
        self.assertIn("Invalid option", output)

    # P14, ch = 2 and 1 <= pk <= len(O) and not list(C) -> "Unable to load category", False
    def test_p14_category_failed(self):
        with patch("src.view_all_assets.organise_categories", return_value=False):
            result, output = self.run_menu("2", "1")
        self.assertIs(result, False)
        self.assertIn("Unable to load category", output)

    # P15, ch = 2 and 1 <= pk <= len(O) and list(C) and a in C -> a is shown
    def test_p15_asset_in_category(self):
        result, output = self.run_menu("2", "1", "")
        table = output.split("Category: Electronics")[1]
        self.assertIn("Dell Laptop", table)

    # P16, ch = 2 and 1 <= pk <= len(O) and list(C) and a not in C -> a isnt shown
    def test_p16_asset_not_in_category(self):
        self.write_json({"assets": [LAPTOP, DESK]})
        result, output = self.run_menu("2", "2", "")
        table = output.split("Category: Furniture")[1]
        self.assertNotIn("Dell Laptop", table)

    # P17, ch = 2 and 1 <= pk <= len(O) and list(C) and len(C) = 0 -> "There are no assets to view"
    def test_p17_empty_category(self):
        with patch("src.view_all_assets.organise_categories", return_value=[]):
            result, output = self.run_menu("2", "1", "")
        self.assertIs(result, True)
        self.assertIn("There are no assets to view\nTotal assets: 0", output)

    # P18, ch = 3 -> opens the filter menu, then comes back
    def test_p18_filter(self):
        with patch("src.view_all_assets.filter_assets_menu") as filter_menu:
            result, output = self.run_menu("3", "")
        self.assertIs(result, True)
        filter_menu.assert_called_once_with(self.path)


if __name__ == "__main__":
    unittest.main()