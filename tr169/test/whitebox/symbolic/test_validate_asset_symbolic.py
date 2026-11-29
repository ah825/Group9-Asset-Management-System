import unittest

from tr169.test.blackbox.category_partition import (
    test_add_asset_blackbox as storage
)


class TestValidateAssetSymbolic(unittest.TestCase):


    #SE13 Not D
    test_invalid_type = storage.test_add_asset_blackbox.test_not_a_dictionary

    #SE14 D and not R
    test_missing_fields = storage.test_add_asset_blackbox.test_missing_required_fields

    #SE15 D and R and not I
    test_invalid_id = storage.test_add_asset_blackbox.test_zero_or_negative_asset_id

    #SE16 D and R and I and not V
    test_invalid_value = storage.test_add_asset_blackbox.test_negative_asset_value

    #SE17 D and R and I and V and not T
    test_invalid_text = storage.test_add_asset_blackbox.test_empty_text_fields

    #SE18 D and R and I and V and T
    test_valid_asset = storage.test_add_asset_blackbox.test_valid_asset