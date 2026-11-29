import unittest
import inspect
import json
import os
import tempfile
from pathlib import Path
from tempfile import TemporaryDirectory
from src.storage import save_asset, PROJECT_ROOT


class TestSaveAssetMutation(unittest.TestCase):

    def create_mutant(self, original, replacement):
        source = inspect.getsource(save_asset)
        self.assertIn(original, source)

        mutated_source = source.replace(original, replacement, 1)

        namespace = {
            "json": json,
            "os": os,
            "tempfile": tempfile,
            "Path": Path,
            "PROJECT_ROOT": PROJECT_ROOT
        }

        exec(mutated_source, namespace)
        return namespace["save_asset"]


    def test_required_fields_mutation(self):
        #MT10 reverse the required fields validation condition.
        mutant = self.create_mutant(
            "if not required_fields.issubset(set(asset.keys())):",
            "if required_fields.issubset(set(asset.keys())):"
        )

        asset = {
            "asset_id": 1,
            "name": "Laptop",
            "category": "Electronics",
            "value": 750,
            "status": "Available",
            "location": "Office"
        }

        with TemporaryDirectory() as directory:
            path = Path(directory) / "assets.json"
            path.write_text('{"assets": []}')

            #xpected original accepts the valid asset.
            self.assertTrue(save_asset(asset, path))

            #reset storage to ensure identical starting conditions.
            path.write_text('{"assets": []}')

            #expected mutant incorrectly rejects the valid asset.
            self.assertFalse(mutant(asset, path))


    def test_duplicate_id_mutation(self):
        #MT11 replace equality with inequality in duplicate detection.
        mutant = self.create_mutant(
            'if existing_asset.get("asset_id") == asset["asset_id"]:',
            'if existing_asset.get("asset_id") != asset["asset_id"]:'
        )

        asset = {
            "asset_id": 1,
            "name": "Laptop",
            "category": "Electronics",
            "value": 750,
            "status": "Available",
            "location": "Office"
        }

        with TemporaryDirectory() as directory:
            path = Path(directory) / "assets.json"
            original_data = {"assets": [asset]}
            path.write_text(json.dumps(original_data))

            # Expected: original rejects the duplicate asset.
            self.assertFalse(save_asset(asset, path))

            # Reset storage before executing the mutant.
            path.write_text(json.dumps(original_data))

            # Expected: mutant incorrectly accepts the duplicate.
            self.assertTrue(mutant(asset, path))


    def test_asset_persistence_mutation(self):
        #MT12 replace asset insertion with deletion of all records.
        mutant = self.create_mutant(
            'data["assets"].append(asset)',
            'data["assets"].clear()'
        )

        asset = {
            "asset_id": 1,
            "name": "Laptop",
            "category": "Electronics",
            "value": 750,
            "status": "Available",
            "location": "Office"
        }

        with TemporaryDirectory() as directory:
            path = Path(directory) / "assets.json"
            path.write_text('{"assets": []}')

            #expected: original successfully persists the asset.
            self.assertTrue(save_asset(asset, path))
            self.assertEqual(
                json.loads(path.read_text())["assets"], [asset]
            )

            #reset storage before executing the mutant.
            path.write_text('{"assets": []}')

            #expected mutant reports success without saving the asset.
            self.assertTrue(mutant(asset, path))
            self.assertEqual(
                json.loads(path.read_text())["assets"], []
            )