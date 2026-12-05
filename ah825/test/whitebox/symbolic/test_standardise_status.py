# White-box testing: Symbolic Execution
# Tool: unittest
# One test per path in the symbolic tree. Each comment gives the path condition (PC).
# Symbols: s = status, c = s with all whitespace removed and in lowercase
# The loop always runs over the same 4 statuses, so it is unrolled fully.
#
# Symbolic tree:
# str(s)?
# ├── F: return False                                   (P1)
# └── T: c = ''?
#     ├── T: return False                               (P2)
#     └── F: c = "available"?
#         ├── T: return "Available"                     (P3)
#         └── F: c = "inuse"?
#             ├── T: return "In Use"                    (P4)
#             └── F: c = "inrepair"?
#                 ├── T: return "In Repair"             (P5)
#                 └── F: c = "retired"?
#                     ├── T: return "Retired"           (P6)
#                     └── F: return False               (P7)

import unittest

from src.asset_status import standardise_status


class TestStandardiseStatusSymbolic(unittest.TestCase):

    # P1: ¬str(s) -> False
    def test_p1_not_text(self):
        self.assertIs(standardise_status(None), False)

    # P2: str(s) ∧ c = '' -> False
    def test_p2_blank(self):
        self.assertIs(standardise_status(" "), False)

    # P3: str(s) ∧ c ≠ '' ∧ c = "available" -> "Available"
    def test_p3_available(self):
        self.assertEqual(standardise_status("AVAILABLE"), "Available")

    # P4: ... ∧ c ≠ "available" ∧ c = "inuse" -> "In Use"
    def test_p4_in_use(self):
        self.assertEqual(standardise_status("In use"), "In Use")

    # P5: ... ∧ c ≠ "inuse" ∧ c = "inrepair" -> "In Repair"
    def test_p5_in_repair(self):
        self.assertEqual(standardise_status("inrepair"), "In Repair")

    # P6: ... ∧ c ≠ "inrepair" ∧ c = "retired" -> "Retired"
    def test_p6_retired(self):
        self.assertEqual(standardise_status("Retired "), "Retired")

    # P7: ... ∧ c ≠ "retired" -> False
    def test_p7_no_match(self):
        self.assertIs(standardise_status("broken"), False)


if __name__ == "__main__":
    unittest.main()