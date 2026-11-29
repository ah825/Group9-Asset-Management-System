import random
import string
import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from src.storage import save_asset
from unittest.mock import patch


class TestSaveAssetRandom(unittest.TestCase):

    def test_random_valid_assets(self):
        rng = random.Random(0)

        for i in range(100):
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

            with self.subTest(iteration=i):
                with TemporaryDirectory() as directory:
                    path = Path(directory) / "assets.json"
                    path.write_text('{"assets": []}')

                    self.assertTrue(save_asset(asset, path))

                    data = json.loads(path.read_text())

                    self.assertEqual(data["assets"], [asset])


    def test_random_duplicate_ids(self):
        rng = random.Random(0)

        for i in range(50):
            asset = {
                "asset_id": rng.randint(1, 100000),
                "name": "Laptop",
                "category": "Electronics",
                "value": round(rng.uniform(0, 10000), 2),
                "status": "Active",
                "location": "Office"
            }

            with self.subTest(iteration=i):
                with TemporaryDirectory() as directory:
                    path = Path(directory) / "assets.json"

                    path.write_text(
                        json.dumps({"assets": [asset]})
                    )

                    duplicate = asset.copy()
                    duplicate["name"] = "Duplicate Asset"

                    self.assertFalse(save_asset(duplicate, path))

                    data = json.loads(path.read_text())

                    self.assertEqual(data["assets"], [asset])

    def test_random_invalid_storage(self):
        rng = random.Random(0)

        for i in range(100):
            asset = {
                "asset_id": rng.randint(1, 100000),
                "name": "Laptop",
                "category": "Electronics",
                "value": round(rng.uniform(0, 10000), 2),
                "status": "Active",
                "location": "Office"
            }

            state = rng.choice([
                "missing",
                "empty",
                "invalid_json",
                "invalid_root",
                "invalid_assets"
            ])

            with self.subTest(iteration=i, state=state):
                with TemporaryDirectory() as directory:
                    path = Path(directory) / "assets.json"

                    if state == "empty":
                        path.write_text("")

                    elif state == "invalid_json":
                        path.write_text("invalid JSON")

                    elif state == "invalid_root":
                        path.write_text("[]")

                    elif state == "invalid_assets":
                        path.write_text('{"assets": 123}')

                    original = (
                        path.read_text() if path.exists() else None
                    )

                    self.assertFalse(save_asset(asset, path))

                    if original is None:
                        self.assertFalse(path.exists())
                    else:
                        self.assertEqual(path.read_text(), original)

    def test_random_invalid_assets(self):
        rng = random.Random(0)

        for i in range(50):
            asset = {
                "asset_id": rng.randint(1, 100000),
                "name": "Laptop",
                "category": "Electronics",
                "value": rng.uniform(0, 10000),
                "status": "Active",
                "location": "Office"
            }

            if rng.choice([True, False]):
                field = rng.choice(list(asset.keys()))
                del asset[field]
            else:
                asset = rng.choice([
                    None, [], "invalid", 123, True
                ])

            with self.subTest(iteration=i):
                with TemporaryDirectory() as directory:
                    path = Path(directory) / "assets.json"
                    path.write_text('{"assets": []}')

                    self.assertFalse(save_asset(asset, path))

                    self.assertEqual(
                        json.loads(path.read_text()),
                        {"assets": []}
                    )

    def test_random_existing_assets(self):
        rng = random.Random(0)

        for i in range(50):
            ids = rng.sample(range(1, 100000), 2)

            existing = {
                "asset_id": ids[0],
                "name": "Laptop",
                "category": "Electronics",
                "value": rng.uniform(0, 10000),
                "status": "Active",
                "location": "Office"
            }

            new_asset = existing.copy()
            new_asset["asset_id"] = ids[1]
            new_asset["name"] = "New Laptop"

            with self.subTest(iteration=i):
                with TemporaryDirectory() as directory:
                    path = Path(directory) / "assets.json"

                    path.write_text(
                        json.dumps({"assets": [existing]})
                    )

                    self.assertTrue(save_asset(new_asset, path))

                    data = json.loads(path.read_text())

                    self.assertEqual(
                        data["assets"], [existing, new_asset]
                    )

    def test_default_storage_path(self):
        asset = {
            "asset_id": 1,
            "name": "Laptop",
            "category": "Electronics",
            "value": 500.0,
            "status": "Active",
            "location": "Office"
        }

        with TemporaryDirectory() as directory:
            root = Path(directory)
            path = root / "data" / "assets.json"

            path.parent.mkdir()
            path.write_text('{"assets": []}')

            with patch("src.storage.PROJECT_ROOT", root):
                self.assertTrue(save_asset(asset))

            data = json.loads(path.read_text())

            self.assertEqual(data["assets"], [asset])

    def test_write_error(self):
        asset = {
            "asset_id": 1,
            "name": "Laptop",
            "category": "Electronics",
            "value": 500.0,
            "status": "Active",
            "location": "Office"
        }

        with TemporaryDirectory() as directory:
            path = Path(directory) / "assets.json"
            path.write_text('{"assets": []}')

            with patch(
                "src.storage.os.replace",
                side_effect=OSError("Write failed")
            ):
                self.assertFalse(save_asset(asset, path))

            self.assertEqual(
                json.loads(path.read_text()),
                {"assets": []}
            )

    def test_cleanup_error(self):
        asset = {
            "asset_id": 1,
            "name": "Laptop",
            "category": "Electronics",
            "value": 500.0,
            "status": "Active",
            "location": "Office"
        }

        with TemporaryDirectory() as directory:
            path = Path(directory) / "assets.json"
            path.write_text('{"assets": []}')

            with patch(
                "pathlib.Path.unlink",
                side_effect=OSError("Cleanup failed")
            ):
                self.assertTrue(save_asset(asset, path))

            self.assertEqual(
                json.loads(path.read_text()),
                {"assets": [asset]}
            )