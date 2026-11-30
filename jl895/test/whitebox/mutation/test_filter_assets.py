# white box testing - mutation testing
# tool: mutmut (mutants), unittest (tests)
# kills the filter_assets mutants that survived the category partition, condition and loop tests
# two other mutants survive because they are equivalent (they never change the result):
#   matches_text = False -> None, both count as false in "if not matches_text"
#   break -> continue, matches_text is already False so checking the other filters changes nothing

import unittest
from pathlib import Path

from src import filter_assets as module


class TestFilterAssetsMutation(unittest.TestCase):

    # M1, kills PROJECT_ROOT = Path(...) -> PROJECT_ROOT = None
    def test_m1_project_root(self):
        self.assertEqual(module.PROJECT_ROOT, Path(module.__file__).resolve().parent.parent)


if __name__ == "__main__":
    unittest.main()