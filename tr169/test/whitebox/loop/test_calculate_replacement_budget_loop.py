import unittest
from src.replacement_budget import calculate_replacement_budget


class TestCalculateReplacementBudgetLoop(unittest.TestCase):

    #generate inventories
    def make_assets(self, count):
        return [
            {"asset_id": i, "value": 100}
            for i in range(1, count + 1)
        ]

    #verify calculations for valid loops
    def check_budget(self, assets, ids, count, base):
        expected = {
            "replacement_count": count,
            "base_cost": base,
            "contingency_cost": round(base * 0.1, 2),
            "total_budget": round(base * 1.1, 2)
        }

        self.assertEqual(
            calculate_replacement_budget(assets, ids, 10),
            expected
        )

    #TC1,all loops run zero times
    def test_empty_inventory_and_selection(self):
        self.check_budget([], [], 0, 0.0)

    #TC2, only inventory validation loop
    def test_no_selected_assets(self):
        self.check_budget(
            self.make_assets(2), [], 0, 0.0
        )

    #TC3, all loops run once
    def test_single_asset(self):
        self.check_budget(
            self.make_assets(1), [1], 1, 100.0
        )

    #TC4, all loops run twice
    def test_two_assets(self):
        self.check_budget(
            self.make_assets(2), [1, 2], 2, 200.0
        )

    #TC5, all loops run 100 times
    def test_many_assets(self):
        self.check_budget(
            self.make_assets(100),
            list(range(1, 101)),
            100,
            10000.0
        )

    #TC6, inventory loop runs more than selection loops
    def test_partial_selection(self):
        self.check_budget(
            self.make_assets(100), [1, 100], 2, 200.0
        )

    #TC7, selection validation terminates immediately
    def test_invalid_first_selected_id(self):
        self.assertIsNone(
            calculate_replacement_budget(
                self.make_assets(3), [-1, 2, 3], 10
            )
        )

    #TC8, selection validation terminates on third run
    def test_duplicate_later_selected_id(self):
        self.assertIsNone(
            calculate_replacement_budget(
                self.make_assets(3), [1, 2, 1], 10
            )
        )

    #TC9, inventory validation terminates immediately
    def test_invalid_first_inventory_record(self):
        assets = self.make_assets(3)
        assets[0] = None

        self.assertIsNone(
            calculate_replacement_budget(assets, [1], 10)
        )

    #TC10, inventory validation terminates on third run
    def test_invalid_later_inventory_record(self):
        assets = self.make_assets(3)
        assets[2]["value"] = -100

        self.assertIsNone(
            calculate_replacement_budget(assets, [1], 10)
        )

    #TC11, cost calculation terminates on third run
    def test_missing_later_selected_id(self):
        self.assertIsNone(
            calculate_replacement_budget(
                self.make_assets(2), [1, 2, 99], 10
            )
        )