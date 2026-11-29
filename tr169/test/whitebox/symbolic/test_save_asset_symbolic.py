import unittest

from tr169.test.blackbox.category_partition import (
    test_save_asset_blackbox as storage
)


class TestSaveAssetSymbolic(unittest.TestCase):

    #SE6 Not D
    test_invalid_type = storage.TestSaveAssetBlackbox.test_not_a_dict

    #SE7 D and not R
    test_missing_fields = storage.TestSaveAssetBlackbox.test_missing_required_fields

    #SE8 D and R and not S
    test_invalid_storage = storage.TestSaveAssetBlackbox.test_invalid_json

    #SE9 D and R and S and not U
    test_duplicate = storage.TestSaveAssetBlackbox.test_duplicate_assets

    #SE10 D and R and S and U and not W
    test_write_failure = storage.TestSaveAssetBlackbox.test_filesystem_error

    #SE11 D and R and S and U and W and P = None
    test_default_path = storage.TestSaveAssetBlackbox.test_default_storage_path

    #SE12 D and R and S and U and W and P != None
    test_valid_asset = storage.TestSaveAssetBlackbox.test_valid_asset