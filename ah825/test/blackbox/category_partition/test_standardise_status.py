# Black-box testing: Category Partition (spec: standardise_status.txt)
# Tool: unittest

import unittest

from src.asset_status import standardise_status


class TestStandardiseStatusCategoryPartition(unittest.TestCase):

    # TC1, Status: Available, Format: Exact standard form
    def test_available_exact(self):
        self.assertEqual(standardise_status("Available"), "Available")

    # TC2, Status: In Use, Format: All lowercase
    def test_in_use_lowercase(self):
        self.assertEqual(standardise_status("in use"), "In Use")

    # TC3, Status: In Repair, Format: All uppercase
    def test_in_repair_uppercase(self):
        self.assertEqual(standardise_status("IN REPAIR"), "In Repair")

    # TC4, Status: Retired, Format: Spaces before and after
    def test_retired_spaces_around(self):
        self.assertEqual(standardise_status("  Retired  "), "Retired")

    # TC5, Status: In Use, Format: No spaces
    def test_in_use_no_spaces(self):
        self.assertEqual(standardise_status("inuse"), "In Use")

    # TC6, Status: In Repair, Format: Extra spaces inside [single]
    def test_in_repair_extra_spaces(self):
        self.assertEqual(standardise_status("in    repair"), "In Repair")

    # TC7, Status: Available, Format: Tabs or newlines [single]
    def test_available_tabs_newlines(self):
        self.assertEqual(standardise_status("\tavailable\n"), "Available")

    # TC8, Text Content: Unknown word [error]
    def test_unknown_word(self):
        self.assertIs(standardise_status("Lost"), False)

    # TC9, Text Content: Part of a status [error]
    def test_part_of_status(self):
        self.assertIs(standardise_status("retire"), False)

    # TC10, Text Content: Empty string [error]
    def test_empty_string(self):
        self.assertIs(standardise_status(""), False)

    # TC11, Text Content: Whitespace only [error]
    def test_whitespace_only(self):
        self.assertIs(standardise_status("   "), False)

    # TC12, Input Type: None [error]
    def test_none(self):
        self.assertIs(standardise_status(None), False)

    # TC13, Input Type: Number [error]
    def test_number(self):
        self.assertIs(standardise_status(5), False)

    # TC14, Input Type: Boolean [error]
    def test_boolean(self):
        self.assertIs(standardise_status(True), False)

    # TC15, Input Type: List [error]
    def test_list(self):
        self.assertIs(standardise_status(["In Use"]), False)


if __name__ == "__main__":
    unittest.main()