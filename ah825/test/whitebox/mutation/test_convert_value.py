# White-box testing: Mutation Testing
# Tool: unittest (tests), Pynguin MUTATION_ANALYSIS (Lab 9 command, results in evidence/convert_value)
# Each test kills one mutant: a small change to currency.py, named in the comment above the test.
# Operators (Lecture 9): ROR = relational operator replacement, COR = conditional operator replacement,
# AOR = arithmetic operator replacement, SVR = scalar value replacement.
# Expected result: every test passes on the real code and fails on its mutant. Actual result: all passed.

import math
import unittest

from src.currency import convert_value


class TestConvertValueMutation(unittest.TestCase):

    # M1: kills SVR on the USD rate (1.27 -> any other number) on line 4
    def test_m1_usd_rate(self):
        self.assertEqual(convert_value(100, "USD"), 127.0)

    # M2: kills SVR on the EUR rate (1.17 -> any other number) on line 4
    def test_m2_eur_rate(self):
        self.assertEqual(convert_value(100, "EUR"), 117.0)

    # M3: kills SVR on the JPY rate (190.0 -> any other number) on line 4
    def test_m3_jpy_rate(self):
        self.assertEqual(convert_value(100, "JPY"), 19000.0)

    # M4: kills "type(value) not in (int, float)" -> "type(value) in (int, float)" on line 9
    def test_m4_number_accepted(self):
        self.assertEqual(convert_value(10, "USD"), 12.7)

    # M5: kills "type(value) not in (int, float)" -> "not isinstance(value, (int, float))" on line 9
    # (isinstance would let True through, because True counts as an int)
    def test_m5_bool_rejected(self):
        self.assertIs(convert_value(True, "USD"), False)

    # M6: kills COR "or" -> "and" on line 13 (a negative value would then be converted)
    def test_m6_negative_rejected(self):
        self.assertIs(convert_value(-1, "USD"), False)

    # M7: kills ROR "value < 0" -> "value <= 0" on line 13 (zero would be rejected)
    # assertIsNot is needed because False == 0.0 in Python, so assertEqual alone would pass on the mutant
    def test_m7_zero_allowed(self):
        result = convert_value(0, "USD")
        self.assertIsNot(result, False)
        self.assertEqual(result, 0.0)

    # M8: kills "not math.isfinite(value)" -> "math.isfinite(value)" on line 13 (normal values rejected)
    def test_m8_finite_value_accepted(self):
        self.assertEqual(convert_value(20, "EUR"), 23.4)

    # M9: kills "return False" -> "return None" on line 14
    def test_m9_infinity_returns_false(self):
        self.assertIs(convert_value(math.inf, "USD"), False)

    # M10: kills "not isinstance(currency, str)" -> "isinstance(currency, str)" on line 17
    def test_m10_text_currency_accepted(self):
        self.assertEqual(convert_value(10, "JPY"), 1900.0)

    # M11: kills "return False" -> "return None" on line 18
    def test_m11_currency_not_text_returns_false(self):
        self.assertIs(convert_value(10, None), False)

    # M12: kills ".upper()" -> ".lower()" on line 21 (capital codes would no longer match)
    def test_m12_capitals_match(self):
        self.assertEqual(convert_value(10, "EUR"), 11.7)

    # M13: kills "''.join(currency.split())" -> "currency" on line 21 (spaces would no longer be removed)
    def test_m13_spaces_removed(self):
        self.assertEqual(convert_value(10, " u s d "), 12.7)

    # M14: kills ROR "currency_code == code" -> "currency_code != code" on line 25
    def test_m14_only_matching_rate_used(self):
        self.assertEqual(convert_value(10, "jpy"), 1900.0)

    # M15: kills AOR "value * rate" -> "value / rate" on line 26
    def test_m15_multiplies_by_rate(self):
        self.assertEqual(convert_value(254, "USD"), 322.58)

    # M16: kills SVR "round(..., 2)" -> "round(..., 1)" on line 26
    def test_m16_two_decimal_places(self):
        self.assertEqual(convert_value(19.99, "EUR"), 23.39)

    # M17: kills removing "round(...)" on line 26 (more than 2 decimal places)
    def test_m17_rounded(self):
        self.assertEqual(convert_value(1.11, "EUR"), 1.3)

    # M18: kills "return False" -> "return None" on line 29
    def test_m18_unknown_currency_returns_false(self):
        self.assertIs(convert_value(10, "GBP"), False)


if __name__ == "__main__":
    unittest.main()