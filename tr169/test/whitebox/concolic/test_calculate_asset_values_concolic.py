import unittest
from tr169.test.blackbox.category_partition import (
    test_calculate_asset_values_blackbox as bb
)


class TestCalculateAssetValuesConcolic(unittest.TestCase):

    #TC1, initial successful execution path
    test_valid = bb.TestCalculateAssetValuesBlackbox.test_single_positive_integer

    #TC2, negate list type condition
    test_invalid_input = bb.TestCalculateAssetValuesBlackbox.test_invalid_input_type

    #TC3, negate non-empty list condition
    test_empty = bb.TestCalculateAssetValuesBlackbox.test_empty_list

    #TC4, negate dictionary condition
    test_invalid_asset = bb.TestCalculateAssetValuesBlackbox.test_not_a_dictionary

    #TC5, negate required value key condition
    test_missing_value = bb.TestCalculateAssetValuesBlackbox.test_missing_value_field

    #TC6, negate numeric type condition
    test_invalid_type = bb.TestCalculateAssetValuesBlackbox.test_invalid_value_type

    #TC7, negate finite value condition
    test_non_finite = bb.TestCalculateAssetValuesBlackbox.test_infinite_value

    #TC8, negate non-negative value condition
    test_negative = bb.TestCalculateAssetValuesBlackbox.test_negative_value