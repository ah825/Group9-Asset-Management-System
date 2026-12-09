# White-box testing: Loop Testing (simple loop with return)
# Tool: unittest
# Tests "for currency_code, rate in EXCHANGE_RATES" (line 24). The list has n = 3 rates.
# The loop returns at the matching currency, so the number of passes is set by which one matches:
# USD = 1 pass, EUR = 2, JPY = 3.
# 0 passes uses an empty list (EXCHANGE_RATES patched).
# m < n and n - 1 are both 2 passes here, because n is only 3.
# n + 1 passes cannot happen: the loop can only run over the 3 rates in the list,
# L5 shows that after n passes with no match the loop ends and returns False.
# Expected result is given by each test's assert. Actual result: all tests passed.

import unittest
from unittest.mock import patch

from src.currency import convert_value


class TestConvertValueLoop(unittest.TestCase):

    # L1: Skip the loop entirely (0 passes)
    def test_l1_zero_passes(self):
        with patch("src.currency.EXCHANGE_RATES", []):
            self.assertIs(convert_value(100, "USD"), False)

    # L2: One pass through the loop (matches USD)
    def test_l2_one_pass(self):
        self.assertEqual(convert_value(100, "usd"), 127.0)

    # L3: Two passes, also m < n and n - 1 (matches EUR)
    def test_l3_two_passes(self):
        self.assertEqual(convert_value(100, "eur"), 117.0)

    # L4: n passes (3 passes, matches JPY)
    def test_l4_n_passes(self):
        self.assertEqual(convert_value(100, "jpy"), 19000.0)

    # L5: n passes with no match -> loop ends, returns False
    def test_l5_n_passes_no_match(self):
        self.assertIs(convert_value(100, "CHF"), False)

    # L6: loop never reached, value is negative (returns before line 24)
    def test_l6_not_reached_negative_value(self):
        self.assertIs(convert_value(-3, "USD"), False)

    # L7: loop never reached, value is not a number (returns before line 24)
    def test_l7_not_reached_value_not_number(self):
        self.assertIs(convert_value("100", "USD"), False)

    # L8: loop never reached, currency is not text (returns before line 24)
    def test_l8_not_reached_bad_currency(self):
        self.assertIs(convert_value(100, ["USD"]), False)


if __name__ == "__main__":
    unittest.main()