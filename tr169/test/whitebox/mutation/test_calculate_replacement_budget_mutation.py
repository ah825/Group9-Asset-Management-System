import inspect
import unittest
from src import replacement_budget


class TestCalculateReplacementBudgetMutation(unittest.TestCase):

    #create and execute mutated version without modifying original file
    def create_mutant(self, original, replacement):
        source = inspect.getsource(
            replacement_budget.calculate_replacement_budget
        )

        self.assertIn(original, source)

        mutated_source = source.replace(
            original, replacement, 1
        )

        namespace = vars(replacement_budget).copy()
        exec(mutated_source, namespace)

        return namespace["calculate_replacement_budget"]

    #verify original function passes and mutated function produces different result
    def check_mutant(self, original, replacement,
                     assets, ids, percentage, expected):

        mutant = self.create_mutant(original, replacement)

        original_result = (
            replacement_budget.calculate_replacement_budget(
                assets, ids, percentage
            )
        )

        mutated_result = mutant(assets, ids, percentage)

        self.assertEqual(original_result, expected)
        self.assertNotEqual(mutated_result, expected)

    #M1, replace addition with subtraction
    def test_mutation_base_cost(self):
        self.check_mutant(
            "base_cost +=",
            "base_cost -=",
            [{"asset_id": 1, "value": 100}],
            [1],
            10,
            {
                "replacement_count": 1,
                "base_cost": 100.0,
                "contingency_cost": 10.0,
                "total_budget": 110.0
            }
        )

    #M2, incorrect contingency divisor
    def test_mutation_contingency_divisor(self):
        self.check_mutant(
            "contingency_percentage / 100",
            "contingency_percentage / 10",
            [{"asset_id": 1, "value": 100}],
            [1],
            10,
            {
                "replacement_count": 1,
                "base_cost": 100.0,
                "contingency_cost": 10.0,
                "total_budget": 110.0
            }
        )

    #M3, subtract contingency from base cost
    def test_mutation_total_budget(self):
        self.check_mutant(
            "base_cost + contingency_cost",
            "base_cost - contingency_cost",
            [{"asset_id": 1, "value": 100}],
            [1],
            10,
            {
                "replacement_count": 1,
                "base_cost": 100.0,
                "contingency_cost": 10.0,
                "total_budget": 110.0
            }
        )

    #M4, count all assets instead of selected assets
    def test_mutation_replacement_count(self):
        self.check_mutant(
            "len(selected_ids)",
            "len(assets)",
            [
                {"asset_id": 1, "value": 100},
                {"asset_id": 2, "value": 200}
            ],
            [1],
            10,
            {
                "replacement_count": 1,
                "base_cost": 100.0,
                "contingency_cost": 10.0,
                "total_budget": 110.0
            }
        )

    #M5, remove duplicate selection validation
    def test_mutation_duplicate_selection(self):
        self.check_mutant(
            "if asset_id in selected_ids:",
            "if False:",
            [{"asset_id": 1, "value": 100}],
            [1, 1],
            10,
            None
        )

    #M6, reduce monetary rounding precision
    def test_mutation_rounding(self):
        self.check_mutant(
            "round(total_budget, 2)",
            "round(total_budget, 1)",
            [{"asset_id": 1, "value": 100.26}],
            [1],
            10,
            {
                "replacement_count": 1,
                "base_cost": 100.26,
                "contingency_cost": 10.03,
                "total_budget": 110.29
            }
        )