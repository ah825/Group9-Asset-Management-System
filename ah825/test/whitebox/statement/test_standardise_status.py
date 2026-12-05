# White-box testing: Statement Testing
# Tool: unittest, coverage.py (statement coverage)
# Smallest set of tests that runs every statement in standardise_status at least once.
# Line numbers refer to src/asset_status.py. Lines 2 and 5 run when the module is imported.

import unittest

from src.asset_status import standardise_status


class TestStandardiseStatusStatement(unittest.TestCase):

    # S1: covers lines 7-8 (not text, returns False)
    def test_s1_not_text(self):
        self.assertIs(standardise_status(5), False)

    # S2: covers lines 11, 14-15 (blank text, returns False)
    def test_s2_blank(self):
        self.assertIs(standardise_status("   "), False)

    # S3: covers lines 18-20 (matching status returned)
    def test_s3_match(self):
        self.assertEqual(standardise_status("in use"), "In Use")

    # S4: covers line 23 (no status matches, returns False)
    def test_s4_no_match(self):
        self.assertIs(standardise_status("Lost"), False)


if __name__ == "__main__":
    unittest.main()