# white box testing - mutation testing
# tool: unittest
# kills the mutants (small changes to the code) that the other compare_assets tests missed

import json
import tempfile
import unittest
from pathlib import Path

from src import compare_assets as module


class TestCompareAssetsMutation(unittest.TestCase):

    # M1, kills PROJECT_ROOT = Path(...) -> PROJECT_ROOT = None
    def test_m1_project_root(self):
        self.assertEqual(module.PROJECT_ROOT, Path(module.__file__).resolve().parent.parent)

    # M2, kills round(..., 2) -> round(..., 3), the values need more than 2 decimal places to show it
    def test_m2_difference_rounding(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "assets.json"
            path.write_text(json.dumps({"assets": [{"asset_id": 1, "value": 10.126},
                                                   {"asset_id": 2, "value": 0}]}), encoding="utf-8")
            self.assertEqual(module.compare_assets(1, 2, path)[2], 10.13)


if __name__ == "__main__":
    unittest.main()