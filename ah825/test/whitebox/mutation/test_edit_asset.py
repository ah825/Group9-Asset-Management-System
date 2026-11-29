# White-box testing: Mutation Testing
# Tool: mutmut (mutants), unittest (tests)
# These tests kill the edit_asset mutants that survived the category partition, condition and loop tests.

import json
import tempfile
import unittest
from pathlib import Path

from src.storage import edit_asset


DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture",
        "value": 120.0, "status": "In use", "location": "Office"}
NEW_DESK = dict(DESK, name="Standing Desk")


class TestEditAssetMutation(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    # M1: kills break -> continue
    # Only the first asset with a matching ID is edited, the loop stops there
    def test_m1_break_stops_at_first_match(self):
        duplicate = dict(DESK, name="Old Desk")
        self.path.write_text(json.dumps({"assets": [DESK, duplicate]}), encoding="utf-8")
        self.assertIs(edit_asset(NEW_DESK, self.path), True)
        saved = json.loads(self.path.read_text(encoding="utf-8"))["assets"]
        self.assertEqual(saved, [NEW_DESK, duplicate])

    # M2: kills indent=4 -> indent=5
    # The file is written with 4-space indentation, the same as save_asset
    def test_m2_file_written_with_indent_4(self):
        self.path.write_text(json.dumps({"assets": [DESK]}), encoding="utf-8")
        self.assertIs(edit_asset(NEW_DESK, self.path), True)
        expected = json.dumps({"assets": [NEW_DESK]}, indent=4)
        self.assertEqual(self.path.read_text(encoding="utf-8"), expected)


if __name__ == "__main__":
    unittest.main()