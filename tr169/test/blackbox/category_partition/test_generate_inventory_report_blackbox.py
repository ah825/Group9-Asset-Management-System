import unittest
from src.inventory_report import generate_inventory_report


class TestGenerateInventoryReportBlackbox(unittest.TestCase):

    #TC1, invalid input type
    def test_invalid_input_type(self):
        self.assertIsNone(generate_inventory_report("invalid"))

    #TC2, empty list
    def test_empty_list(self):
        self.assertEqual(generate_inventory_report([]), (0, {}))

    #TC3, asset is not a dictionary
    def test_not_a_dictionary(self):
        self.assertIsNone(generate_inventory_report([100]))

    #TC4, missing category field
    def test_missing_category_field(self):
        assets = [{"name": "Laptop"}]
        self.assertIsNone(generate_inventory_report(assets))

    #TC5, invalid category type
    def test_invalid_category_type(self):
        assets = [{"category": 100}]
        self.assertIsNone(generate_inventory_report(assets))

    #TC6, empty category
    def test_empty_category(self):
        assets = [{"category": ""}]
        self.assertIsNone(generate_inventory_report(assets))

    #TC7, whitespace-only category
    def test_whitespace_only_category(self):
        assets = [{"category": "   "}]
        self.assertIsNone(generate_inventory_report(assets))

    #TC8, single asset with a valid category
    def test_single_asset(self):
        assets = [{"category": "Electronics"}]
        self.assertEqual(
            generate_inventory_report(assets),
            (1, {"electronics": 1})
        )

    #TC9, single category with surrounding whitespace
    def test_single_asset_with_whitespace(self):
        assets = [{"category": " Electronics "}]
        self.assertEqual(
            generate_inventory_report(assets),
            (1, {"electronics": 1})
        )

    #TC10, multiple assets belonging to one category
    def test_multiple_assets_single_category(self):
        assets = [
            {"category": "Electronics"},
            {"category": "Electronics"},
            {"category": "Electronics"}
        ]
        self.assertEqual(
            generate_inventory_report(assets),
            (3, {"electronics": 3})
        )

    #TC11, multiple distinct categories
    def test_multiple_distinct_categories(self):
        assets = [
            {"category": "Electronics"},
            {"category": "Furniture"},
            {"category": "Equipment"}
        ]
        self.assertEqual(
            generate_inventory_report(assets),
            (3, {"electronics": 1, "furniture": 1, "equipment": 1})
        )

    #TC12, repeated categories within a mixed inventory
    def test_repeated_categories(self):
        assets = [
            {"category": "Electronics"},
            {"category": "Furniture"},
            {"category": "Electronics"}
        ]
        self.assertEqual(
            generate_inventory_report(assets),
            (3, {"electronics": 2, "furniture": 1})
        )

    #TC13, mixed-case repeated categories
    def test_mixed_case_categories(self):
        assets = [
            {"category": "Electronics"},
            {"category": "electronics"},
            {"category": "ELECTRONICS"}
        ]
        self.assertEqual(
            generate_inventory_report(assets),
            (3, {"electronics": 3})
        )

    #TC14, categories with surrounding whitespace
    def test_multiple_categories_with_whitespace(self):
        assets = [
            {"category": " Electronics "},
            {"category": "Electronics"},
            {"category": " Furniture "}
        ]
        self.assertEqual(
            generate_inventory_report(assets),
            (3, {"electronics": 2, "furniture": 1})
        )