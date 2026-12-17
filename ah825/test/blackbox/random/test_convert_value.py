# Black-box testing: Random Testing (constrained input space)
# Tool: unittest + random (seeded so results can be repeated)
# The input space is constrained so most random inputs hit interesting behaviour:
# valid amounts with a known currency written with random capitals and spaces,
# random negative and special amounts, random non-number values and random unknown codes.
# Expected result is given by each test's assert. Actual result: all tests passed.

import math
import random
import string
import unittest

from src.currency import convert_value


# Rates from the user story, used to work out the expected answer
RATES = {"USD": 1.27, "EUR": 1.17, "JPY": 190.0}


def messy(rng, code):
    # Same code once spaces and capitals are ignored, but written differently each time
    result = rng.choice(["", " ", "  ", "\t"])
    for char in code:
        result += (char.lower() if rng.random() < 0.5 else char) + rng.choice(["", "", " "])
    return result + rng.choice(["", " ", "\n"])


def random_amount(rng):
    return rng.choice([rng.randint(0, 100000), round(rng.uniform(0, 100000), 2)])


class TestConvertValueRandom(unittest.TestCase):

    # R1: random valid amounts and known currencies (messy formatting) -> amount x rate, 2 decimal places
    def test_r1_random_valid_conversions(self):
        rng = random.Random(1)
        for i in range(200):
            with self.subTest(iteration=i):
                amount = random_amount(rng)
                code = rng.choice(list(RATES))
                self.assertEqual(convert_value(amount, messy(rng, code)), round(amount * RATES[code], 2))

    # R2: random negative amounts, infinity and NaN -> False
    def test_r2_random_bad_amounts(self):
        rng = random.Random(2)
        makers = [
            lambda: -rng.randint(1, 100000),
            lambda: -round(rng.uniform(0.01, 100000), 2),
            lambda: rng.choice([math.inf, -math.inf, math.nan]),
        ]
        for i in range(200):
            with self.subTest(iteration=i):
                self.assertIs(convert_value(rng.choice(makers)(), rng.choice(list(RATES))), False)

    # R3: random values that are not numbers -> False
    def test_r3_random_non_numbers(self):
        rng = random.Random(3)
        makers = [
            lambda: str(rng.randint(0, 1000)),
            lambda: None,
            lambda: rng.choice([True, False]),
            lambda: [rng.randint(0, 1000)],
            lambda: {"value": rng.randint(0, 1000)},
        ]
        for i in range(200):
            with self.subTest(iteration=i):
                self.assertIs(convert_value(rng.choice(makers)(), rng.choice(list(RATES))), False)

    # R4: random unknown currency codes, or currencies that are not text -> False
    def test_r4_random_bad_currencies(self):
        rng = random.Random(4)
        makers = [
            lambda: "".join(rng.choices(string.ascii_letters, k=rng.randint(0, 5))),
            lambda: rng.choice([None, 1, 1.27, True, ["USD"]]),
        ]
        for i in range(200):
            with self.subTest(iteration=i):
                currency = rng.choice(makers)()
                if isinstance(currency, str) and currency.upper() in RATES:
                    currency = "X" + currency
                self.assertIs(convert_value(random_amount(rng), currency), False)


if __name__ == "__main__":
    unittest.main()