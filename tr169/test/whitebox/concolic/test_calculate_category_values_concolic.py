from tr169.test.whitebox.symbolic.test_calculate_category_values_symbolic import (
    TestCalculateCategoryValuesSymbolic as SymbolicTests
)

from src.category_values import calculate_category_values


class TestCalculateCategoryValuesConcolic(SymbolicTests):

    #explore validation failure after successful iterations
    def test_negate_condition_later_iteration(self):
        assets = [
            {"category": "Electronics", "value": 100},
            {"category": "Furniture", "value": 200},
            {"category": "Electronics", "value": -50}
        ]

        self.assertIsNone(calculate_category_values(assets))