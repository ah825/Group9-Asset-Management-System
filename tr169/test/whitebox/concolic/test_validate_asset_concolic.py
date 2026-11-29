import unittest

from tr169.test.blackbox.category_partition import (
    test_add_asset_blackbox as storage
)


class TestValidateAssetConcolic(unittest.TestCase):

    #CT11 initial valid concrete execution
    test_initial_execution = storage.test_add_asset_blackbox.test_valid_asset

    #CT12 negate non-empty text condition
    test_invalid_text = storage.test_add_asset_blackbox.test_empty_text_fields

    #CT13 negate value >= 0
    test_invalid_value = storage.test_add_asset_blackbox.test_negative_asset_value

    #CT14 negate ID > 0
    test_invalid_id = storage.test_add_asset_blackbox.test_zero_or_negative_asset_id

    #CT15 negate required fields condition
    test_missing_fields = storage.test_add_asset_blackbox.test_missing_required_fields

    #CT16 negate dictionary condition
    test_invalid_type = storage.test_add_asset_blackbox.test_not_a_dictionary