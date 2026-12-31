# white box testing - mutation testing
# tool: unittest
# kills the mutant (a small change to the code) that the other pick_assets tests missed

import unittest
from pathlib import Path

from src import pick_assets as module


class TestPickAssetsMutation(unittest.TestCase):

    # M1, kills PROJECT_ROOT = Path(...) -> PROJECT_ROOT = None
    def test_m1_project_root(self):
        self.assertEqual(module.PROJECT_ROOT, Path(module.__file__).resolve().parent.parent)


if __name__ == "__main__":
    unittest.main()