# black box testing - category partition
# test cases come from the spec in run_feature.txt
# input() is faked with patch so each test types a list of answers

import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from src.main import run_feature

VAN = {"asset_id": 4, "name": "Van", "category": "Vehicles",
       "value": 9000.0, "status": "In Use", "location": "Warehouse"}
LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 800.0, "status": "Available", "location": "Office"}
SPARE = {"asset_id": 6, "name": "dell laptop", "category": "electronics",
         "value": 700.0, "status": "Broken", "location": "office"}

ASSETS = [VAN, LAPTOP, SPARE]
REPORTS = ("Inventory report", "Total and average value", "Value by category", "Value by location")


class TestRunFeatureCategoryPartition(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "data" / "assets.json"
        self.path.parent.mkdir()
        self.write_json({"assets": ASSETS})

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    # types the answers in, checks they were all asked for and gives back the result
    def run_it(self, name, *answers, file_path="use temp file"):
        if file_path == "use temp file":
            file_path = self.path
        with patch("builtins.input", side_effect=list(answers)) as typed:
            result = run_feature(name, file_path)
        self.assertEqual(typed.call_count, len(answers))
        return result

    # checks what is in the file afterwards
    def check_saved(self, expected):
        self.assertEqual(json.loads(self.path.read_text(encoding="utf-8")), {"assets": expected})

    # combined cases, the file exists and every record is valid

    # TC1 - edit an asset and change everything
    def test_tc1_edit_all_changed(self):
        result = self.run_it("Edit an asset", "1", "Lenovo Laptop", "Computers", "650.5", "In Use", "Warehouse")
        self.assertIs(result, True)
        self.check_saved([VAN, {"asset_id": 1, "name": "Lenovo Laptop", "category": "Computers",
                                "value": 650.5, "status": "In Use", "location": "Warehouse"}, SPARE])

    # TC2 - edit an asset and press enter to keep some of the details
    def test_tc2_edit_some_kept(self):
        self.assertIs(self.run_it("Edit an asset", "1", "", "", "650", "In Repair", ""), True)
        self.check_saved([VAN, dict(LAPTOP, value=650.0, status="In Repair"), SPARE])

    # TC3 - remove an asset and answer yes
    def test_tc3_remove_yes(self):
        self.assertIs(self.run_it("Remove an asset", "1", "y"), True)
        self.check_saved([VAN, SPARE])

    # TC4 - remove an asset and answer no so it is kept
    def test_tc4_remove_no(self):
        self.assertEqual(self.run_it("Remove an asset", "1", "n"), "The asset was not removed")
        self.check_saved(ASSETS)

    # TC5 - convert an asset value, 800 pounds at 1.27
    def test_tc5_convert_value(self):
        self.assertEqual(self.run_it("Convert an asset value", "1", "USD"), 1016.0)

    # TC6 - insurance cost, vehicles are 8 percent of the value
    def test_tc6_insurance_cost(self):
        self.assertEqual(self.run_it("Calculate insurance cost", "4"), 720.0)

    # TC7 - view one category
    def test_tc7_view_category(self):
        self.assertEqual(self.run_it("View assets by category", "Electronics"), [LAPTOP, SPARE])

    # TC8 - standardise a status
    def test_tc8_standardise_status(self):
        self.assertEqual(self.run_it("Standardise a status", "In Use"), "In Use")

    # TC9 - replacement budget with a contingency percentage
    def test_tc9_budget_with_percentage(self):
        self.assertEqual(self.run_it("Replacement budget", "1, 4", "10"),
                         {"replacement_count": 2, "base_cost": 9800.0,
                          "contingency_cost": 980.0, "total_budget": 10780.0})

    # TC10 - replacement budget without a contingency percentage
    def test_tc10_budget_no_percentage(self):
        self.assertEqual(self.run_it("Replacement budget", "1, 4", ""),
                         {"replacement_count": 2, "base_cost": 9800.0,
                          "contingency_cost": 0.0, "total_budget": 9800.0})

    # TC11 - sort the file by id
    def test_tc11_sort(self):
        self.assertIs(self.run_it("Sort saved assets by id"), True)
        self.check_saved([LAPTOP, VAN, SPARE])

    # TC12 - duplicates come back as one list
    def test_tc12_duplicates(self):
        self.assertEqual(self.run_it("Find duplicate assets"), [LAPTOP, SPARE])

    # TC13 - ids that arent being used
    def test_tc13_available_ids(self):
        self.assertEqual(self.run_it("Find available ids"), [2, 3, 5])

    # TC14 - broken isnt one of the statuses
    def test_tc14_unrecognised_statuses(self):
        self.assertEqual(self.run_it("Find unrecognised statuses"), [SPARE])

    # TC15 - inventory report
    def test_tc15_inventory_report(self):
        self.assertEqual(self.run_it("Inventory report"),
                         {"total assets": 3, "electronics": 2, "vehicles": 1})

    # TC16 - total and average value
    def test_tc16_total_and_average(self):
        self.assertEqual(self.run_it("Total and average value"),
                         {"total": "10,500.00", "average": "3,500.00"})

    # TC17 - value by category
    def test_tc17_value_by_category(self):
        self.assertEqual(self.run_it("Value by category"),
                         {"electronics": "total 1,500.00, average 750.00",
                          "vehicles": "total 9,000.00, average 9,000.00"})

    # TC18 - value by location
    def test_tc18_value_by_location(self):
        self.assertEqual(self.run_it("Value by location"), {"office": 1500.0, "warehouse": 9000.0})

    # single cases

    # TC19 - add an asset, it always uses the default file so that is moved to the temp folder
    def test_tc19_add_asset(self):
        with patch("src.storage.PROJECT_ROOT", Path(self.temp.name)), redirect_stdout(io.StringIO()):
            result = self.run_it("Add an asset", "2", "Desk", "Furniture", "120", "Available", "Office")
        self.assertIs(result, True)
        self.check_saved(ASSETS + [{"asset_id": 2, "name": "Desk", "category": "Furniture",
                                    "value": 120.0, "status": "Available", "location": "Office"}])

    # TC20 - spaces around the asset id
    def test_tc20_asset_id_spaces(self):
        self.assertEqual(self.run_it("Calculate insurance cost", "  4 "), 720.0)

    # TC21 - edit an asset but press enter to keep everything
    def test_tc21_edit_all_kept(self):
        self.assertIs(self.run_it("Edit an asset", "1", "", "", "", "", ""), True)
        self.check_saved(ASSETS)

    # TC22 - yes has different capitals and spaces
    def test_tc22_remove_yes_capitals_and_spaces(self):
        self.assertIs(self.run_it("Remove an asset", "1", "  YES "), True)
        self.check_saved([VAN, SPARE])

    # TC23 - blank doesnt count as yes
    def test_tc23_remove_blank(self):
        self.assertEqual(self.run_it("Remove an asset", "1", ""), "The asset was not removed")
        self.check_saved(ASSETS)

    # TC24 - currency has different capitals and spaces
    def test_tc24_currency_capitals_and_spaces(self):
        self.assertEqual(self.run_it("Convert an asset value", "1", " usd "), 1016.0)

    # TC25 - no assets in that category
    def test_tc25_category_no_match(self):
        self.assertEqual(self.run_it("View assets by category", "Property"), [])

    # TC26 - status has different capitals and spaces
    def test_tc26_status_capitals_and_spaces(self):
        self.assertEqual(self.run_it("Standardise a status", " IN use"), "In Use")

    # TC27 - replacement budget for one asset
    def test_tc27_budget_one_id(self):
        self.assertEqual(self.run_it("Replacement budget", "6", "50"),
                         {"replacement_count": 1, "base_cost": 700.0,
                          "contingency_cost": 350.0, "total_budget": 1050.0})

    # TC28 - no assets in the file
    def test_tc28_no_assets(self):
        self.write_json({"assets": []})
        self.assertEqual(self.run_it("Inventory report"), {"total assets": 0})
        self.assertEqual(self.run_it("Total and average value"), {"total": "0.00", "average": "0.00"})
        self.assertEqual(self.run_it("Value by category"), {})
        self.assertEqual(self.run_it("Find duplicate assets"), [])

    # TC29 - no file path given so it uses the default file
    def test_tc29_default_path(self):
        with patch("src.view_all_assets.PROJECT_ROOT", Path(self.temp.name)):
            self.assertEqual(self.run_it("Inventory report", file_path=None),
                             {"total assets": 3, "electronics": 2, "vehicles": 1})

    # error cases, nothing should be changed in the file

    # TC30 - name isnt one of the features
    def test_tc30_not_a_feature(self):
        for name in ("Fly a plane", "", None):
            with self.subTest(name=name):
                self.assertIs(self.run_it(name), False)

    # TC31 - no asset has that id
    def test_tc31_asset_id_not_found(self):
        for name in ("Edit an asset", "Remove an asset", "Convert an asset value", "Calculate insurance cost"):
            with self.subTest(name=name):
                self.assertEqual(self.run_it(name, "99"), "No asset has that id")
        self.check_saved(ASSETS)

    # TC32 - asset id is blank
    def test_tc32_asset_id_blank(self):
        self.assertEqual(self.run_it("Remove an asset", ""), "No asset has that id")

    # TC33 - new value isnt a number so it stops asking
    def test_tc33_edit_value_not_number(self):
        self.assertIs(self.run_it("Edit an asset", "1", "New Name", "", "cheap"), False)
        self.check_saved(ASSETS)

    # TC34 - new value is negative
    def test_tc34_edit_value_negative(self):
        self.assertIs(self.run_it("Edit an asset", "1", "", "", "-5", "", ""), False)
        self.check_saved(ASSETS)

    # TC35 - currency isnt recognised
    def test_tc35_currency_not_recognised(self):
        self.assertIs(self.run_it("Convert an asset value", "1", "ABC"), False)

    # TC36 - category is blank
    def test_tc36_category_blank(self):
        self.assertIs(self.run_it("View assets by category", "  "), False)

    # TC37 - status isnt recognised
    def test_tc37_status_not_recognised(self):
        self.assertIs(self.run_it("Standardise a status", "Broken"), False)

    # TC38 - ids arent numbers
    def test_tc38_budget_ids_not_numbers(self):
        for ids in ("laptop", "1, b", ""):
            with self.subTest(ids=ids):
                self.assertIs(self.run_it("Replacement budget", ids, "10"), False)

    # TC39 - the same id twice
    def test_tc39_budget_ids_repeated(self):
        self.assertIsNone(self.run_it("Replacement budget", "1, 1", "10"))

    # TC40 - one of the ids isnt in the file
    def test_tc40_budget_id_not_found(self):
        self.assertIsNone(self.run_it("Replacement budget", "1, 99", "10"))

    # TC41 - percentage is over 100
    def test_tc41_percentage_over_100(self):
        self.assertIsNone(self.run_it("Replacement budget", "1, 4", "101"))

    # TC42 - percentage isnt a number
    def test_tc42_percentage_not_number(self):
        self.assertIs(self.run_it("Replacement budget", "1, 4", "ten"), False)

    # TC43 - an asset has no details, None and False both mean it didnt work
    def test_tc43_details_missing(self):
        self.write_json({"assets": [LAPTOP, {"asset_id": 2}]})
        for name in REPORTS:
            with self.subTest(name=name):
                self.assertIn(self.run_it(name), (None, False))
        self.assertIs(self.run_it("Calculate insurance cost", "2"), False)
        self.assertIs(self.run_it("Convert an asset value", "2", "USD"), False)

    # TC44 - file is missing or broken so it stops before asking anything
    def test_tc44_file_missing_or_broken(self):
        self.path.write_text("{not valid json", encoding="utf-8")
        self.assertIs(self.run_it("Edit an asset"), False)
        self.path.unlink()
        self.assertIs(self.run_it("Inventory report"), False)

    # TC45 - path isnt a string or Path
    def test_tc45_path_not_text_or_path(self):
        self.assertIs(self.run_it("Inventory report", file_path=123), False)


if __name__ == "__main__":
    unittest.main()