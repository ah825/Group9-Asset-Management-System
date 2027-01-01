# white box testing - symbolic execution
# tool: unittest, input() is faked with patch
# one test per path in the symbolic tree, each comment gives the path condition (PC)
# symbols: f = name, A = the assets loaded from the file in id order, a = A[0], b = A[1], i = the id typed in,
#          t = the other answer typed in, G = the groups of duplicates, V = the values worked out,
#          I = the ids typed in for the budget, c = the percentage typed in
# one(f) means f is one of the 4 features that work on one asset (edit, remove, convert, insurance)
# num(x) means x can be turned into a number, the other functions are treated as one step
# the loops over A, G, V and I are unrolled to at most 2 passes
# the edit loop always does 5 passes, it has too many paths to do every mix of blank and typed answers so
# it is tested with every detail blank, only the name, only the value and every detail typed in
# ... means the same as the path before it up to that point

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.main import run_feature

LAPTOP = {"asset_id": 3, "name": "Dell Laptop", "category": "Electronics",
          "value": 800.0, "status": "Available", "location": "Office"}
DESK = {"asset_id": 1, "name": "Desk", "category": "Furniture",
        "value": 100.0, "status": "Lost", "location": "Office"}
NO_DETAILS = {"asset_id": 1}
NOT_FOUND = "No asset has that id"


