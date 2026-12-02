import inspect
import unittest
from src.values import calculate_asset_values


class TestCalculateAssetValuesMutation(unittest.TestCase):

    def create_mutant(self, original, replacement):
        source = inspect.getsource(calculate_asset_values)
        self.assertIn(original, source)

        mutated_source = source.replace(original, replacement, 1)
        namespace = calculate_asset_values.__globals__.copy()

        exec(mutated_source, namespace)

        return namespace["calculate_asset_values"]

    #TC1, incorrect total accumulation
    def test_total_mutation(self):
        mutant = self.create_mutant(
            "total += value", "total -= value"
        )

        assets = [{"value": 100}, {"value": 200}]
        self.assertEqual(calculate_asset_values(assets), (300, 150))
        self.assertNotEqual(mutant(assets), (300, 150))


    #TC2, incorrect average calculation
    def test_average_mutation(self):
        mutant = self.create_mutant(
            "total / len(assets)", "total * len(assets)"
        )

        assets = [{"value": 100}, {"value": 200}]
        self.assertEqual(calculate_asset_values(assets), (300, 150))
        self.assertNotEqual(mutant(assets), (300, 150))


    #TC3, incorrect zero-value boundary
    def test_boundary_mutation(self):
        mutant = self.create_mutant(
            "value < 0", "value <= 0"
        )

        assets = [{"value": 0}]
        self.assertEqual(calculate_asset_values(assets), (0, 0))
        self.assertNotEqual(mutant(assets), (0, 0))


    #TC4, detect reversed finite-value validation
    def test_finite_mutation(self):
        mutant = self.create_mutant(
            "not math.isfinite(value)", "math.isfinite(value)"
        )

        assets = [{"value": 100}]
        self.assertEqual(calculate_asset_values(assets), (100, 100))
        self.assertNotEqual(mutant(assets), (100, 100))


    #TC5, reversed required-field validation
    def test_required_field_mutation(self):
        mutant = self.create_mutant(
            '"value" not in asset', '"value" in asset'
        )

        assets = [{"value": 100}]
        self.assertEqual(calculate_asset_values(assets), (100, 100))
        self.assertNotEqual(mutant(assets), (100, 100))


    #TC6, incorrect empty-list handling
    def test_empty_list_mutation(self):
        mutant = self.create_mutant(
            "return 0.0, 0.0", "return None"
        )

        self.assertEqual(calculate_asset_values([]), (0, 0))
        self.assertNotEqual(mutant([]), (0, 0))