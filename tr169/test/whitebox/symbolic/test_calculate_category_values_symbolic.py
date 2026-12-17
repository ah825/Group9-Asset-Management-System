from tr169.test.blackbox.category_partition.test_calculate_category_values_blackbox import (
    TestCalculateCategoryValuesBlackbox as CategoryValuesTests
)


class TestCalculateCategoryValuesSymbolic(CategoryValuesTests):

    #exclude redundant inputs that follow previously represented symbolic execution paths.
    test_whitespace_category = None
    test_boolean_value = None
    test_nan_value = None

    test_single_float_asset = None
    test_single_zero_asset = None

    test_integer_repeated_categories = None
    test_integer_mixed_capitalisation = None
    test_integer_category_whitespace = None

    test_float_same_category = None
    test_float_distinct_categories = None
    test_float_repeated_categories = None
    test_float_mixed_capitalisation = None
    test_float_category_whitespace = None

    test_zero_same_category = None
    test_zero_distinct_categories = None
    test_zero_repeated_categories = None
    test_zero_mixed_capitalisation = None
    test_zero_category_whitespace = None