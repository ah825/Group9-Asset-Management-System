import unittest
from src.storage import validate_asset

from tr169.test.blackbox.category_partition import test_add_asset_blackbox as asset_tests

class TestValidateAssetLoop(unittest.TestCase):

    #LT1 early termination after one iteration, fails
    test_one_iteration = (
        asset_tests.test_add_asset_blackbox.test_empty_text_fields
    )

    #LT5 completes of all iterations, true
    test_all_iterations_valid = (
        asset_tests.test_add_asset_blackbox.test_valid_asset
    )

    #LT2, LT3, LT4 white-box simple loop testing, false
    def test_later_iteration_failure(self):
        for field in ["category", "status", "location"]:
            with self.subTest(field=field):
                asset = {"asset_id": 1, "name": "Laptop", "category": "Electronics", "value": 750,
                         "status": "Available", "location": "Office", field: ""}

                result = validate_asset(asset)

                self.assertEqual(
                    result,
                    (False, "Invalid asset input")
                )


#3 methods passed, all loop scenarios passed
#49% code coverage