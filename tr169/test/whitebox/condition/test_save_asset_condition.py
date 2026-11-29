import unittest

from tr169.test.blackbox.category_partition import test_save_asset_blackbox as save_tests


class TestSaveAssetCondition(unittest.TestCase):

    #C1 not isinstance(asset, dict), true
    test_invalid_input = save_tests.TestSaveAssetBlackbox.test_not_a_dict

    #C2 required fields missing, true
    test_missing_fields = save_tests.TestSaveAssetBlackbox.test_missing_required_fields

    #C3 file_patch is none, true
    test_default_path = save_tests.TestSaveAssetBlackbox.test_default_storage_path

    #C4 not isinstance(data, dict), true
    test_invalid_root = save_tests.TestSaveAssetBlackbox.test_invalid_json_root

    #C5 asset not a list, true
    test_invalid_structure = save_tests.TestSaveAssetBlackbox.test_invalid_asset_structure

    #C6 existing ID is new ID, true
    test_duplicate_id = save_tests.TestSaveAssetBlackbox.test_duplicate_assets

    #C7 existing ID is new ID, false then true
    test_duplicate_after_asset = save_tests.TestSaveAssetBlackbox.test_duplicate_id_after_asset

    #C8 valid input and storage conditions
    test_valid_asset = save_tests.TestSaveAssetBlackbox.test_valid_asset

#tests passed 8/8
#coverage 92.86%