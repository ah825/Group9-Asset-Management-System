import unittest

from tr169.test.blackbox.category_partition import (
    test_add_asset_blackbox as storage
)


class TestAddAssetConcolic(unittest.TestCase):


    #CT17 initial concrete execution
    test_initial_execution = storage.test_add_asset_blackbox.test_add_asset_valid_input

    #CT18 negate successful save condition
    test_save_failure = storage.test_add_asset_blackbox.test_add_asset_save_failure

    #CT19 negate successful validation condition
    test_validation_failure = storage.test_add_asset_blackbox.test_add_asset_validation_failure

    #CT20 negate successful numeric conversion
    test_numeric_failure = storage.test_add_asset_blackbox.test_add_asset_invalid_numeric_input