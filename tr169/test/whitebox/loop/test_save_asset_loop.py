import unittest

from tr169.test.blackbox.category_partition import test_save_asset_blackbox as save_tests

class TestSaveAssetLoop(unittest.TestCase):

    # LT1 zero iterations, true
    test_zero_iterations = (
        save_tests.TestSaveAssetBlackbox.test_valid_asset
    )

    # LT2 one iteration, false
    test_one_iteration_duplicate = (
        save_tests.TestSaveAssetBlackbox.test_duplicate_assets
    )

    # LT3 two iterations, false
    test_two_iterations_duplicate = (
        save_tests.TestSaveAssetBlackbox.test_duplicate_id_after_asset
    )