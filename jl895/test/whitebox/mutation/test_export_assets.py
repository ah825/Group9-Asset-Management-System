# white box testing - mutation testing
# tool: unittest
# kills the mutants (small changes to the code) that the other export_assets tests missed

import json
import tempfile
import unittest
from pathlib import Path

from src import export_assets as module


class TestExportAssetsMutation(unittest.TestCase):

    # M1, kills PROJECT_ROOT = Path(...) -> PROJECT_ROOT = None
    def test_m1_project_root(self):
        self.assertEqual(module.PROJECT_ROOT, Path(module.__file__).resolve().parent.parent)

    # M2, kills replace=False -> replace=True, replace has to be left out to show it
    def test_m2_does_not_replace_by_default(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "assets.json"
            path.write_text(json.dumps({"assets": [{"name": "Desk"}]}), encoding="utf-8")
            csv_path = Path(folder) / "report.csv"
            csv_path.write_text("old report", encoding="utf-8")
            self.assertIsNone(module.export_assets("report", file_path=path))
            self.assertEqual(csv_path.read_text(encoding="utf-8"), "old report")


if __name__ == "__main__":
    unittest.main()