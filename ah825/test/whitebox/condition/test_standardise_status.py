# White-box testing: Condition Testing
# Tool: unittest
# Each condition in standardise_status is made True and False at least once.
# C1: not isinstance(status, str)      (line 7)
# C2: cleaned == ''                      (line 14)
# C3: for loop has another status        (line 18)
# C4: cleaned valid status == cleaned    (line 19)

import unittest

from src.asset_status import standardise_status


class TestStandardiseStatusCondition(unittest.TestCase):

    # C1 -> True (not text)
    def test_c1_not_text_true(self):
        self.assertIs(standardise_status(5), False)

    # C1 -> False (text), C2 -> False, C3 -> True, C4 -> True on the first status
    def test_c1_text_false(self):
        self.assertEqual(standardise_status("Available"), "Available")

    # C2 -> True (empty string)
    def test_c2_empty_true(self):
        self.assertIs(standardise_status(""), False)

    # C2 -> True (whitespace only becomes empty once cleaned)
    def test_c2_whitespace_true(self):
        self.assertIs(standardise_status(" \t \n"), False)

    # C2 -> False (text left after cleaning)
    def test_c2_text_left_false(self):
        self.assertEqual(standardise_status(" RETIRED "), "Retired")

    # C4 -> False then True (first status does not match, second does)
    def test_c4_false_then_true(self):
        self.assertEqual(standardise_status("in use"), "In Use")

    # C4 -> always False, C3 -> False (loop runs out of statuses)
    def test_c3_false_no_more_statuses(self):
        self.assertIs(standardise_status("Lost"), False)


if __name__ == "__main__":
    unittest.main()