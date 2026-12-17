import inspect
import unittest
from src import location_values


class TestCalculateLocationValuesMutation(unittest.TestCase):

    def check_mutant(self, original_code, mutated_code, assets, expected):

        source = inspect.getsource(
            location_values.calculate_location_values
        )

        #intended mutation can be applied
        self.assertIn(original_code, source)

        mutated_source = source.replace(
            original_code, mutated_code, 1
        )

        #execute mutant without modifying production file
        namespace = vars(location_values).copy()
        exec(mutated_source, namespace)

        mutant = namespace["calculate_location_values"]

        #confirm original implementation behaves correct
        self.assertEqual(
            location_values.calculate_location_values(assets),
            expected
        )

        #mutant is killed if result differs
        self.assertNotEqual(mutant(assets), expected)

    #M1, replace addition with subtraction
    def test_mutant_total_subtraction(self):
        assets = [
            {"location": "Office A", "value": 100},
            {"location": "Office A", "value": 200}
        ]

        expected = {
            "office a": 300.0
        }

        self.check_mutant(
            'location_values[location] += value',
            'location_values[location] -= value',
            assets,
            expected
        )

    #M2, initialise location totals with incorrect value
    def test_mutant_initial_location_value(self):
        assets = [
            {"location": "Office A", "value": 100},
            {"location": "Office A", "value": 200}
        ]

        expected = {
            "office a": 300.0
        }

        self.check_mutant(
            "location_values[location] = 0.0",
            "location_values[location] = 1.0",
            assets,
            expected
        )

    #M3, reduce precision of calculations
    def test_mutant_rounding_precision(self):
        assets = [
            {"location": "Office A", "value": 100.25},
            {"location": "Office A", "value": 200.12}
        ]

        expected = {
            "office a": 300.37
        }

        self.check_mutant(
            "round(location_values[location], 2)",
            "round(location_values[location], 1)",
            assets,
            expected
        )

    #M4, remove caseinsensitive location grouping
    def test_mutant_capitalisation(self):
        assets = [
            {"location": "Office A", "value": 100},
            {"location": "office a", "value": 200}
        ]

        expected = {
            "office a": 300.0
        }

        self.check_mutant(
            "location = location.strip().lower()",
            "location = location.strip()",
            assets,
            expected
        )

    #M5, remove whitespace normalisation
    def test_mutant_whitespace(self):
        assets = [
            {"location": " Office A", "value": 100},
            {"location": "Office A ", "value": 200}
        ]

        expected = {
            "office a": 300.0
        }

        self.check_mutant(
            "location = location.strip().lower()",
            "location = location.lower()",
            assets,
            expected
        )

    #M6, remove negative value validation
    def test_mutant_negative_value(self):
        assets = [
            {"location": "Office A", "value": -100}
        ]

        self.check_mutant(
            "if not math.isfinite(value) or value < 0:",
            "if not math.isfinite(value):",
            assets,
            None
        )