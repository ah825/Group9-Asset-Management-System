# White-box testing: Symbolic Execution
# Tool: unittest
# One test per path in the symbolic tree. Each comment gives the path condition (PC).
# Symbols: v = value, c = currency, k = c with all whitespace removed and in capitals
# The loop always runs over the same 3 rates, so it is unrolled fully.
# Expected result is given by each test's assert. Actual result: all tests passed.
#
# Symbolic tree:
# num(v)?
# ├── F: return False                                         (P1)
# └── T: finite(v)?
#     ├── F: return False                                     (P2)
#     └── T: v < 0?
#         ├── T: return False                                 (P3)
#         └── F: str(c)?
#             ├── F: return False                             (P4)
#             └── T: k = "USD"?
#                 ├── T: return round(v * 1.27, 2)            (P5)
#                 └── F: k = "EUR"?
#                     ├── T: return round(v * 1.17, 2)        (P6)
#                     └── F: k = "JPY"?
#                         ├── T: return round(v * 190.0, 2)   (P7)
#                         └── F: return False                 (P8)

import math
import unittest

from src.currency import convert_value


class TestConvertValueSymbolic(unittest.TestCase):

    # P1: ¬num(v) -> False
    def test_p1_value_not_number(self):
        self.assertIs(convert_value([5], "USD"), False)

    # P2: num(v) ∧ ¬finite(v) -> False
    def test_p2_not_finite(self):
        self.assertIs(convert_value(math.nan, "USD"), False)

    # P3: num(v) ∧ finite(v) ∧ v < 0 -> False
    def test_p3_negative(self):
        self.assertIs(convert_value(-0.5, "USD"), False)

    # P4: num(v) ∧ finite(v) ∧ v ≥ 0 ∧ ¬str(c) -> False
    def test_p4_currency_not_text(self):
        self.assertIs(convert_value(5, 1.27), False)

    # P5: ... ∧ str(c) ∧ k = "USD" -> round(v * 1.27, 2)
    def test_p5_usd(self):
        self.assertEqual(convert_value(4, "Usd"), 5.08)

    # P6: ... ∧ k ≠ "USD" ∧ k = "EUR" -> round(v * 1.17, 2)
    def test_p6_eur(self):
        self.assertEqual(convert_value(4, "EUR "), 4.68)

    # P7: ... ∧ k ≠ "EUR" ∧ k = "JPY" -> round(v * 190.0, 2)
    def test_p7_jpy(self):
        self.assertEqual(convert_value(4, " jpy"), 760.0)

    # P8: ... ∧ k ≠ "JPY" -> False
    def test_p8_unknown_currency(self):
        self.assertIs(convert_value(4, "AUD"), False)


if __name__ == "__main__":
    unittest.main()