import unittest

from tr169.test.blackbox.category_partition import test_add_asset_blackbox as asset_tests


class TestValidateAssetCondition(unittest.TestCase):

    #C1 required fields missing, true
    test_missing_fields = asset_tests.test_add_asset_blackbox.test_missing_required_fields

    #C2 not isinstance(asset,dict), true
    test_invalid_input = asset_tests.test_add_asset_blackbox.test_not_a_dictionary

    #C3 ID not int, false
    test_invalid_id = asset_tests.test_add_asset_blackbox.test_zero_or_negative_asset_id

    #C4, ID not int, true
    test_invalid_id_type = asset_tests.test_add_asset_blackbox.test_invalid_asset_id_type

    #C5, value has invalid type, false
    test_negative_value = asset_tests.test_add_asset_blackbox.test_negative_asset_value

    #C6, value has invalid type, true
    test_invalid_value_type = asset_tests.test_add_asset_blackbox.test_invalid_asset_value_type

    #C7, value has invalid type, false
    test_non_finite_value = asset_tests.test_add_asset_blackbox.test_non_finite_asset_value

    #C8, text field is not a string, false
    test_empty_text = asset_tests.test_add_asset_blackbox.test_empty_text_fields

    #C9, text field is not a string, true
    test_invalid_text_type = asset_tests.test_add_asset_blackbox.test_invalid_text_field_type

    #C10, all 9 rejections evaluate to false
    test_valid_asset = asset_tests.test_add_asset_blackbox.test_valid_asset


#Tests passed 10/10
#Coverage 100%