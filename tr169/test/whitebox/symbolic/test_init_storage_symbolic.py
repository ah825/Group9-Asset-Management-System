import unittest

from tr169.test.blackbox.category_partition import (
    test_storage_blackbox as storage
)


class TestInitStorageSymbolic(unittest.TestCase):


    #SE1 P = None, E = Success
    test_default_path = storage.TestStorageBlackbox.test_deafault_storage_path

    #SE2 P != None, E = Success
    test_supplied_path = storage.TestStorageBlackbox.test_missing_directory_file

    #SE3 E = FileExistsError, F = True
    test_existing_file = storage.TestStorageBlackbox.test_existing_file

    #SE4 E = FileExistsError, F = False
    test_invalid_path = storage.TestStorageBlackbox.test_storage_path_directory

    #SE5 E = Other OSError
    test_filesystem_error = storage.TestStorageBlackbox.test_directory_creation_failure