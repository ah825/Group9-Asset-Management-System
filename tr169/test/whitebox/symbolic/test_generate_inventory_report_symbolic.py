import unittest
from tr169.test.blackbox.category_partition import (
    test_generate_inventory_report_blackbox as bb
)


class TestGenerateInventoryReportSymbolic(unittest.TestCase):

    #TC1, invalid input type
    test_invalid_input_type = (
        bb.TestGenerateInventoryReportBlackbox.test_invalid_input_type
    )

    #TC2, empty inventory
    test_empty_list = (
        bb.TestGenerateInventoryReportBlackbox.test_empty_list
    )

    #TC3, invalid asset structure
    test_not_a_dictionary = (
        bb.TestGenerateInventoryReportBlackbox.test_not_a_dictionary
    )

    #TC4, missing category
    test_missing_category_field = (
        bb.TestGenerateInventoryReportBlackbox.test_missing_category_field
    )

    #TC5, invalid category type
    test_invalid_category_type = (
        bb.TestGenerateInventoryReportBlackbox.test_invalid_category_type
    )

    #TC6, empty category
    test_empty_category = (
        bb.TestGenerateInventoryReportBlackbox.test_empty_category
    )

    #TC7, initialise category count
    test_single_asset = (
        bb.TestGenerateInventoryReportBlackbox.test_single_asset
    )

    #TC8, increment existing category count
    test_repeated_categories = (
        bb.TestGenerateInventoryReportBlackbox.test_repeated_categories
    )