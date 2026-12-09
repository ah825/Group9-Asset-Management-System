# White-box testing: Concolic Testing
# Tool: unittest
# Start from one concrete input, record its path condition (PC), then negate one
# condition at a time (last first) and pick a new input that satisfies the new PC.
# Symbols: v = value, c = currency, k = c with all whitespace removed and in capitals
# Expected result is given by each test's assert. Actual result: all tests passed.

import math
import unittest

from src.currency import convert_value


class TestConvertValueConcolic(unittest.TestCase):

    # Run 1 (initial concrete input): v = 50, c = " eur "
    # PC: num(v) ∧ finite(v) ∧ v ≥ 0 ∧ str(c) ∧ k ≠ "USD" ∧ k = "EUR" -> 58.5
    def test_run1_initial_eur(self):
        self.assertEqual(convert_value(50, " eur "), 58.5)

    # Run 2: negate k = "EUR"
    # PC: num(v) ∧ finite(v) ∧ v ≥ 0 ∧ str(c) ∧ k ≠ "USD" ∧ k ≠ "EUR" ∧ k = "JPY" -> c = "jpy" -> 9500.0
    def test_run2_jpy(self):
        self.assertEqual(convert_value(50, "jpy"), 9500.0)

    # Run 3: negate k = "JPY"
    # PC: ... ∧ k ≠ "JPY" (loop ends) -> c = "CAD" -> False
    def test_run3_unknown_currency(self):
        self.assertIs(convert_value(50, "CAD"), False)

    # Run 4: negate k ≠ "USD"
    # PC: num(v) ∧ finite(v) ∧ v ≥ 0 ∧ str(c) ∧ k = "USD" -> c = "USD" -> 63.5
    def test_run4_usd(self):
        self.assertEqual(convert_value(50, "USD"), 63.5)

    # Run 5: negate str(c)
    # PC: num(v) ∧ finite(v) ∧ v ≥ 0 ∧ ¬str(c) -> c = None -> False
    def test_run5_currency_not_text(self):
        self.assertIs(convert_value(50, None), False)

    # Run 6: negate v ≥ 0
    # PC: num(v) ∧ finite(v) ∧ v < 0 -> v = -50 -> False
    def test_run6_negative(self):
        self.assertIs(convert_value(-50, "EUR"), False)

    # Run 7: negate finite(v)
    # PC: num(v) ∧ ¬finite(v) -> v = infinity -> False
    def test_run7_infinity(self):
        self.assertIs(convert_value(math.inf, "EUR"), False)

    # Run 8: negate num(v)
    # PC: ¬num(v) -> v = "50" -> False
    def test_run8_value_not_number(self):
        self.assertIs(convert_value("50", "EUR"), False)


if __name__ == "__main__":
    unittest.main()