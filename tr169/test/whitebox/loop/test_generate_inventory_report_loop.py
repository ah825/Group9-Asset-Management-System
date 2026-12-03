import unittest
from src.inventory_report import generate_inventory_report


class TestGenerateInventoryReportLoop(unittest.TestCase):

    #TC1, zero iterations
    def test_zero_iterations(self):
        self.assertEqual(generate_inventory_report([]), (0, {}))

    #TC2, one iteration
    def test_single_iteration(self):
        assets = [{"category": "Electronics"}]

        self.assertEqual(
            generate_inventory_report(assets),
            (1, {"electronics": 1})
        )

    #TC3, two iterations
    def test_two_iterations(self):
        assets = [
            {"category": "Electronics"},
            {"category": "Furniture"}
        ]

        self.assertEqual(
            generate_inventory_report(assets),
            (2, {"electronics": 1, "furniture": 1})
        )

    #TC4, multiple iterations
    def test_multiple_iterations(self):
        assets = [{"category": "Electronics"} for _ in range(10)]

        self.assertEqual(
            generate_inventory_report(assets),
            (10, {"electronics": 10})
        )

    #TC5, early termination during the first iteration
    def test_early_termination_first(self):
        assets = [
            {"category": ""},
            {"category": "Electronics"}
        ]

        self.assertIsNone(generate_inventory_report(assets))

    #TC6, early termination after a successful iteration
    def test_early_termination_later(self):
        assets = [
            {"category": "Electronics"},
            {"category": ""},
            {"category": "Furniture"}
        ]

        self.assertIsNone(generate_inventory_report(assets))