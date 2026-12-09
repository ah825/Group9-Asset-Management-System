# White-box testing: Branch Testing
# Tool: unittest, coverage.py (branch coverage)
# Smallest set of tests that takes every branch in convert_value at least once.
# Line numbers refer to src/currency.py. T = True branch, F = False branch.
# Expected result is given by each test's assert. Actual result: all tests passed.

import unittest

from src.currency import convert_value


class TestConvertValueBranch(unittest.TestCase):

    # B1: line 9 T
    def test_b1_value_not_number(self):
        self.assertIs(convert_value("100", "USD"), False)

    # B2: line 9 F, line 13 T
    def test_b2_negative_value(self):
        self.assertIs(convert_value(-5, "USD"), False)

    # B3: line 13 F, line 17 T
    def test_b3_currency_not_text(self):
        self.assertIs(convert_value(10, None), False)

    # B4: line 17 F, line 24 enter loop, line 25 F then T
    def test_b4_match_second_rate(self):
        self.assertEqual(convert_value(10, "EUR"), 11.7)

    # B5: line 25 F on every rate, line 24 exit loop to line 29
    def test_b5_unknown_currency(self):
        self.assertIs(convert_value(10, "GBP"), False)


if __name__ == "__main__":
    unittest.main()