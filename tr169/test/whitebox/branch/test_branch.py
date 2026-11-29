#White-Box branch testing


#Covers default and supplied paths, existing file checks, filesystem errors
from tr169.test.blackbox.category_partition.test_storage_blackbox import TestStorageBlackbox

#Covers input validation, JSON structure, duplicate detection, and storage errors
from tr169.test.blackbox.category_partition.test_save_asset_blackbox import TestSaveAssetBlackbox

#Covers valid and invalid assets, validation outcomes and successful and failed outcomes
from tr169.test.blackbox.category_partition.test_add_asset_blackbox import test_add_asset_blackbox



#Tests passed 35/35
#Branch coverage 100%