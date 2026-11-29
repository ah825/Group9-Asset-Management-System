import unittest

from tr169.test.blackbox.category_partition import (
    test_add_asset_blackbox as storage
)


class TestAddAssetSymbolic(unittest.TestCase):


    #SE19 Not N
    test_numeric_failure = storage.test_add_asset_blackbox.test_add_asset_invalid_numeric_input

    #SE20 N and not V
    test_validation_failure = storage.test_add_asset_blackbox.test_add_asset_validation_failure

    #SE21 N and V and not S
    test_save_failure = storage.test_add_asset_blackbox.test_add_asset_save_failure

    #SE22 N and V and S
    test_success = storage.test_add_asset_blackbox.test_add_asset_valid_input