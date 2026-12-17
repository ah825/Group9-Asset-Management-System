from tr169.test.blackbox.category_partition.test_calculate_location_values_blackbox import (
    TestCalculateLocationValuesBlackbox as LocationValuesTests
)


class TestCalculateLocationValuesSymbolic(LocationValuesTests):

    #exclude redundant inputs that follow previously represented symbolic execution paths.
    test_whitespace_location = None
    test_boolean_value = None
    test_nan_value = None

    test_single_float_asset = None
    test_single_zero_asset = None

    test_integer_repeated_categories = None
    test_integer_mixed_capitalisation = None
    test_integer_location_whitespace = None

    test_float_same_location = None
    test_float_distinct_categories = None
    test_float_repeated_categories = None
    test_float_mixed_capitalisation = None
    test_float_location_whitespace = None

    test_zero_same_location = None
    test_zero_distinct_categories = None
    test_zero_repeated_categories = None
    test_zero_mixed_capitalisation = None
    test_zero_location_whitespace = None