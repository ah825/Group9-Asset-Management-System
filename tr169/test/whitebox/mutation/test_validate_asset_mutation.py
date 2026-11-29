import unittest
import inspect
import math

from src.storage import validate_asset


#white-box testing Mutation testing

class TestValidateAssetMutation(unittest.TestCase):

    def create_mutant(self, original, replacement):
        source = inspect.getsource(validate_asset)

        self.assertIn(original, source)

        mutated_source = source.replace(original, replacement, 1)

        namespace = {"math": math}
        exec(mutated_source, namespace)

        return namespace["validate_asset"]


    #MT1 relational operator replacement, mutant accepts it.
    def test_asset_id_boundary_mutation(self):
        mutant = self.create_mutant(
            'asset["asset_id"] <= 0',
            'asset["asset_id"] < 0'
        )

        asset = {
            "asset_id": 0,
            "name": "Laptop",
            "category": "Electronics",
            "value": 750,
            "status": "Available",
            "location": "Office"
        }

        expected = (False, "Invalid asset input")

        self.assertEqual(validate_asset(asset), expected)
        self.assertNotEqual(mutant(asset), expected)



    #MT2 relational operator replacement, mutant rejects it.
    def test_asset_value_boundary_mutation(self):
        mutant = self.create_mutant(
            'asset["value"] < 0',
            'asset["value"] <= 0'
        )

        asset = {
            "asset_id": 1,
            "name": "Laptop",
            "category": "Electronics",
            "value": 0,
            "status": "Available",
            "location": "Office"
        }

        expected = (True, None)

        self.assertEqual(validate_asset(asset), expected)
        self.assertNotEqual(mutant(asset), expected)


    #MT3 Logical operator deletion, mutant rejects it.
    def test_finite_value_mutation(self):
        mutant = self.create_mutant(
            'not math.isfinite(asset["value"])',
            'math.isfinite(asset["value"])'
        )

        asset = {
            "asset_id": 1,
            "name": "Laptop",
            "category": "Electronics",
            "value": 750,
            "status": "Available",
            "location": "Office"
        }

        expected = (True, None)

        self.assertEqual(validate_asset(asset), expected)
        self.assertNotEqual(mutant(asset), expected)

    #MT4 logical operator deletion, mutant rejects it.
    def test_required_fields_mutation(self):
        mutant = self.create_mutant(
            'not required_fields.issubset(set(asset.keys()))',
            'required_fields.issubset(set(asset.keys()))'
        )

        asset = {
            "asset_id": 1,
            "name": "Laptop",
            "category": "Electronics",
            "value": 750,
            "status": "Available",
            "location": "Office"
        }

        expected = (True, None)

        self.assertEqual(validate_asset(asset), expected)
        self.assertNotEqual(mutant(asset), expected)


    #MT5 Logical operator replacement, mutant accepts it.
    def test_text_field_mutation(self):
        mutant = self.create_mutant(
            'or not asset[field].strip()',
            'and not asset[field].strip()'
        )

        asset = {
            "asset_id": 1,
            "name": "",
            "category": "Electronics",
            "value": 750,
            "status": "Available",
            "location": "Office"
        }

        expected = (False, "Invalid asset input")

        self.assertEqual(validate_asset(asset), expected)
        self.assertNotEqual(mutant(asset), expected)


    #MT6 boolean constant replacement, mutant returns False.
    def test_return_value_mutation(self):
        mutant = self.create_mutant(
            'return True, None',
            'return False, None'
        )

        asset = {
            "asset_id": 1,
            "name": "Laptop",
            "category": "Electronics",
            "value": 750,
            "status": "Available",
            "location": "Office"
        }

        expected = (True, None)

        self.assertEqual(validate_asset(asset), expected)
        self.assertNotEqual(mutant(asset), expected)

#All tests successfull, pyguin coverage 19.05
#Mutation score 100%