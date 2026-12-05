# Black-box testing: Random Testing (constrained input space)
# Tool: unittest + random (seeded so results can be repeated)
# The input space is constrained so most random inputs hit interesting behaviour:
# valid statuses with random capitals and whitespace, random unknown words,
# random whitespace-only text and random non-text values.

import random
import string
import unittest

from src.asset_status import VALID_STATUSES, standardise_status


WHITESPACE = [" ", "  ", "\t", "\n"]


def random_whitespace(rng):
    return "".join(rng.choices(WHITESPACE, k=rng.randint(0, 3)))


def messy_version(rng, status):
    # Random capitals on each letter, random whitespace between and around the letters
    letters = [char.upper() if rng.random() < 0.5 else char.lower() for char in status if char != " "]
    return random_whitespace(rng) + "".join(char + random_whitespace(rng) for char in letters)


def cleaned(text):
    return "".join(text.split()).lower()


class TestStandardiseStatusRandom(unittest.TestCase):

    # R1: a valid status with random capitals and whitespace -> its standard form
    def test_r1_random_valid_statuses(self):
        rng = random.Random(1)
        for i in range(200):
            with self.subTest(iteration=i):
                status = rng.choice(VALID_STATUSES)
                self.assertEqual(standardise_status(messy_version(rng, status)), status)

    # R2: random words that are not a valid status -> False
    def test_r2_random_unknown_words(self):
        rng = random.Random(2)
        valid = [cleaned(status) for status in VALID_STATUSES]
        for i in range(200):
            with self.subTest(iteration=i):
                word = "".join(rng.choices(string.ascii_letters + " ", k=rng.randint(1, 15)))
                if cleaned(word) in valid or cleaned(word) == "":
                    word = "x" + word
                self.assertIs(standardise_status(word), False)

    # R3: random whitespace-only text (including empty) -> False
    def test_r3_random_whitespace(self):
        rng = random.Random(3)
        for i in range(200):
            with self.subTest(iteration=i):
                text = "".join(rng.choices(WHITESPACE, k=rng.randint(0, 10)))
                self.assertIs(standardise_status(text), False)

    # R4: random values that are not text -> False
    def test_r4_random_non_text(self):
        rng = random.Random(4)
        makers = [
            lambda: rng.randint(-1000, 1000),
            lambda: rng.uniform(-1000, 1000),
            lambda: None,
            lambda: rng.choice([True, False]),
            lambda: [rng.choice(VALID_STATUSES)],
            lambda: {"status": rng.choice(VALID_STATUSES)},
            lambda: rng.choice(VALID_STATUSES).encode(),
        ]
        for i in range(200):
            with self.subTest(iteration=i):
                self.assertIs(standardise_status(rng.choice(makers)()), False)


if __name__ == "__main__":
    unittest.main()