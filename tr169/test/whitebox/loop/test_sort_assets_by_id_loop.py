import unittest
import json
import tempfile
from pathlib import Path
from src.sort_assets import sort_assets_by_id


class TestSortAssetsByIdLoop(unittest.TestCase):

    def setUp(self):
        #Isolate each test to prevent changes to storage
        self.temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)
        self.path = Path(self.temp_dir.name) / "assets.json"

    def check_loop(self, ids, expected):
        #check sorting behaviour

        data = {
            "assets": [
                {"asset_id": asset_id}
                for asset_id in ids
            ]
        }

        with self.path.open("w", encoding="utf-8") as file:
            json.dump(data, file)

        #Preserve original contents to detect changes
        original = self.path.read_bytes()

        self.assertEqual(
            sort_assets_by_id(self.path),
            expected
        )

        if expected:
            with self.path.open("r", encoding="utf-8") as file:
                result = json.load(file)

            #Verify successful sorting
            self.assertEqual(
                [asset["asset_id"] for asset in result["assets"]],
                sorted(ids)
            )
        else:
            #Failed verification doesnt change storage
            self.assertEqual(self.path.read_bytes(), original)

    #Verify an empty inventory
    def test_zero_iterations(self):
        self.check_loop([], True)

    def test_one_iteration(self):
        self.check_loop([1], True)

    def test_two_iterations(self):
        self.check_loop([2, 1], True)

    #Reverse order
    def test_many_iterations(self):
        self.check_loop(list(range(100, 0, -1)), True)

    #Stops immediately
    def test_early_termination_first(self):
        self.check_loop([-1, 2, 3], False)

    #Duplicate detection
    def test_early_termination_later(self):
        self.check_loop([1, 2, 3, 2], False)