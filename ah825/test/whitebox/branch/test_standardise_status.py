# White-box testing: Branch Testing
# Tool: unittest, coverage.py (branch coverage)
# Smallest set of tests that takes every branch in standardise_status at least once.
# Line numbers refer to src/asset_status.py. T = True branch, F = False branch.

import unittest

from src.asset_status import standardise_status


class TestStandardiseStatusBranch(unittest.TestCase):

    # B1: line 7 T
    def test_b1_not_text(self):
        self.assertIs(standardise_status(None), False)

    # B2: line 7 F, line 14 T
    def test_b2_empty(self):
        self.assertIs(standardise_status(""), False)

    # B3: line 14 F, line 18 enter loop, line 19 F then T
    def test_b3_match_second_status(self):
        self.assertEqual(standardise_status("IN USE"), "In Use")

    # B4: line 19 F on every status, line 18 exit loop to line 23
    def test_b4_no_match(self):
        self.assertIs(standardise_status("Lost"), False)


if __name__ == "__main__":
    unittest.main()