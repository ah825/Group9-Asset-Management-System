import unittest

from tr169.test.blackbox.category_partition import (
    test_save_asset_blackbox as storage
)


class TestSaveAssetConcolic(unittest.TestCase):

    #CT5 initial concrete execution
    test_initial_execution = storage.TestSaveAssetBlackbox.test_valid_asset

    #CT6 negate successful write condition
    test_write_failure = storage.TestSaveAssetBlackbox.test_filesystem_error

    #CT7 negate unique ID condition
    test_duplicate = storage.TestSaveAssetBlackbox.test_duplicate_assets

    #CT8 negate valid storage condition
    test_invalid_storage = storage.TestSaveAssetBlackbox.test_invalid_json

    #CT9 negate required fields condition
    test_missing_fields = storage.TestSaveAssetBlackbox.test_missing_required_fields

    #CT10 negate dictionary condition
    test_invalid_type = storage.TestSaveAssetBlackbox.test_not_a_dict