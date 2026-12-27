from tr169.test.whitebox.symbolic.test_calculate_location_values_symbolic import (
    TestCalculateLocationValuesSymbolic as SymbolicTests
)

from src.location_values import calculate_location_values


class TestCalculateLocationValuesConcolic(SymbolicTests):

    #explore validation failure after successful iterations
    def test_negate_condition_later_iteration(self):
        assets = [
            {"location": "Office A", "value": 100},
            {"location": "Office B", "value": 200},
            {"location": "Office A", "value": -50}
        ]

        self.assertIsNone(calculate_location_values(assets))