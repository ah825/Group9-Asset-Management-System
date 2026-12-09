# White-box testing: Statement Testing
# Tool: unittest, coverage.py (statement coverage)
# Smallest set of tests that runs every statement in convert_value at least once.
# Line numbers refer to src/currency.py. Lines 1, 4 and 7 run when the module is imported.
# Expected result is given by each test's assert. Actual result: all tests passed.

import unittest

from src.currency import convert_value


class TestConvertValueStatement(unittest.TestCase):

    # S1: covers lines 9-10 (value is not a number)
    def test_s1_value_not_number(self):
        self.assertIs(convert_value(None, "USD"), False)

    # S2: covers lines 13-14 (negative value)
    def test_s2_negative(self):
        self.assertIs(convert_value(-1, "USD"), False)

    # S3: covers lines 17-18 (currency is not text)
    def test_s3_currency_not_text(self):
        self.assertIs(convert_value(5, 7), False)

    # S4: covers lines 21, 24-26 (known currency converted)
    def test_s4_converted(self):
        self.assertEqual(convert_value(10, "usd"), 12.7)

    # S5: covers line 29 (unknown currency)
    def test_s5_unknown_currency(self):
        self.assertIs(convert_value(10, "GBP"), False)


if __name__ == "__main__":
    unittest.main()