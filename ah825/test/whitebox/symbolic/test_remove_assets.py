# White-box testing: Symbolic Execution
# Tool: unittest
# One test per path in the symbolic tree. Each comment gives the path condition (PC).
# Symbols: i = assetId, p = file_path, D = data in file, A = D["assets"], x = A[0]
# Loop unrolled to at most 1 pass.

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.remove_asset import remove_asset


LAPTOP = {"asset_id": 1, "name": "Dell Laptop", "category": "Electronics",
          "value": 750.0, "status": "Available", "location": "Office"}
DESK = {"asset_id": 2, "name": "Desk", "category": "Furniture",
        "value": 120.0, "status": "In use", "location": "Office"}


class TestRemoveAssetSymbolic(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, content):
        self.path.write_text(json.dumps(content), encoding="utf-8")

    def read_assets(self):
        return json.loads(self.path.read_text(encoding="utf-8"))["assets"]

    # P1: type(i) ≠ int -> False
    def test_p1_id_not_int(self):
        self.assertIs(remove_asset("1", self.path), False)

    # P2: type(i) = int ∧ i ≤ 0 -> False
    def test_p2_id_not_positive(self):
        self.assertIs(remove_asset(-3, self.path), False)

    # P3: valid(i) ∧ ¬opens(p) -> False
    def test_p3_file_missing(self):
        self.assertIs(remove_asset(1, Path(self.temp.name) / "missing.json"), False)

    # P4: ... ∧ opens(p) ∧ ¬json(D) -> False
    def test_p4_invalid_json(self):
        self.path.write_text("{invalid json}", encoding="utf-8")
        self.assertIs(remove_asset(1, self.path), False)

    # P5: ... ∧ json(D) ∧ ¬dict(D) -> False
    def test_p5_data_not_dict(self):
        self.write_json([LAPTOP])
        self.assertIs(remove_asset(1, self.path), False)

    # P6: ... ∧ dict(D) ∧ ¬iterable(A) -> False
    def test_p6_assets_not_list(self):
        self.write_json({"assets": 5})
        self.assertIs(remove_asset(1, self.path), False)

    # P7: ... ∧ iterable(A) ∧ len(A) = 0 -> not found -> False
    def test_p7_no_assets(self):
        self.write_json({"assets": []})
        self.assertIs(remove_asset(1, self.path), False)

    # P8: ... ∧ len(A) = 1 ∧ ¬dict(x) -> False
    def test_p8_record_not_dict(self):
        self.write_json({"assets": ["junk"]})
        self.assertIs(remove_asset(1, self.path), False)

    # P9: ... ∧ dict(x) ∧ "asset_id" ∉ x -> False
    def test_p9_record_no_asset_id(self):
        self.write_json({"assets": [{"name": "Chair"}]})
        self.assertIs(remove_asset(1, self.path), False)

    # P10: ... ∧ "asset_id" ∈ x ∧ x.id ≠ i -> not found -> False
    def test_p10_id_not_found(self):
        self.write_json({"assets": [DESK]})
        self.assertIs(remove_asset(1, self.path), False)
        self.assertEqual(self.read_assets(), [DESK])

    # P11: ... ∧ x.id = i ∧ ¬temp_created -> False (temp_path stays None)
    def test_p11_temp_file_not_created(self):
        self.write_json({"assets": [LAPTOP]})
        with patch("src.remove_asset.tempfile.NamedTemporaryFile", side_effect=OSError):
            self.assertIs(remove_asset(1, self.path), False)
        self.assertEqual(self.read_assets(), [LAPTOP])

    # P12: ... ∧ x.id = i ∧ temp_created ∧ ¬written -> False (temp file removed)
    def test_p12_write_fails(self):
        self.write_json({"assets": [LAPTOP]})
        with patch("src.remove_asset.os.replace", side_effect=OSError):
            self.assertIs(remove_asset(1, self.path), False)
        self.assertEqual(self.read_assets(), [LAPTOP])
        self.assertEqual(list(Path(self.temp.name).iterdir()), [self.path])

    # P13: ... ∧ x.id = i ∧ temp_created ∧ written ∧ cleanup ok -> True
    def test_p13_asset_removed(self):
        self.write_json({"assets": [LAPTOP]})
        self.assertIs(remove_asset(1, self.path), True)
        self.assertEqual(self.read_assets(), [])

    # P14: ... ∧ x.id = i ∧ temp_created ∧ written ∧ ¬cleanup ok -> True
    def test_p14_cleanup_fails(self):
        self.write_json({"assets": [LAPTOP]})
        with patch("src.remove_asset.Path.unlink", side_effect=OSError):
            self.assertIs(remove_asset(1, self.path), True)
        self.assertEqual(self.read_assets(), [])

    # P15: valid(i) ∧ p = None ∧ (rest as P13) -> True (default path, PROJECT_ROOT patched)
    def test_p15_default_path(self):
        data_folder = Path(self.temp.name) / "data"
        data_folder.mkdir()
        default_file = data_folder / "assets.json"
        default_file.write_text(json.dumps({"assets": [LAPTOP]}), encoding="utf-8")
        with patch("src.remove_asset.PROJECT_ROOT", Path(self.temp.name)):
            self.assertIs(remove_asset(1), True)
        self.assertEqual(json.loads(default_file.read_text())["assets"], [])


if __name__ == "__main__":
    unittest.main()