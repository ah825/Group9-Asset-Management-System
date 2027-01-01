# white box testing - mutation testing
# tool: unittest
# kills the mutant (a small change to the code) that the other page_assets tests missed

import unittest
from pathlib import Path

from src import page_assets as module


class TestPageAssetsMutation(unittest.TestCase):

    # M1, kills PROJECT_ROOT = Path(...) -> PROJECT_ROOT = None
    def test_m1_project_root(self):
        self.assertEqual(module.PROJECT_ROOT, Path(module.__file__).resolve().parent.parent)


if __name__ == "__main__":
    unittest.main()