class TestRunFeatureSymbolic(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_assets(LAPTOP)

    def tearDown(self):
        self.temp.cleanup()

    def write_assets(self, *assets):
        self.path.write_text(json.dumps({"assets": list(assets)}), encoding="utf-8")

    # types the answers in, then checks the result and that every answer was asked for
    def check(self, name, answers, expected):
        with patch("builtins.input", side_effect=answers) as typed:
            result = run_feature(name, self.path)
        self.assertEqual(result, expected)
        self.assertIs(type(result), type(expected))
        self.assertEqual(typed.call_count, len(answers))

    # checks what is in the file afterwards
    def check_saved(self, *expected):
        self.assertEqual(json.loads(self.path.read_text(encoding="utf-8")), {"assets": list(expected)})

    # P1, f = "Add an asset" -> add_asset(), it is faked so the real file isnt used
    def test_p1_add(self):
        with patch("src.main.add_asset", return_value=True) as fake_add:
            self.check("Add an asset", [], True)
        fake_add.assert_called_once_with()

    # P2, f != "Add an asset" and not list(A) -> False
    def test_p2_not_loaded(self):
        self.path.unlink()
        self.check("Edit an asset", [], False)

    # P3 to P15, f != "Add an asset" and list(A) and one(f) and

    # P3, len(A) = 0 -> not found
    def test_p3_no_assets(self):
        self.write_assets()
        self.check("Calculate insurance cost", ["3"], NOT_FOUND)

    # P4, len(A) = 1 and i != id of a -> not found
    def test_p4_one_asset_not_found(self):
        self.check("Calculate insurance cost", ["2"], NOT_FOUND)

    # P5, len(A) = 2 and i != id of a and i != id of b -> not found
    def test_p5_two_assets_not_found(self):
        self.write_assets(LAPTOP, DESK)
        self.check("Calculate insurance cost", ["2"], NOT_FOUND)

    # P6, i = id of a and f = "Edit an asset" and every detail = "" -> nothing changed
    def test_p6_edit_all_blank(self):
        self.check("Edit an asset", ["3", "", "", "", "", ""], True)
        self.check_saved(LAPTOP)

    # P7, ... and only the name != "" -> name changed
    def test_p7_edit_name(self):
        self.check("Edit an asset", ["3", "HP Laptop", "", "", "", ""], True)
        self.check_saved(dict(LAPTOP, name="HP Laptop"))

    # P8, ... and only the value != "" and num(value) -> value changed
    def test_p8_edit_value(self):
        self.check("Edit an asset", ["3", "", "", "650", "", ""], True)
        self.check_saved(dict(LAPTOP, value=650.0))

    # P9, ... and only the value != "" and not num(value) -> False
    def test_p9_edit_value_not_number(self):
        self.check("Edit an asset", ["3", "", "", "cheap"], False)
        self.check_saved(LAPTOP)

    # P10, ... and every detail != "" and num(value) -> all changed
    def test_p10_edit_everything(self):
        self.check("Edit an asset", ["3", "Van", "Vehicles", "9000", "In Use", "Depot"], True)
        self.check_saved({"asset_id": 3, "name": "Van", "category": "Vehicles",
                          "value": 9000.0, "status": "In Use", "location": "Depot"})

    # P11, i = id of a and f = "Remove an asset" and t not in ("y", "yes") -> not removed
    def test_p11_remove_not_sure(self):
        self.check("Remove an asset", ["3", "n"], "The asset was not removed")
        self.check_saved(LAPTOP)

    # P12, i = id of a and f = "Remove an asset" and t in ("y", "yes") -> removed
    def test_p12_remove(self):
        self.check("Remove an asset", ["3", "y"], True)
        self.check_saved()

    # P13, i = id of a and f = "Convert an asset value" -> value of a in the currency t
    def test_p13_convert(self):
        self.check("Convert an asset value", ["3", "EUR"], 936.0)

    # P14, i = id of a and f = "Calculate insurance cost" -> cost of a
    def test_p14_insurance_first_asset(self):
        self.check("Calculate insurance cost", ["3"], 40.0)

    # P15, len(A) = 2 and i != id of a and i = id of b and f = "Calculate insurance cost" -> cost of b
    def test_p15_insurance_second_asset(self):
        self.write_assets(LAPTOP, DESK)
        self.check("Calculate insurance cost", ["3"], 40.0)

    # P16 to P39, f != "Add an asset" and list(A) and not one(f) and

    # P16, f = "View assets by category" -> assets in category t
    def test_p16_category(self):
        self.write_assets(LAPTOP, DESK)
        self.check("View assets by category", ["Furniture"], [DESK])

    # P17, f = "Sort saved assets by id" -> file sorted
    def test_p17_sort(self):
        self.write_assets(LAPTOP, DESK)
        self.check("Sort saved assets by id", [], True)
        self.check_saved(DESK, LAPTOP)

    # P18, f = "Standardise a status" -> t written the right way
    def test_p18_status(self):
        self.check("Standardise a status", ["in use"], "In Use")

    # P19, f = "Find duplicate assets" and len(G) = 0 -> []
    def test_p19_no_duplicates(self):
        self.check("Find duplicate assets", [], [])

    # P20, f = "Find duplicate assets" and len(G) = 1 -> the group
    def test_p20_one_group(self):
        copy = dict(LAPTOP, asset_id=4)
        self.write_assets(LAPTOP, copy)
        self.check("Find duplicate assets", [], [LAPTOP, copy])

    # P21, f = "Find duplicate assets" and len(G) = 2 -> both groups in one list
    def test_p21_two_groups(self):
        laptop_copy = dict(LAPTOP, asset_id=4)
        desk_copy = dict(DESK, asset_id=5)
        self.write_assets(LAPTOP, DESK, laptop_copy, desk_copy)
        self.check("Find duplicate assets", [], [LAPTOP, laptop_copy, DESK, desk_copy])

    # P22, f = "Find available ids" -> ids that arent used
    def test_p22_available_ids(self):
        self.check("Find available ids", [], [1, 2])

    # P23, f = "Find unrecognised statuses" -> assets with a bad status
    def test_p23_unrecognised(self):
        self.write_assets(LAPTOP, DESK)
        self.check("Find unrecognised statuses", [], [DESK])

    # P24, f = "Inventory report" and report = None -> False
    def test_p24_report_none(self):
        self.write_assets(NO_DETAILS)
        self.check("Inventory report", [], False)

    # P25, f = "Inventory report" and report != None -> the report
    def test_p25_report(self):
        self.check("Inventory report", [], {"total assets": 1, "electronics": 1})

    # P26, f = "Total and average value" and V = None -> False
    def test_p26_total_none(self):
        self.write_assets(NO_DETAILS)
        self.check("Total and average value", [], False)

    # P27, f = "Total and average value" and V != None -> total and average
    def test_p27_total(self):
        self.write_assets(LAPTOP, DESK)
        self.check("Total and average value", [], {"total": "900.00", "average": "450.00"})

    # P28, f = "Value by category" and V = None -> False
    def test_p28_category_values_none(self):
        self.write_assets(NO_DETAILS)
        self.check("Value by category", [], False)

    # P29, f = "Value by category" and V != None and len(V) = 0 -> {}
    def test_p29_no_categories(self):
        self.write_assets()
        self.check("Value by category", [], {})

    # P30, f = "Value by category" and V != None and len(V) = 1 -> one category
    def test_p30_one_category(self):
        self.check("Value by category", [], {"electronics": "total 800.00, average 800.00"})

    # P31, f = "Value by category" and V != None and len(V) = 2 -> two categories
    def test_p31_two_categories(self):
        self.write_assets(LAPTOP, DESK)
        self.check("Value by category", [], {"electronics": "total 800.00, average 800.00",
                                             "furniture": "total 100.00, average 100.00"})

    # P32, f = "Value by location" -> total for each location
    def test_p32_location(self):
        self.write_assets(LAPTOP, DESK)
        self.check("Value by location", [], {"office": 900.0})

    # P33 to P38, f = "Replacement budget" and

    # P33, not num(I[0]) -> False
    def test_p33_first_id_not_number(self):
        self.check("Replacement budget", ["laptop", "10"], False)

    # P34, num(I[0]) and len(I) = 2 and not num(I[1]) -> False
    def test_p34_second_id_not_number(self):
        self.check("Replacement budget", ["3,desk", "10"], False)

    # P35, num(I[0]) and len(I) = 1 and c != "" and not num(c) -> False
    def test_p35_percentage_not_number(self):
        self.check("Replacement budget", ["3", "ten"], False)

    # P36, num(I[0]) and len(I) = 1 and c = "" -> budget with 0 percent added
    def test_p36_percentage_blank(self):
        self.check("Replacement budget", ["3", ""], {"replacement_count": 1, "base_cost": 800.0,
                                                     "contingency_cost": 0.0, "total_budget": 800.0})

    # P37, num(I[0]) and len(I) = 1 and c != "" and num(c) -> budget with c percent added
    def test_p37_percentage_typed(self):
        self.check("Replacement budget", ["3", "10"], {"replacement_count": 1, "base_cost": 800.0,
                                                       "contingency_cost": 80.0, "total_budget": 880.0})

    # P38, num(I[0]) and len(I) = 2 and num(I[1]) and c != "" and num(c) -> budget for both
    def test_p38_two_ids(self):
        self.write_assets(LAPTOP, DESK)
        self.check("Replacement budget", ["3,1", "10"], {"replacement_count": 2, "base_cost": 900.0,
                                                         "contingency_cost": 90.0, "total_budget": 990.0})

    # P39, f isnt any of the features -> False
    def test_p39_not_a_feature(self):
        self.check("Backup", [], False)


if __name__ == "__main__":
    unittest.main()