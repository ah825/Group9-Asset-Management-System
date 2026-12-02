# White-box testing: Symbolic Execution
# Tool: unittest
# One test per path in the symbolic tree. Each comment gives the path condition (PC).
# Symbols: a = edited asset, p = file_path, D = data in file, A = D["assets"], x = A[0]
# Loop unrolled to at most 1 pass.

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.edit_asset import edit_asset


DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture",
        "value": 120.0, "status": "In use", "location": "Office"}
LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
NEW_DESK = dict(DESK, name="Standing Desk")


class TestEditAssetSymbolic(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    def read_assets(self):
        return json.loads(self.path.read_text(encoding="utf-8"))["assets"]

    # P1: ¬valid(a) -> False
    def test_p1_invalid_asset(self):
        self.write_json({"assets": [DESK]})
        self.assertIs(edit_asset(dict(DESK, value=-1), self.path), False)

    # P2: valid(a) ∧ ¬opens(p) -> False
    def test_p2_file_missing(self):
        self.assertIs(edit_asset(NEW_DESK, Path(self.temp.name) / "missing.json"), False)

    # P3: valid(a) ∧ opens(p) ∧ ¬json(D) -> False
    def test_p3_invalid_json(self):
        self.path.write_text("{invalid json}", encoding="utf-8")
        self.assertIs(edit_asset(NEW_DESK, self.path), False)

    # P4: ... ∧ json(D) ∧ ¬dict(D) -> False
    def test_p4_data_not_dict(self):
        self.write_json([DESK])
        self.assertIs(edit_asset(NEW_DESK, self.path), False)

    # P5: ... ∧ dict(D) ∧ ¬iterable(A) -> False
    def test_p5_assets_not_list(self):
        self.write_json({"assets": 5})
        self.assertIs(edit_asset(NEW_DESK, self.path), False)

    # P6: ... ∧ iterable(A) ∧ len(A) = 0 -> not found -> False
    def test_p6_no_assets(self):
        self.write_json({"assets": []})
        self.assertIs(edit_asset(NEW_DESK, self.path), False)

    # P7: ... ∧ len(A) = 1 ∧ ¬dict(x) -> False
    def test_p7_record_not_dict(self):
        self.write_json({"assets": ["junk"]})
        self.assertIs(edit_asset(NEW_DESK, self.path), False)

    # P8: ... ∧ dict(x) ∧ "asset_id" ∉ x -> False
    def test_p8_record_no_asset_id(self):
        self.write_json({"assets": [{"name": "Chair"}]})
        self.assertIs(edit_asset(NEW_DESK, self.path), False)

    # P9: ... ∧ "asset_id" ∈ x ∧ x.id ≠ a.id -> not found -> False
    def test_p9_id_not_found(self):
        self.write_json({"assets": [LAPTOP]})
        self.assertIs(edit_asset(NEW_DESK, self.path), False)
        self.assertEqual(self.read_assets(), [LAPTOP])

    # P10: ... ∧ x.id = a.id ∧ ¬temp_created -> False (temp_path stays None)
    def test_p10_temp_file_not_created(self):
        self.write_json({"assets": [DESK]})
        with patch("src.edit_asset.tempfile.NamedTemporaryFile", side_effect=OSError):
            self.assertIs(edit_asset(NEW_DESK, self.path), False)
        self.assertEqual(self.read_assets(), [DESK])

    # P11: ... ∧ x.id = a.id ∧ temp_created ∧ ¬written -> False (temp file removed)
    def test_p11_write_fails(self):
        self.write_json({"assets": [DESK]})
        with patch("src.edit_asset.os.replace", side_effect=OSError):
            self.assertIs(edit_asset(NEW_DESK, self.path), False)
        self.assertEqual(self.read_assets(), [DESK])
        self.assertEqual(list(Path(self.temp.name).iterdir()), [self.path])

    # P12: ... ∧ x.id = a.id ∧ temp_created ∧ written ∧ cleanup ok -> True
    def test_p12_edit_saved(self):
        self.write_json({"assets": [DESK]})
        self.assertIs(edit_asset(NEW_DESK, self.path), True)
        self.assertEqual(self.read_assets(), [NEW_DESK])

    # P13: ... ∧ x.id = a.id ∧ temp_created ∧ written ∧ ¬cleanup ok -> True
    def test_p13_cleanup_fails(self):
        self.write_json({"assets": [DESK]})
        with patch("src.edit_asset.Path.unlink", side_effect=OSError):
            self.assertIs(edit_asset(NEW_DESK, self.path), True)
        self.assertEqual(self.read_assets(), [NEW_DESK])

    # P14: valid(a) ∧ p = None ∧ (rest as P12) -> True (default path, PROJECT_ROOT patched)
    def test_p14_default_path(self):
        data_folder = Path(self.temp.name) / "data"
        data_folder.mkdir()
        default_file = data_folder / "assets.json"
        default_file.write_text(json.dumps({"assets": [DESK]}), encoding="utf-8")
        with patch("src.edit_asset.PROJECT_ROOT", Path(self.temp.name)):
            self.assertIs(edit_asset(NEW_DESK), True)
        self.assertEqual(json.loads(default_file.read_text())["assets"], [NEW_DESK])


if __name__ == "__main__":
    unittest.main()