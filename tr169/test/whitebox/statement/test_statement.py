#White-Box statement testing


#Tests covering storage initialisation, default and supplied paths, existing files and filesystem errors
from tr169.test.blackbox.category_partition.test_storage_blackbox import TestStorageBlackbox

#Tests covering asset validation, duplicate detection, JSON processing, temp file creation and error handling
from tr169.test.blackbox.category_partition.test_save_asset_blackbox import TestSaveAssetBlackbox

#Tests covering asset validation statements, numeric conversion, user input and save outcomes
from tr169.test.blackbox.category_partition.test_add_asset_blackbox import test_add_asset_blackbox

#Tests passed 35/35
#Statement coverage 100%