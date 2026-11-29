import unittest
from tr169.test.blackbox.category_partition import test_add_asset_blackbox as asset_tests


class TestAddAssetCondition(unittest.TestCase):

    #C1 not valid, true
    test_validation_failure = asset_tests.test_add_asset_blackbox.test_add_asset_validation_failure

    #C2 not valid, false
    test_valid_input = asset_tests.test_add_asset_blackbox.test_add_asset_valid_input

    #C3 not valid, false
    test_save_failure = asset_tests.test_add_asset_blackbox.test_add_asset_save_failure


#Tests passed 3/3
#Coverage 100%