import unittest
import inspect
from src.inventory_report import generate_inventory_report


class TestGenerateInventoryReportMutation(unittest.TestCase):

    def create_mutant(self, original, replacement):
        source = inspect.getsource(generate_inventory_report)
        self.assertIn(original, source)
        mutated_source = source.replace(original, replacement, 1)
        namespace = globals().copy()
        exec(mutated_source, namespace)

        return namespace["generate_inventory_report"]


    #TC1, incorrect category count increment
    def test_mutation_increment(self):
        mutant = self.create_mutant("+= 1", "-= 1")

        assets = [
            {"category": "Electronics"},
            {"category": "Electronics"}
        ]

        expected = (2, {"electronics": 2})

        self.assertEqual(generate_inventory_report(assets), expected)
        self.assertNotEqual(mutant(assets), expected)


    #TC2, incorrect initial category count
    def test_mutation_initial_count(self):
        mutant = self.create_mutant(
            "category_counts[category] = 1",
            "category_counts[category] = 0"
        )

        assets = [{"category": "Electronics"}]
        expected = (1, {"electronics": 1})

        self.assertEqual(generate_inventory_report(assets), expected)
        self.assertNotEqual(mutant(assets), expected)


    #TC3, remove case normalisation
    def test_mutation_case_normalisation(self):
        mutant = self.create_mutant(
            ".strip().lower()", ".strip()"
        )

        assets = [
            {"category": "Electronics"},
            {"category": "electronics"}
        ]

        expected = (2, {"electronics": 2})

        self.assertEqual(generate_inventory_report(assets), expected)
        self.assertNotEqual(mutant(assets), expected)


    #TC4, remove whitespace normalisation
    def test_mutation_whitespace_normalisation(self):
        mutant = self.create_mutant(
            ".strip().lower()", ".lower()"
        )

        assets = [
            {"category": " Electronics "},
            {"category": "Electronics"}
        ]

        expected = (2, {"electronics": 2})

        self.assertEqual(generate_inventory_report(assets), expected)
        self.assertNotEqual(mutant(assets), expected)


    #TC5, reverse category validation
    def test_mutation_category_validation(self):
        mutant = self.create_mutant(
            "if not category.strip():",
            "if category.strip():"
        )

        assets = [{"category": ""}]

        self.assertIsNone(generate_inventory_report(assets))
        self.assertIsNotNone(mutant(assets))


    #TC6, count categories instead of individual assets
    def test_mutation_total_count(self):
        mutant = self.create_mutant(
            "return len(assets), category_counts",
            "return len(category_counts), category_counts"
        )

        assets = [
            {"category": "Electronics"},
            {"category": "Electronics"}
        ]

        expected = (2, {"electronics": 2})

        self.assertEqual(generate_inventory_report(assets), expected)
        self.assertNotEqual(mutant(assets), expected)