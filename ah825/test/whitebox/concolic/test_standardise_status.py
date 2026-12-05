# White-box testing: Concolic Testing
# Tool: unittest
# Start from one concrete input, record its path condition (PC), then negate one
# condition at a time (last first) and pick a new input that satisfies the new PC.
# Symbols: s = status, c = s with all whitespace removed and in lowercase

import unittest

from src.asset_status import standardise_status


class TestStandardiseStatusConcolic(unittest.TestCase):

    # Run 1 (initial concrete input): s = " in use "
    # PC: str(s) ∧ c ≠ '' ∧ c ≠ "available" ∧ c = "inuse" -> "In Use"
    def test_run1_initial_in_use(self):
        self.assertEqual(standardise_status(" in use "), "In Use")

    # Run 2: negate c = "inuse"
    # PC: str(s) ∧ c ≠ '' ∧ c ≠ "available" ∧ c ≠ "inuse" ∧ c = "inrepair" -> s = "IN REPAIR"
    def test_run2_in_repair(self):
        self.assertEqual(standardise_status("IN REPAIR"), "In Repair")

    # Run 3: negate c = "inrepair"
    # PC: ... ∧ c ≠ "inrepair" ∧ c = "retired" -> s = "retired"
    def test_run3_retired(self):
        self.assertEqual(standardise_status("retired"), "Retired")

    # Run 4: negate c = "retired"
    # PC: ... ∧ c ≠ "retired" (loop ends) -> s = "lost" -> False
    def test_run4_no_match(self):
        self.assertIs(standardise_status("lost"), False)

    # Run 5: negate c ≠ "available"
    # PC: str(s) ∧ c ≠ '' ∧ c = "available" -> s = "Available"
    def test_run5_available(self):
        self.assertEqual(standardise_status("Available"), "Available")

    # Run 6: negate c ≠ ''
    # PC: str(s) ∧ c = '' -> s = "   " -> False
    def test_run6_blank(self):
        self.assertIs(standardise_status("   "), False)

    # Run 7: negate str(s)
    # PC: ¬str(s) -> s = 42 -> False
    def test_run7_not_text(self):
        self.assertIs(standardise_status(42), False)


if __name__ == "__main__":
    unittest.main()