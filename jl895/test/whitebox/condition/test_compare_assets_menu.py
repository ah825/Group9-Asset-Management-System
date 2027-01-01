# white box testing - condition testing
# tool: unittest
# every condition in compare_assets_menu is made True and False at least once
# input() is faked with patch so each test types a list of answers into the menu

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
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture",
        "status": "In Use", "location": "Office", "value": 120}

NOT_POSITIVE = "Asset ids must be positive whole numbers"


class TestCompareAssetsMenuCondition(unittest.TestCase):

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
            result = compare_assets_menu(self.path)
        return result, output.getvalue()

    # finds the row in the table for a detail and splits it up
    def row(self, output, detail):
        line = next(line for line in output.splitlines() if line.startswith(detail + " "))
        return [part.strip() for part in line.split("  ") if part.strip()]

    # the ids typed in

    # M1 first == "" -> True
    def test_m1_first_blank_true(self):
        result, output = self.run_menu("")
        self.assertIs(result, True)
        self.assertEqual(output, "\n Compare Two Assets\n")

    # M1 -> False, M2 not first.isdecimal() -> True
    def test_m2_first_not_number_true(self):
        result, output = self.run_menu("abc", "2", "")
        self.assertIn(NOT_POSITIVE, output)
        self.assertNotIn("Difference in value", output)

    # M2 -> False, M3 not second.isdecimal() -> True
    def test_m3_second_not_number_true(self):
        result, output = self.run_menu("1", "", "")
        self.assertIn(NOT_POSITIVE, output)
        self.assertNotIn("Difference in value", output)

    # M2, M3 -> False, M4 int(first) <= 0 -> True
    def test_m4_first_zero_true(self):
        result, output = self.run_menu("0", "2", "")
        self.assertIn(NOT_POSITIVE, output)
        self.assertNotIn("Difference in value", output)

    # M4 -> False, M5 int(second) <= 0 -> True
    def test_m5_second_zero_true(self):
        result, output = self.run_menu("1", "0", "")
        self.assertIn(NOT_POSITIVE, output)
        self.assertNotIn("Difference in value", output)

    # M5 -> False, M6 int(first) == int(second) -> True
    def test_m6_same_id_true(self):
        result, output = self.run_menu("1", "01", "")
        self.assertIn("Enter two different asset ids", output)
        self.assertNotIn("Difference in value", output)

    # M1 to M6 -> False, M7 not isinstance(results, tuple) -> False, M8 missing -> False
    def test_m1_to_m8_valid_ids_false(self):
        result, output = self.run_menu("1", "2", "")
        self.assertIs(result, True)
        self.assertNotIn(NOT_POSITIVE, output)
        self.assertNotIn("Enter two different asset ids", output)
        self.assertEqual(self.row(output, "Detail"), ["Detail", "Asset 1", "Asset 2", "Result"])

    # the results

    # M7 not isinstance(results, tuple) -> True
    def test_m7_load_failed_true(self):
        self.path.unlink()
        result, output = self.run_menu("1", "2")
        self.assertIs(result, False)
        self.assertIn("Unable to load assets", output)

    # M7 -> False, M8 missing -> True
    def test_m8_missing_true(self):
        result, output = self.run_menu("1", "9", "")
        self.assertIs(result, True)
        self.assertIn("No asset found with id 9", output)
        self.assertNotIn("Difference in value", output)

    # the table

    # M9 first_detail is not None -> False, M10 second_detail is not None -> True
    def test_m9_first_detail_missing_false(self):
        self.write_json({"assets": [dict(LAPTOP, location=None), DESK]})
        result, output = self.run_menu("1", "2", "")
        self.assertEqual(self.row(output, "Location"), ["Location", "N/A", "Office", "Different"])

    # M9 -> True, M10 second_detail is not None -> False
    def test_m10_second_detail_missing_false(self):
        self.write_json({"assets": [LAPTOP, dict(DESK, location=None)]})
        result, output = self.run_menu("1", "2", "")
        self.assertEqual(self.row(output, "Location"), ["Location", "Office", "N/A", "Different"])

    # M11 same -> True for the location and False for the name
    def test_m11_same_and_different(self):
        result, output = self.run_menu("1", "2", "")
        self.assertEqual(self.row(output, "Location"), ["Location", "Office", "Office", "Same"])
        self.assertEqual(self.row(output, "Name"), ["Name", "Dell Laptop", "Desk", "Different"])

    # M12 difference is None -> True
    def test_m12_no_difference_true(self):
        self.write_json({"assets": [LAPTOP, dict(DESK, value="120")]})
        result, output = self.run_menu("1", "2", "")
        self.assertIn("Difference in value: N/A", output)

    # M12 difference is None -> False
    def test_m12_difference_false(self):
        result, output = self.run_menu("1", "2", "")
        self.assertIn("Difference in value: 630.00", output)


if __name__ == "__main__":
    unittest.main()