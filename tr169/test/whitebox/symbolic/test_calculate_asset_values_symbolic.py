import unittest
from tr169.test.blackbox.category_partition import (
    test_calculate_asset_values_blackbox as bb
)


class TestCalculateAssetValuesSymbolic(unittest.TestCase):

    #TC1 invalid input type
    test_invalid_input = bb.TestCalculateAssetValuesBlackbox.test_invalid_input_type

    #TC2, empty list
    test_empty = bb.TestCalculateAssetValuesBlackbox.test_empty_list

    #TC3, invalid asset structure
    test_invalid_asset = bb.TestCalculateAssetValuesBlackbox.test_not_a_dictionary

    #TC4, missing value key
    test_missing_value = bb.TestCalculateAssetValuesBlackbox.test_missing_value_field

    #TC5, invalid numeric type
    test_invalid_type = bb.TestCalculateAssetValuesBlackbox.test_invalid_value_type

    #TC6, non-finite value
    test_non_finite = bb.TestCalculateAssetValuesBlackbox.test_infinite_value

    #TC7, negative value
    test_negative = bb.TestCalculateAssetValuesBlackbox.test_negative_value

    #TC8, successful calculation
    test_valid = bb.TestCalculateAssetValuesBlackbox.test_multiple_positive_integers