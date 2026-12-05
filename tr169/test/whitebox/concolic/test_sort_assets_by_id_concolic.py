from tr169.test.blackbox.category_partition import (
    test_sort_assets_by_id_blackbox as blackbox
)


class TestSortAssetsByIdConcolic(
    blackbox.TestSortAssetsByIdBlackbox
):

    test_default_single_asset = None
    test_default_already_sorted = None
    test_default_reverse_order = None
    test_custom_single_asset = None
    test_custom_already_sorted = None
    test_custom_unsorted = None
    test_custom_reverse_order = None
    test_missing_assets_key = None
    test_negative_id = None
    test_file_access_error = None