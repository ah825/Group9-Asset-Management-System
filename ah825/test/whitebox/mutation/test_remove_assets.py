# White-box testing: Mutation Testing
# Tool: mutmut (mutants), unittest (tests)
# These tests kill the remove_asset mutants that survived the category partition, condition and loop tests.

import json
import tempfile
import unittest
from pathlib import Path

from src.storage import remove_asset


LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture",
        "value": 120.0, "status": "In use", "location": "Office"}


class TestRemoveAssetMutation(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def read_text(self):
        return self.path.read_text(encoding="utf-8")

    # M1: kills assetId <= 0 -> assetId < 0
    # ID 0 is rejected even if a record with asset_id 0 is in the file
    def test_m1_zero_id_rejected_even_if_in_file(self):
        zero = dict(LAPTOP, asset_id=0)
        self.path.write_text(json.dumps({"assets": [zero, DESK]}), encoding="utf-8")
        before = self.read_text()
        self.assertIs(remove_asset(0, self.path), False)
        self.assertEqual(self.read_text(), before)

    # M2: kills break -> continue
    # Only the first asset with a matching ID is removed, the loop stops there
    def test_m2_break_stops_at_first_match(self):
        duplicate = dict(DESK, name="Old Desk")
        self.path.write_text(json.dumps({"assets": [DESK, LAPTOP, duplicate]}), encoding="utf-8")
        self.assertIs(remove_asset(2, self.path), True)
        self.assertEqual(json.loads(self.read_text())["assets"], [LAPTOP, duplicate])

    # M3: kills indent=4 -> indent=5
    # The file is written with 4-space indentation, the same as save_asset
    def test_m3_file_written_with_indent_4(self):
        self.path.write_text(json.dumps({"assets": [LAPTOP, DESK]}), encoding="utf-8")
        self.assertIs(remove_asset(1, self.path), True)
        self.assertEqual(self.read_text(), json.dumps({"assets": [DESK]}, indent=4))


if __name__ == "__main__":
    unittest.main()