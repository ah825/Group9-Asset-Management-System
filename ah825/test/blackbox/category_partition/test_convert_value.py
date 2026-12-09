# Black-box testing: Category Partition (spec: convert_value.txt)
# Tool: unittest
# Expected result is given by each test's assert. Actual result: all tests passed.

import unittest

from src.currency import convert_value


class TestConvertValueCategoryPartition(unittest.TestCase):

    # TC1, Value Type: Integer, Value Size: Normal, Currency Code: USD, Format: Capitals
    def test_integer_usd(self):
        self.assertEqual(convert_value(100, "USD"), 127.0)

    # TC2, Value Type: Float, Currency Code: EUR, Format: Lowercase
    def test_float_eur_lowercase(self):
        self.assertEqual(convert_value(19.99, "eur"), 23.39)

    # TC3, Currency Code: JPY, Format: Spaces around
    def test_jpy_spaces_around(self):
        self.assertEqual(convert_value(10, " JPY "), 1900.0)

    # TC4, Value Size: Zero (lowest allowed)
    # assertIsNot is needed because False == 0.0 in Python
    def test_zero(self):
        result = convert_value(0, "USD")
        self.assertIsNot(result, False)
        self.assertEqual(result, 0.0)

    # TC5, Value Size: Smallest positive amount (0.01)
    def test_smallest_positive(self):
        self.assertEqual(convert_value(0.01, "USD"), 0.01)

    # TC6, Value Size: Very large amount [single]
    def test_very_large(self):
        self.assertEqual(convert_value(1000000, "EUR"), 1170000.0)

    # TC7, Currency Format: Spaces inside [single]
    def test_spaces_inside(self):
        self.assertEqual(convert_value(50, "u s d"), 63.5)

    # TC8, Value Size: Negative (-0.01) [error]
    def test_negative(self):
        self.assertIs(convert_value(-0.01, "USD"), False)

    # TC9, Value Size: Infinity [error]
    def test_infinity(self):
        self.assertIs(convert_value(float("inf"), "USD"), False)

    # TC10, Value Size: Not a number (NaN) [error]
    def test_nan(self):
        self.assertIs(convert_value(float("nan"), "USD"), False)

    # TC11, Value Type: Boolean [error]
    def test_boolean_value(self):
        self.assertIs(convert_value(True, "USD"), False)

    # TC12, Value Type: Text [error]
    def test_text_value(self):
        self.assertIs(convert_value("100", "USD"), False)

    # TC13, Value Type: None [error]
    def test_none_value(self):
        self.assertIs(convert_value(None, "USD"), False)

    # TC14, Currency Code: Unknown code [error]
    def test_unknown_currency(self):
        self.assertIs(convert_value(100, "GBP"), False)

    # TC15, Currency Code: Empty [error]
    def test_empty_currency(self):
        self.assertIs(convert_value(100, ""), False)

    # TC16, Currency Type: Not text [error]
    def test_currency_not_text(self):
        self.assertIs(convert_value(100, 5), False)


if __name__ == "__main__":
    unittest.main()