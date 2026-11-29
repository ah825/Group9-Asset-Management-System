import random
import string
import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from src.storage import init_storage
from unittest.mock import patch


class TestInitStorageRandom(unittest.TestCase):

    def test_random_filesystem_states(self):
        rng = random.Random(0)

        for i in range(100):
            filename = "".join(
                rng.choices(string.ascii_letters + string.digits, k=12)
            ) + ".json"

            state = rng.randint(0, 3)

            with self.subTest(iteration=i, state=state):
                with TemporaryDirectory() as directory:
                    path = Path(directory) / filename

                    if state == 1:
                        path.write_text('{"assets": []}')

                    elif state == 2:
                        path.mkdir()

                    elif state == 3:
                        path.write_text("invalid JSON")

                    result = init_storage(path)

                    self.assertEqual(result, state != 2)

                    if state == 0:
                        self.assertTrue(path.is_file())
                        self.assertEqual(
                            json.loads(path.read_text()),
                            {"assets": []}
                        )

                    elif state == 1:
                        self.assertEqual(
                            path.read_text(), '{"assets": []}'
                        )

                    elif state == 2:
                        self.assertTrue(path.is_dir())

                    elif state == 3:
                        self.assertEqual(
                            path.read_text(), "invalid JSON"
                        )

    def test_random_blocked_directory(self):
        rng = random.Random(0)

        for i in range(20):
            filename = "".join(
                rng.choices(string.ascii_letters, k=12)
            )

            with self.subTest(iteration=i):
                with TemporaryDirectory() as directory:
                    blocked = Path(directory) / filename
                    blocked.write_text("Existing file")

                    path = blocked / "assets.json"

                    self.assertFalse(init_storage(path))
                    self.assertEqual(
                        blocked.read_text(), "Existing file"
                    )

    def test_default_storage_path(self):
        with TemporaryDirectory() as directory:
            with patch("src.storage.PROJECT_ROOT", Path(directory)):
                result = init_storage()

                path = Path(directory) / "data" / "assets.json"

                self.assertTrue(result)
                self.assertTrue(path.is_file())
                self.assertEqual(
                    json.loads(path.read_text()),
                    {"assets": []}
                )

    def test_filesystem_error(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "assets.json"

            with patch(
                "pathlib.Path.mkdir",
                side_effect=PermissionError("Permission denied")
            ):
                self.assertFalse(init_storage(path))

            self.assertFalse(path.exists())