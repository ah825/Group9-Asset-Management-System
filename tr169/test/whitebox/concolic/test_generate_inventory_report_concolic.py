import unittest
from tr169.test.blackbox.category_partition import (
    test_generate_inventory_report_blackbox as bb
)


class TestGenerateInventoryReportConcolic(unittest.TestCase):

    #TC1, initial valid concrete execution
    test_single_asset = (
        bb.TestGenerateInventoryReportBlackbox.test_single_asset
    )

    #TC2, negate valid list constraint
    test_invalid_input_type = (
        bb.TestGenerateInventoryReportBlackbox.test_invalid_input_type
    )

    #TC3, explore empty inventory
    test_empty_list = (
        bb.TestGenerateInventoryReportBlackbox.test_empty_list
    )

    #TC4, negate dictionary constraint
    test_not_a_dictionary = (
        bb.TestGenerateInventoryReportBlackbox.test_not_a_dictionary
    )

    #TC5, negate category key constraint
    test_missing_category_field = (
        bb.TestGenerateInventoryReportBlackbox.test_missing_category_field
    )

    #TC6, negate category type constraint
    test_invalid_category_type = (
        bb.TestGenerateInventoryReportBlackbox.test_invalid_category_type
    )

    #TC7, negate non-empty category constraint
    test_empty_category = (
        bb.TestGenerateInventoryReportBlackbox.test_empty_category
    )

    #TC8, explore repeated category branch
    test_multiple_assets_single_category = (
        bb.TestGenerateInventoryReportBlackbox.test_multiple_assets_single_category
    )