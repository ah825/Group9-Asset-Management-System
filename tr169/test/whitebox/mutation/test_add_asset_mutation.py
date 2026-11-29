import unittest
import inspect
from unittest.mock import patch
from src.storage import add_asset


class TestAddAssetMutation(unittest.TestCase):

    def create_mutant(self, original, replacement):
        source = inspect.getsource(add_asset)
        self.assertIn(original, source)

        mutated_source = source.replace(original, replacement, 1)

        namespace = add_asset.__globals__.copy()
        exec(mutated_source, namespace)

        return namespace["add_asset"]

    def run_function(self, function):
        inputs = [
            "1", "Laptop", "Electronics",
            "750", "Available", "Office"
        ]

        with patch("builtins.input", side_effect=inputs):
            return function()

    def test_validation_mutation(self):
        #MT13 reverse the validation condition.
        with patch("src.storage.save_asset", return_value=True):
            mutant = self.create_mutant(
                "if not valid:",
                "if valid:"
            )

            #original accepts valid input, mutant rejects it.
            self.assertTrue(self.run_function(add_asset))
            self.assertFalse(self.run_function(mutant))

    def test_save_outcome_mutation(self):
        #MT14 reverse the save outcome condition.
        with patch("src.storage.save_asset", return_value=True):
            mutant = self.create_mutant(
                "if save_asset(asset):",
                "if not save_asset(asset):"
            )

            #original reports success, mutant reports failure.
            self.assertTrue(self.run_function(add_asset))
            self.assertFalse(self.run_function(mutant))

    def test_return_value_mutation(self):
        #MT15 replace the successful return value.
        with patch("src.storage.save_asset", return_value=True):
            mutant = self.create_mutant(
                "return True",
                "return False"
            )

            #original returns True, mutant returns False.
            self.assertTrue(self.run_function(add_asset))
            self.assertFalse(self.run_function(mutant))