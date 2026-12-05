# White-box testing: Mutation Testing
# Tool: unittest (tests), Pynguin MUTATION_ANALYSIS (Lab 9 command, results in evidence/standardise_status)
# Each test kills one mutant: a small change to standardise_status, named in the comment above the test.
# Operators (Lecture 9): ROR = relational operator replacement, SVR = scalar value replacement.
# Expected result: every test passes on the real code and fails on its mutant. Actual result: all passed.
# Equivalent mutant (cannot be killed): SVR cleaned == '' -> cleaned == 'XXXX' on line 14.
# A blank status then skips the early return, but '' never matches a status, so False is still returned.

import unittest

from src.asset_status import standardise_status


class TestStandardiseStatusMutation(unittest.TestCase):

    # M1: kills "not isinstance(status, str)" -> "isinstance(status, str)" (valid text would be rejected)
    def test_m1_text_accepted(self):
        self.assertEqual(standardise_status("Available"), "Available")

    # M2: kills "return False" -> "return None" on line 8
    def test_m2_not_text_returns_false(self):
        self.assertIs(standardise_status(5), False)

    # M3: kills "''.join(status.split())" -> "status" on line 11 (spaces would no longer be removed)
    def test_m3_spaces_removed(self):
        self.assertEqual(standardise_status(" in  use "), "In Use")

    # M4: kills removing ".lower()" from the input on line 11
    def test_m4_capitals_ignored(self):
        self.assertEqual(standardise_status("RETIRED"), "Retired")

    # M5: kills ROR "cleaned == ''" -> "cleaned != ''" on line 14 (valid text would return False)
    def test_m5_text_not_treated_as_blank(self):
        self.assertEqual(standardise_status("In Repair"), "In Repair")

    # M6: kills "return False" -> "return None" on line 15
    def test_m6_blank_returns_false(self):
        self.assertIs(standardise_status("   "), False)

    # M7: kills removing ".lower()" from the valid status on line 19
    def test_m7_lowercase_input_matches(self):
        self.assertEqual(standardise_status("available"), "Available")

    # M8: kills ROR "==" -> "!=" on line 19 (the first non-matching status would be returned)
    def test_m8_only_matching_status_returned(self):
        self.assertEqual(standardise_status("retired"), "Retired")

    # M9: kills "return valid_status" -> "return status" on line 20 (the raw input would be returned)
    def test_m9_standard_form_returned(self):
        self.assertEqual(standardise_status("in use"), "In Use")

    # M10: kills SVR "In Use" -> "In use" in VALID_STATUSES on line 2 (exact standard spelling)
    def test_m10_exact_standard_spelling(self):
        self.assertEqual(standardise_status("INUSE"), "In Use")

    # M11: kills "return False" -> "return None" on line 23
    def test_m11_unknown_returns_false(self):
        self.assertIs(standardise_status("Lost"), False)


if __name__ == "__main__":
    unittest.main()