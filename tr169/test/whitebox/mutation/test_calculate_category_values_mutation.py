import inspect
import unittest
from src import category_values


class TestCalculateCategoryValuesMutation(unittest.TestCase):

    def check_mutant(self, original_code, mutated_code, assets, expected):

        source = inspect.getsource(
            category_values.calculate_category_values
        )

        #intended mutation can be applied
        self.assertIn(original_code, source)

        mutated_source = source.replace(
            original_code, mutated_code, 1
        )

        #execute mutant without modifying production file
        namespace = vars(category_values).copy()
        exec(mutated_source, namespace)

        mutant = namespace["calculate_category_values"]

        #confirm original implementation behaves correct
        self.assertEqual(
            category_values.calculate_category_values(assets),
            expected
        )

        #mutant is killed if result differs
        self.assertNotEqual(mutant(assets), expected)

    #M1, replace addition with subtraction
    def test_mutant_total_subtraction(self):
        assets = [
            {"category": "Electronics", "value": 100},
            {"category": "Electronics", "value": 200}
        ]

        expected = {
            "electronics": {"total": 300.0, "average": 150.0}
        }

        self.check_mutant(
            'category_values[category]["total"] += value',
            'category_values[category]["total"] -= value',
            assets,
            expected
        )

    #M2, incorrectly increment category count
    def test_mutant_category_count(self):
        assets = [
            {"category": "Electronics", "value": 100},
            {"category": "Electronics", "value": 200}
        ]

        expected = {
            "electronics": {"total": 300.0, "average": 150.0}
        }

        self.check_mutant(
            'category_values[category]["count"] += 1',
            'category_values[category]["count"] += 2',
            assets,
            expected
        )

    #M3, calculate averages using entire inventory size
    def test_mutant_average_denominator(self):
        assets = [
            {"category": "Electronics", "value": 100},
            {"category": "Furniture", "value": 200}
        ]

        expected = {
            "electronics": {"total": 100.0, "average": 100.0},
            "furniture": {"total": 200.0, "average": 200.0}
        }

        self.check_mutant(
            "round(total / count, 2)",
            "round(total / len(assets), 2)",
            assets,
            expected
        )

    #M4, remove caseinsensitive category grouping
    def test_mutant_capitalisation(self):
        assets = [
            {"category": "Electronics", "value": 100},
            {"category": "electronics", "value": 200}
        ]

        expected = {
            "electronics": {"total": 300.0, "average": 150.0}
        }

        self.check_mutant(
            "category = category.strip().lower()",
            "category = category.strip()",
            assets,
            expected
        )

    #M5, remove whitespace normalisation
    def test_mutant_whitespace(self):
        assets = [
            {"category": " Electronics", "value": 100},
            {"category": "Electronics ", "value": 200}
        ]

        expected = {
            "electronics": {"total": 300.0, "average": 150.0}
        }

        self.check_mutant(
            "category = category.strip().lower()",
            "category = category.lower()",
            assets,
            expected
        )

    #M6, remove negative value validation
    def test_mutant_negative_value(self):
        assets = [
            {"category": "Electronics", "value": -100}
        ]

        self.check_mutant(
            "if not math.isfinite(value) or value < 0:",
            "if not math.isfinite(value):",
            assets,
            None
        )