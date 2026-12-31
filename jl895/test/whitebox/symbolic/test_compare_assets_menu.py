# white box testing - symbolic execution
# tool: unittest
# one test per path in the symbolic tree, each comment gives the path condition (PC)
# symbols: i = first id typed in, j = second id typed in, R = result from compare_assets,
#          M = R[0] the missing ids, d = R[2] the difference,
#          f = location of the first asset, g = location of the second asset, same = the result for the location
# digits(z) means z only has digits in it, so int(z) can be 0 but never negative
# the while loop is unrolled to 1 pass and then i = "" to go back
# the details loop always does 5 passes and each one works the same way, so only the location is followed

import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from src.compare_assets import compare_assets_menu

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "status": "Available", "location": "Office", "value": 1750.5}
CHAIR = {"asset_id": 2, "name": "Chair", "category": "Furniture",
         "status": "Available", "location": "Warehouse", "value": 60}

NOT_POSITIVE = "Asset ids must be positive whole numbers"


class TestCompareAssetsMenuSymbolic(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_json({"assets": [LAPTOP, CHAIR]})

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    def run_menu(self, *answers):
        output = io.StringIO()
        with patch("builtins.input", side_effect=list(answers)), redirect_stdout(output):
            result = compare_assets_menu(self.path)
        return result, output.getvalue()

    # the rows in the table, split into the detail, both assets and the result
    def shown_rows(self, output):
        lines = output.split("-\n")[1].split("Difference in value")[0].splitlines()
        return [[part.strip() for part in line.split("  ") if part.strip()] for line in lines]

    # compares the laptop and the chair with these locations and returns the row for the location
    def compare_locations(self, first_location, second_location):
        self.write_json({"assets": [dict(LAPTOP, location=first_location), dict(CHAIR, location=second_location)]})
        result, output = self.run_menu("1", "2", "")
        self.assertIs(result, True)
        self.assertIn("Difference in value: 1,690.50\n", output)
        return self.shown_rows(output)[3]

    # P1, i = "" -> True
    def test_p1_go_back(self):
        result, output = self.run_menu("")
        self.assertIs(result, True)
        self.assertEqual(output, "\n Compare Two Assets\n")

    # P2, i != "" and not digits(i) -> "Asset ids must be positive whole numbers"
    def test_p2_first_not_digits(self):
        result, output = self.run_menu("-1", "2", "")
        self.assertIs(result, True)
        self.assertIn(NOT_POSITIVE, output)

    # P3, digits(i) and not digits(j) -> "Asset ids must be positive whole numbers"
    def test_p3_second_not_digits(self):
        result, output = self.run_menu("1", "two", "")
        self.assertIs(result, True)
        self.assertIn(NOT_POSITIVE, output)

    # P4, digits(i) and digits(j) and int(i) = 0 -> "Asset ids must be positive whole numbers"
    def test_p4_first_zero(self):
        result, output = self.run_menu("0", "2", "")
        self.assertIs(result, True)
        self.assertIn(NOT_POSITIVE, output)

    # P5, digits(i) and digits(j) and int(i) > 0 and int(j) = 0 -> "Asset ids must be positive whole numbers"
    def test_p5_second_zero(self):
        result, output = self.run_menu("1", "00", "")
        self.assertIs(result, True)
        self.assertIn(NOT_POSITIVE, output)

    # P6, int(i) > 0 and int(j) > 0 and int(i) = int(j) -> "Enter two different asset ids"
    def test_p6_same_id(self):
        result, output = self.run_menu("2", "002", "")
        self.assertIs(result, True)
        self.assertIn("Enter two different asset ids", output)

    # P7, ok ids and not tuple(R) -> "Unable to load assets", False
    def test_p7_load_failed(self):
        self.write_json({"assets": "none"})
        result, output = self.run_menu("1", "2")
        self.assertIs(result, False)
        self.assertIn("Unable to load assets", output)

    # P8, ok ids and tuple(R) and len(M) = 1 -> one message
    def test_p8_one_missing(self):
        result, output = self.run_menu("7", "2", "")
        self.assertIs(result, True)
        self.assertIn("No asset found with id 7\n", output)
        self.assertEqual(output.count("No asset found"), 1)

    # P9, ok ids and tuple(R) and len(M) = 2 -> two messages
    def test_p9_both_missing(self):
        self.write_json({"assets": []})
        result, output = self.run_menu("1", "2", "")
        self.assertIs(result, True)
        self.assertIn("No asset found with id 1\nNo asset found with id 2\n", output)

    # P10, ... and len(M) = 0 and f != None and g != None and not same and d != None -> "Different"
    def test_p10_different(self):
        result, output = self.run_menu("1", "2", "")
        self.assertIs(result, True)
        self.assertEqual(self.shown_rows(output), [
            ["Name", "Dell Laptop", "Chair", "Different"],
            ["Category", "Electronics", "Furniture", "Different"],
            ["Status", "Available", "Available", "Same"],
            ["Location", "Office", "Warehouse", "Different"],
            ["Value", "1750.5", "60", "Different"],
        ])
        self.assertIn("Difference in value: 1,690.50\n", output)

    # P11, ... and len(M) = 0 and f != None and g != None and same and d != None -> "Same"
    def test_p11_same(self):
        self.assertEqual(self.compare_locations("Office", "office"), ["Location", "Office", "office", "Same"])

    # P12, ... and len(M) = 0 and f = None and g != None and d != None -> N/A for the first asset
    def test_p12_first_location_missing(self):
        self.assertEqual(self.compare_locations(None, "Office"), ["Location", "N/A", "Office", "Different"])

    # P13, ... and len(M) = 0 and f != None and g = None and d != None -> N/A for the second asset
    def test_p13_second_location_missing(self):
        self.assertEqual(self.compare_locations("Office", None), ["Location", "Office", "N/A", "Different"])

    # P14, ... and len(M) = 0 and f = None and g = None and d != None -> N/A for both and "Same"
    def test_p14_both_locations_missing(self):
        self.assertEqual(self.compare_locations(None, None), ["Location", "N/A", "N/A", "Same"])

    # P15, ... and len(M) = 0 and f != None and g != None and not same and d = None -> "Difference in value: N/A"
    def test_p15_no_difference(self):
        self.write_json({"assets": [LAPTOP, dict(CHAIR, value=-60)]})
        result, output = self.run_menu("1", "2", "")
        self.assertIs(result, True)
        self.assertEqual(self.shown_rows(output)[3], ["Location", "Office", "Warehouse", "Different"])
        self.assertIn("Difference in value: N/A\n", output)


if __name__ == "__main__":
    unittest.main()