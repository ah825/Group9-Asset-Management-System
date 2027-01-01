# white box testing - mutation testing
# tool: unittest, input() is faked with patch
# kills the mutants (small changes to the code) that the other run_feature tests missed
# most of them change some text ("text" -> "XXtextXX") so these tests check all of the questions

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.main import run_feature

LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
VAN = {"asset_id": 1, "name": "Van", "category": "Vehicles",
       "value": 9000.0, "status": "In Use", "location": "Depot"}


class TestRunFeatureMutation(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"
        self.write_assets(LAPTOP)

    def tearDown(self):
        self.temp.cleanup()

    def write_assets(self, *assets):
        self.path.write_text(json.dumps({"assets": list(assets)}), encoding="utf-8")

    # gives back the questions that were asked and the result
    def run_it(self, name, *answers):
        with patch("builtins.input", side_effect=list(answers)) as fake_input:
            result = run_feature(name, self.path)
        return [call.args[0] for call in fake_input.call_args_list], result

    # M1, kills the change to the asset id question
    def test_m1_asset_id_question(self):
        questions, result = self.run_it("Calculate insurance cost", "1")
        self.assertEqual(questions, ["Enter the asset id: "])

    # M2, kills break -> continue, the first asset is used when 2 assets have the same id
    def test_m2_first_asset_with_id(self):
        self.write_assets(LAPTOP, VAN)
        questions, result = self.run_it("Calculate insurance cost", "1")
        self.assertEqual(result, 37.5)

    # M3, kills the change to the questions about the new details
    def test_m3_edit_questions(self):
        questions, result = self.run_it("Edit an asset", "1", "", "", "", "", "")
        self.assertEqual(questions[1:], [
            "Enter the name (or press Enter to keep Dell Laptop): ",
            "Enter the category (or press Enter to keep Electronics): ",
            "Enter the value (or press Enter to keep 750.0): ",
            "Enter the status (or press Enter to keep Available): ",
            "Enter the location (or press Enter to keep Office): "])

    # M4 and M5, kills the changes to the name and the text in the remove question
    def test_m4_m5_remove_question(self):
        questions, result = self.run_it("Remove an asset", "1", "n")
        self.assertEqual(questions[1], "Are you sure you want to remove Dell Laptop? (y/n): ")

    # M6, kills the change to the currency question
    def test_m6_currency_question(self):
        questions, result = self.run_it("Convert an asset value", "1", "EUR")
        self.assertEqual(questions[1], "Enter the currency (USD, EUR or JPY): ")

    # M7, kills the change to the category question
    def test_m7_category_question(self):
        questions, result = self.run_it("View assets by category", "Electronics")
        self.assertEqual(questions, ["Enter the category: "])

    # M8, kills the change to the status question
    def test_m8_status_question(self):
        questions, result = self.run_it("Standardise a status", "in use")
        self.assertEqual(questions, ["Enter the status: "])

    # M9 and M10, kills the changes to the ids and percentage questions
    def test_m9_m10_budget_questions(self):
        questions, result = self.run_it("Replacement budget", "1", "")
        self.assertEqual(questions, ["Enter the asset ids, separated by commas: ",
                                     "Enter the contingency percentage (or press Enter for 0): "])


if __name__ == "__main__":
    unittest.main()