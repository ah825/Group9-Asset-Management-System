import random
import string
import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from src.storage import add_asset


class TestAddAssetRandom(unittest.TestCase):

    def test_random_valid_inputs(self):
        rng = random.Random(0)

        for i in range(30):
            asset = {
                "asset_id": rng.randint(1, 100000),
                "name": "".join(
                    rng.choices(string.ascii_letters, k=10)
                ),
                "category": rng.choice(
                    ["Electronics", "Furniture", "Equipment"]
                ),
                "value": round(rng.uniform(0, 10000), 2),
                "status": rng.choice(
                    ["Active", "Inactive", "Maintenance"]
                ),
                "location": rng.choice(
                    ["Office", "Warehouse", "Storage"]
                )
            }

            inputs = [str(value) for value in asset.values()]

            with self.subTest(iteration=i):
                with TemporaryDirectory() as directory:
                    root = Path(directory)
                    path = root / "data" / "assets.json"

                    path.parent.mkdir()
                    path.write_text('{"assets": []}')

                    with patch("src.storage.PROJECT_ROOT", root):
                        with patch("builtins.input", side_effect=inputs):
                            self.assertTrue(add_asset())

                    data = json.loads(path.read_text())

                    self.assertEqual(data["assets"], [asset])


    def test_random_invalid_inputs(self):
        rng = random.Random(0)

        for i in range(30):
            inputs = [
                str(rng.randint(1, 100000)),
                "Laptop",
                "Electronics",
                str(round(rng.uniform(0, 10000), 2)),
                "Active",
                "Office"
            ]

            index, invalid_value = rng.choice([
                (0, "invalid"),
                (0, "-1"),
                (1, ""),
                (2, ""),
                (3, "invalid"),
                (3, "-500"),
                (4, ""),
                (5, "")
            ])

            inputs[index] = invalid_value

            with self.subTest(iteration=i):
                with TemporaryDirectory() as directory:
                    root = Path(directory)
                    path = root / "data" / "assets.json"

                    path.parent.mkdir()
                    path.write_text('{"assets": []}')

                    with patch("src.storage.PROJECT_ROOT", root):
                        with patch("builtins.input", side_effect=inputs):
                            self.assertFalse(add_asset())

                    self.assertEqual(
                        json.loads(path.read_text()),
                        {"assets": []}
                    )

    def test_random_duplicate_ids(self):
        rng = random.Random(0)

        for i in range(20):
            asset_id = rng.randint(1, 100000)

            existing_asset = {
                "asset_id": asset_id,
                "name": "Laptop",
                "category": "Electronics",
                "value": 500.0,
                "status": "Active",
                "location": "Office"
            }

            inputs = [
                str(asset_id),
                "Monitor",
                "Electronics",
                str(round(rng.uniform(0, 10000), 2)),
                "Active",
                "Warehouse"
            ]

            with self.subTest(iteration=i):
                with TemporaryDirectory() as directory:
                    root = Path(directory)
                    path = root / "data" / "assets.json"

                    path.parent.mkdir()
                    path.write_text(json.dumps({
                        "assets": [existing_asset]
                    }))

                    with patch("src.storage.PROJECT_ROOT", root):
                        with patch("builtins.input", side_effect=inputs):
                            self.assertFalse(add_asset())

                    self.assertEqual(
                        json.loads(path.read_text()),
                        {"assets": [existing_asset]}
                    )