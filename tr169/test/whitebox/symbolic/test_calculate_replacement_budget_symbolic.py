import unittest
from tr169.test.blackbox.category_partition import (
    test_calculate_replacement_budget_blackbox as blackbox
)


class TestCalculateReplacementBudgetSymbolic(unittest.TestCase):

    #reuse concrete tests corresponding to symbolic paths.
    def test_symbolic_paths(self):
        paths = [
            "test_invalid_inventory_type",
            "test_invalid_selection_type",
            "test_invalid_contingency_type",
            "test_negative_contingency",
            "test_zero_selected_id",
            "test_duplicate_selected_ids",
            "test_invalid_asset_type",
            "test_missing_asset_id",
            "test_duplicate_inventory_ids",
            "test_negative_value",
            "test_nonexistent_selected_id",
            "test_non_finite_budget",
            "test_empty_selection",
            "test_single_integer_zero_contingency",
            "test_single_integer_positive_contingency",
            "test_single_integer_maximum_contingency"
        ]

        for path in paths:
            with self.subTest(path=path):
                case = blackbox.TestCalculateReplacementBudgetBlackbox(path)
                case.setUp()
                getattr(case, path)()