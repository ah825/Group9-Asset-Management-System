# white box testing - concolic testing
# tool: unittest, input() is faked with patch
# run 1 uses real inputs, then each run after it flips one condition from the path, starting from the last
# when a flip leads to new conditions they are flipped next, before going back to the older path
# f = name, A = list of assets in id order, a = first asset, b = second asset, i = the id typed in
# t = the answer typed in when removing, I = the ids typed in for the budget, c = the percentage typed in

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.main import run_feature

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Lost", "location": "Office"}
CHAIR = {"asset_id": 2, "name": "Office Chair", "category": "Furniture",
         "value": 60.0, "status": "In Use", "location": "Office"}
NO_DETAILS = {"asset_id": 1}
NOT_FOUND = "No asset has that id"


class TestRunFeatureConcolic(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_assets(CHAIR, LAPTOP)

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

    # run 1 (starting input), f = "Edit an asset", A = [LAPTOP, CHAIR], i = "2"
    # the new name is "Stool", the new value is "45" and the other details are left blank
    # path: f isnt add and A is a list and f is one of the 4 features that work on one asset
    #       and A isnt empty and a doesnt have id i and b has id i and the asset was found and f is edit
    #       and name isnt "" and category is "" and value isnt "" and value is a number
    #       and status is "" and location is ""
    def test_run1_starting_input(self):
        self.check("Edit an asset", ["2", "Stool", "", "45", "", ""], True)
        self.check_saved(dict(CHAIR, name="Stool", value=45.0), LAPTOP)

    # run 2, flip location is "" -> location = "Storage"
    def test_run2_location_typed(self):
        self.check("Edit an asset", ["2", "Stool", "", "45", "", "Storage"], True)
        self.check_saved(dict(CHAIR, name="Stool", value=45.0, location="Storage"), LAPTOP)

    # run 3, flip status is "" -> status = "Available"
    def test_run3_status_typed(self):
        self.check("Edit an asset", ["2", "Stool", "", "45", "Available", ""], True)
        self.check_saved(dict(CHAIR, name="Stool", value=45.0, status="Available"), LAPTOP)

    # run 4, flip value is a number -> value = "cheap"
    def test_run4_value_not_number(self):
        self.check("Edit an asset", ["2", "Stool", "", "cheap"], False)
        self.check_saved(CHAIR, LAPTOP)

    # run 5, flip value isnt "" -> value = ""
    def test_run5_value_blank(self):
        self.check("Edit an asset", ["2", "Stool", "", "", "", ""], True)
        self.check_saved(dict(CHAIR, name="Stool"), LAPTOP)

    # run 6, flip category is "" -> category = "Seating"
    def test_run6_category_typed(self):
        self.check("Edit an asset", ["2", "Stool", "Seating", "45", "", ""], True)
        self.check_saved(dict(CHAIR, name="Stool", category="Seating", value=45.0), LAPTOP)

    # run 7, flip name isnt "" -> name = ""
    def test_run7_name_blank(self):
        self.check("Edit an asset", ["2", "", "", "45", "", ""], True)
        self.check_saved(dict(CHAIR, value=45.0), LAPTOP)

    # if field == "value" in the edit loop cant be flipped, the details are always asked for in the same order

    # run 8, flip f is edit -> f = "Remove an asset" and t = "y"
    # new conditions: f is remove and t is y or yes
    def test_run8_remove(self):
        self.check("Remove an asset", ["2", "y"], True)
        self.check_saved(LAPTOP)

    # run 9, flip t is y or yes -> t = "n"
    def test_run9_remove_not_sure(self):
        self.check("Remove an asset", ["2", "n"], "The asset was not removed")
        self.check_saved(CHAIR, LAPTOP)

    # run 10, flip f is remove -> f = "Convert an asset value"
    # new condition: f is convert
    def test_run10_convert(self):
        self.check("Convert an asset value", ["2", "EUR"], 70.2)

    # run 11, flip f is convert -> f = "Calculate insurance cost", the lowest cost is 10
    def test_run11_insurance(self):
        self.check("Calculate insurance cost", ["2"], 10.0)

    # the asset was found cant be flipped here, b has id i so it is always found
    # run 12 gets to the other side of it

    # run 12, flip b has id i -> i = "3"
    def test_run12_not_found(self):
        self.check("Edit an asset", ["3"], NOT_FOUND)

    # run 13, flip a doesnt have id i -> i = "1"
    def test_run13_first_asset(self):
        self.write_assets(CHAIR, dict(LAPTOP, status="Available"))
        self.check("Edit an asset", ["1", "Stool", "", "45", "", ""], True)
        self.check_saved(CHAIR, dict(LAPTOP, name="Stool", value=45.0, status="Available"))

    # run 14, flip A isnt empty -> A = [] (loop never runs so nothing is found)
    def test_run14_no_assets(self):
        self.write_assets()
        self.check("Edit an asset", ["2"], NOT_FOUND)

    # run 15, flip f is one of the 4 features -> f = "Replacement budget", I = "1,2" and c = "10"
    # new conditions: f isnt category and f isnt sort and f isnt status and f isnt duplicates
    #                 and f isnt available ids and f isnt unrecognised and f isnt report and f isnt total
    #                 and f isnt value by category and f isnt value by location and f is budget
    #                 and every id in I is a number and c isnt "" and c is a number
    def test_run15_budget(self):
        self.check("Replacement budget", ["1,2", "10"], {"replacement_count": 2, "base_cost": 810.0,
                                                         "contingency_cost": 81.0, "total_budget": 891.0})

    # run 16, flip c is a number -> c = "ten"
    def test_run16_percentage_not_number(self):
        self.check("Replacement budget", ["1,2", "ten"], False)

    # run 17, flip c isnt "" -> c = "" so 0 is used
    def test_run17_percentage_blank(self):
        self.check("Replacement budget", ["1,2", ""], {"replacement_count": 2, "base_cost": 810.0,
                                                       "contingency_cost": 0.0, "total_budget": 810.0})

    # run 18, flip every id in I is a number -> I = "1,chair"
    def test_run18_id_not_number(self):
        self.check("Replacement budget", ["1,chair", "10"], False)

    # run 19, flip f is budget -> f = "Backup"
    def test_run19_not_a_feature(self):
        self.check("Backup", [], False)

    # run 20, flip f isnt value by location -> f = "Value by location"
    def test_run20_location_values(self):
        self.check("Value by location", [], {"office": 810.0})

    # run 21, flip f isnt value by category -> f = "Value by category"
    # new condition: the values arent None
    def test_run21_category_values(self):
        self.check("Value by category", [], {"electronics": "total 750.00, average 750.00",
                                             "furniture": "total 60.00, average 60.00"})

    # run 22, flip the values arent None -> A = [NO_DETAILS]
    def test_run22_category_values_none(self):
        self.write_assets(NO_DETAILS)
        self.check("Value by category", [], False)

    # run 23, flip f isnt total -> f = "Total and average value"
    # new condition: the values arent None
    def test_run23_total(self):
        self.check("Total and average value", [], {"total": "810.00", "average": "405.00"})

    # run 24, flip the values arent None -> A = [NO_DETAILS]
    def test_run24_total_none(self):
        self.write_assets(NO_DETAILS)
        self.check("Total and average value", [], False)

    # run 25, flip f isnt report -> f = "Inventory report"
    # new condition: the report isnt None
    def test_run25_report(self):
        self.check("Inventory report", [], {"total assets": 2, "electronics": 1, "furniture": 1})

    # run 26, flip the report isnt None -> A = [NO_DETAILS]
    def test_run26_report_none(self):
        self.write_assets(NO_DETAILS)
        self.check("Inventory report", [], False)

    # run 27, flip f isnt unrecognised -> f = "Find unrecognised statuses"
    def test_run27_unrecognised(self):
        self.check("Find unrecognised statuses", [], [LAPTOP])

    # run 28, flip f isnt available ids -> f = "Find available ids"
    def test_run28_available_ids(self):
        self.check("Find available ids", [], [])

    # run 29, flip f isnt duplicates -> f = "Find duplicate assets"
    # new condition: there are no groups of duplicates
    def test_run29_no_duplicates(self):
        self.check("Find duplicate assets", [], [])

    # run 30, flip there are no groups of duplicates -> b is a copy of a
    def test_run30_duplicates(self):
        copy = dict(LAPTOP, asset_id=2)
        self.write_assets(LAPTOP, copy)
        self.check("Find duplicate assets", [], [LAPTOP, copy])

    # run 31, flip f isnt status -> f = "Standardise a status"
    def test_run31_status(self):
        self.check("Standardise a status", ["in use"], "In Use")

    # run 32, flip f isnt sort -> f = "Sort saved assets by id"
    def test_run32_sort(self):
        self.check("Sort saved assets by id", [], True)
        self.check_saved(LAPTOP, CHAIR)

    # run 33, flip f isnt category -> f = "View assets by category"
    def test_run33_category(self):
        self.check("View assets by category", ["Furniture"], [CHAIR])

    # run 34, flip A is a list -> the file is missing so A = False
    def test_run34_not_loaded(self):
        self.path.unlink()
        self.check("Edit an asset", [], False)

    # run 35, flip f isnt add -> f = "Add an asset", add_asset is faked so the real file isnt used
    def test_run35_add(self):
        with patch("src.main.add_asset", return_value=True) as fake_add:
            self.check("Add an asset", [], True)
        fake_add.assert_called_once_with()


if __name__ == "__main__":
    unittest.main()