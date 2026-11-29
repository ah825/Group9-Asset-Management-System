import unittest
import json
import tempfile
from pathlib import Path
from src.storage import save_asset

from tr169.test.blackbox.category_partition import test_save_asset_blackbox as save_tests

class TestSaveAssetLoop(unittest.TestCase):

    #LT1 zero iterations, true
    test_zero_iterations = (
        save_tests.TestSaveAssetBlackbox.test_valid_asset
    )

    #LT2 one iteration, false
    test_one_iteration_duplicate = (
        save_tests.TestSaveAssetBlackbox.test_duplicate_assets
    )

    #LT3 two iterations, false
    test_two_iterations_duplicate = (
        save_tests.TestSaveAssetBlackbox.test_duplicate_id_after_asset
    )

    #LT4, LT5, LT6 simple loop testing, true
    #Tests 1, 2 and 10 iterations without early termination.
    def test_multiple_iterations_no_duplicate(self):
        for count in [1, 2, 10]:
            with self.subTest(iterations=count):
                with tempfile.TemporaryDirectory() as temp:
                    path = Path(temp) / "assets.json"

                    existing_assets = [
                        {
                            "asset_id": i + 1,
                            "name": "Laptop",
                            "category": "Electronics",
                            "value": 750,
                            "status": "Available",
                            "location": "Office"
                        }
                        for i in range(count)
                    ]

                    path.write_text(
                        json.dumps({"assets": existing_assets}),
                        encoding="utf-8"
                    )

                    new_asset = existing_assets[0].copy()
                    new_asset["asset_id"] = count + 1

                    result = save_asset(new_asset, path)

                    self.assertTrue(result)

                    data = json.loads(path.read_text(encoding="utf-8"))

                    self.assertEqual(
                        data["assets"],
                        existing_assets + [new_asset]
                    )


#10 iterations selected, all 4 tests passed, all 6 loops passed