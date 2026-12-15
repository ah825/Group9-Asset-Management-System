# White-box testing: Condition Testing
# Tool: unittest
# Each condition in convert_value is made True and False at least once.
# C1: type(value) not in (int, float)   (line 9)
# C2: not math.isfinite(value)           (line 13)
# C3: value < 0                          (line 13)
# C4: not isinstance(currency, str)      (line 17)
# C5: for loop has another rate          (line 24)
# C6: currency_code == code              (line 25)
# Expected result is given by each test's assert. Actual result: all tests passed.

import math
import unittest

from src.currency import convert_value


class TestConvertValueCondition(unittest.TestCase):

    # C1 -> True (value is text)
    def test_c1_text_true(self):
        self.assertIs(convert_value("100", "USD"), False)

    # C1 -> True (value is True, which is a bool, not an int)
    def test_c1_bool_true(self):
        self.assertIs(convert_value(True, "USD"), False)

    # C1 -> False, C2 -> False, C3 -> False, C4 -> False, C5 -> True, C6 -> True on the first rate
    def test_c1_to_c4_false_c6_true(self):
        self.assertEqual(convert_value(100, "USD"), 127.0)

    # C2 -> True (infinity)
    def test_c2_infinity_true(self):
        self.assertIs(convert_value(math.inf, "USD"), False)

    # C2 -> True (NaN)
    def test_c2_nan_true(self):
        self.assertIs(convert_value(math.nan, "USD"), False)

    # C3 -> True (negative)
    def test_c3_negative_true(self):
        self.assertIs(convert_value(-1, "USD"), False)

    # C3 -> False on the boundary (zero is allowed)
    # assertIsNot is needed because False == 0.0 in Python
    def test_c3_zero_false(self):
        result = convert_value(0, "EUR")
        self.assertIsNot(result, False)
        self.assertEqual(result, 0.0)

    # C4 -> True (currency is not text)
    def test_c4_not_text_true(self):
        self.assertIs(convert_value(100, 5), False)

    # C6 -> False, False, then True (third rate matches)
    def test_c6_false_then_true(self):
        self.assertEqual(convert_value(2, "JPY"), 380.0)

    # C6 -> always False, C5 -> False (loop runs out of rates)
    def test_c5_false_no_more_rates(self):
        self.assertIs(convert_value(100, "CAD"), False)


if __name__ == "__main__":
    unittest.main()