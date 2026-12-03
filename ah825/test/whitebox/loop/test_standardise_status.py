# White-box testing: Loop Testing (simple loop with return)
# Tool: unittest
# Tests "for valid_status in VALID_STATUSES" (line 18). The list has n = 4 statuses.
# The loop returns at the matching status, so the number of passes is set by which status matches:
# Available = 1 pass, In Use = 2, In Repair = 3, Retired = 4.
# 0 passes uses an empty list (VALID_STATUSES patched).
# m < n and n - 1 are both 3 passes here, because n is only 4.
# n + 1 passes cannot happen: the loop can only run over the 4 statuses in the list,
# L6 shows that after n passes with no match the loop ends and returns False.

import unittest
from unittest.mock import patch

from src.asset_status import standardise_status


class TestStandardiseStatusLoop(unittest.TestCase):

    # L1: Skip the loop entirely (0 passes)
    def test_l1_zero_passes(self):
        with patch("src.asset_status.VALID_STATUSES", []):
            self.assertIs(standardise_status("Available"), False)

    # L2: One pass through the loop (matches Available)
    def test_l2_one_pass(self):
        self.assertEqual(standardise_status("available"), "Available")

    # L3: Two passes through the loop (matches In Use)
    def test_l3_two_passes(self):
        self.assertEqual(standardise_status("in use"), "In Use")

    # L4: m passes where m < n, also n - 1 passes (3 passes, matches In Repair)
    def test_l4_m_and_n_minus_one_passes(self):
        self.assertEqual(standardise_status("in repair"), "In Repair")

    # L5: n passes (4 passes, matches Retired)
    def test_l5_n_passes(self):
        self.assertEqual(standardise_status("retired"), "Retired")

    # L6: n passes with no match -> loop ends, returns False
    def test_l6_n_passes_no_match(self):
        self.assertIs(standardise_status("Lost"), False)

    # L7: loop never reached, input is not text (returns before line 18)
    def test_l7_not_reached_not_text(self):
        self.assertIs(standardise_status(7), False)

    # L8: loop never reached, input is blank (returns before line 18)
    def test_l8_not_reached_blank(self):
        self.assertIs(standardise_status("  "), False)


if __name__ == "__main__":
    unittest.main()