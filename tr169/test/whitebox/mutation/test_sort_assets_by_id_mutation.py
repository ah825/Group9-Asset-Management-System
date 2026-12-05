import unittest
import inspect
import json
import tempfile
from pathlib import Path
from src import sort_assets


class TestSortAssetsByIdMutation(unittest.TestCase):

    def setUp(self):
        #Isolate filesystem operations from assets
        self.temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)
        self.path = Path(self.temp_dir.name) / "assets.json"

    def create_mutant(self, original, replacement):
        #modified function

        source = inspect.getsource(sort_assets.sort_assets_by_id)

        #Intended mutation is applied
        self.assertIn(original, source)

        mutated_source = source.replace(original, replacement, 1)

        #Preserve access to dependencies
        namespace = vars(sort_assets).copy()
        exec(mutated_source, namespace)

        return namespace["sort_assets_by_id"]

    def execute_function(self, function, ids):
        #run each function

        data = {
            "assets": [
                {"asset_id": asset_id}
                for asset_id in ids
            ]
        }

        with self.path.open("w", encoding="utf-8") as file:
            json.dump(data, file)

        result = function(self.path)

        with self.path.open("r", encoding="utf-8") as file:
            stored_data = json.load(file)

        stored_ids = [
            asset["asset_id"]
            for asset in stored_data["assets"]
        ]

        return result, stored_ids

    def check_mutant(self, original, replacement, ids, expected):
        mutant = self.create_mutant(original, replacement)

        #Original function satisfies the expected behaviour
        original_result = self.execute_function(
            sort_assets.sort_assets_by_id, ids
        )
        self.assertEqual(original_result, expected)

        #Mutant killed when behaviour differs
        mutated_result = self.execute_function(mutant, ids)
        self.assertNotEqual(mutated_result, expected)

    #M1, reverse required sorting direction
    def test_descending_sort_mutant(self):
        self.check_mutant(
            'key=lambda asset: asset["asset_id"]',
            'key=lambda asset: asset["asset_id"], reverse=True',
            [2, 1, 3],
            (True, [1, 2, 3])
        )

    #M2, preserve original ordering
    def test_missing_sort_mutant(self):
        self.check_mutant(
            'key=lambda asset: asset["asset_id"]',
            'key=lambda asset: 0',
            [2, 1, 3],
            (True, [1, 2, 3])
        )

    #M3, off-by-one error
    def test_zero_id_mutant(self):
        self.check_mutant(
            "asset_id <= 0",
            "asset_id < 0",
            [0, 1],
            (False, [0, 1])
        )

    #M4, disable duplicate ID detection
    def test_duplicate_id_mutant(self):
        self.check_mutant(
            "if asset_id in seen_ids:",
            "if False:",
            [1, 1],
            (False, [1, 1])
        )

    #M5, remove rejection of negative IDs
    def test_negative_id_mutant(self):
        self.check_mutant(
            "asset_id <= 0",
            "asset_id == 0",
            [-1, 2],
            (False, [-1, 2])
        )

    #M6, simulate successful sorting without persistance
    def test_missing_persistence_mutant(self):
        self.check_mutant(
            "os.replace(temp_path, path)",
            "pass",
            [3, 2, 1],
            (True, [1, 2, 3])
        )