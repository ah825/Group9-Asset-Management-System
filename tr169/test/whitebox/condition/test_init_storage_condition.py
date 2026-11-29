import unittest
from tr169.test.blackbox.category_partition import test_storage_blackbox as storage_tests

class TestInitStorageCondition(unittest.TestCase):

    #C1 file_path is None, True
    test_default_path = (
        storage_tests.TestStorageBlackbox.test_deafault_storage_path
    )

    #C1 file_path is None, False
    test_supplied_path = (
        storage_tests.TestStorageBlackbox.test_missing_directory_file
)

    #C2 not path.is_file(), True
    test_path_is_directory = (
        storage_tests.TestStorageBlackbox.test_storage_path_directory
    )

    #C2 not path.is_file(), False
    test_path_is_file = (
        storage_tests.TestStorageBlackbox.test_existing_file
    )


#Tests passed 4/4
#Coverage 100%