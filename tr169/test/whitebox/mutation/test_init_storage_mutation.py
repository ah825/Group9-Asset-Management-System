import unittest
import inspect
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from src.storage import init_storage, PROJECT_ROOT


# White-box testing technique Mutation testing

class TestInitStorageMutation(unittest.TestCase):

    def create_mutant(self, original, replacement):
        source = inspect.getsource(init_storage)

        self.assertIn(original, source)

        mutated_source = source.replace(original, replacement, 1)

        namespace = {
            "Path": Path,
            "json": json,
            "PROJECT_ROOT": PROJECT_ROOT
        }

        exec(mutated_source, namespace)

        return namespace["init_storage"]



    #MT7 String constant replacement, mutant overwrites
    def test_file_mode_mutation(self):
        mutant = self.create_mutant(
            'path.open("x"',
            'path.open("w"'
        )

        with TemporaryDirectory() as directory:
            path = Path(directory) / "assets.json"
            expected = {"assets": [{"asset_id": 1}]}

            path.write_text(json.dumps(expected))

            self.assertTrue(init_storage(path))
            self.assertEqual(
                json.loads(path.read_text()), expected
            )

            self.assertTrue(mutant(path))
            self.assertNotEqual(
                json.loads(path.read_text()), expected
            )

    #MT8 logical operator deletion, mutant rejects it.
    def test_existing_file_mutation(self):
        mutant = self.create_mutant(
            'not path.is_file()',
            'path.is_file()'
        )

        with TemporaryDirectory() as directory:
            path = Path(directory) / "assets.json"
            path.write_text('{"assets": []}')

            self.assertTrue(init_storage(path))
            self.assertFalse(mutant(path))

    #MT9 boolean constant replacement, mutant fails.
    def test_directory_creation_mutation(self):
        mutant = self.create_mutant(
            'exist_ok=True',
            'exist_ok=False'
        )

        with TemporaryDirectory() as directory:
            path = Path(directory) / "original.json"

            self.assertTrue(init_storage(path))
            self.assertTrue(path.is_file())

            mutant_path = Path(directory) / "mutant.json"

            self.assertFalse(mutant(mutant_path))
            self.assertFalse(mutant_path.exists())



#Pynguin adapter mutation results:
# Generated tests: 856, Reported mutation score: 100%, Branch coverage: 85.19%, Statement coverage: 100%