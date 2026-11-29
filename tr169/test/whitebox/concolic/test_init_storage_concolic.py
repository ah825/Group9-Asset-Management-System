import unittest

from tr169.test.blackbox.category_partition import (
    test_storage_blackbox as storage
)


class TestInitStorageConcolic(unittest.TestCase):


    #CT1 initial concrete execution
    test_initial_execution = storage.TestStorageBlackbox.test_missing_file

    #CT2 negate successful creation condition
    test_existing_file = storage.TestStorageBlackbox.test_existing_file

    #CT3 negate regular file condition
    test_directory_path = storage.TestStorageBlackbox.test_storage_path_directory

    #CT4 explore alternative filesystem error
    test_filesystem_error = storage.TestStorageBlackbox.test_directory_creation_failure