# white box testing - symbolic execution
# tool: unittest
# one test per path in the symbolic tree, each comment gives the path condition (PC)
# symbols: n = file name typed in, d = details typed in, y = answer to the replace question,
#          F = the details from d as a list, E = EXPORT_FIELDS, R = what export_assets returns, c = R[0] the count
# allowed(n) means n has none of the characters that cant be in a file name
# export_assets is patched so R is a symbol too, its own paths are in test_export_assets
# the menu loop is unrolled to 2 passes, enter is pressed on the second one to go back (P1 only needs 1)

import io
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import call, patch

from src.export_assets import export_assets_menu

PATH = Path("assets.json")
CSV_PATH = Path("report.csv")

BAD_NAME = "File name cannot be blank or contain any of"
BAD_DETAILS = "Details must be from the list and only entered once"
UNABLE = "Unable to load assets or save the file"


class TestExportAssetsMenuSymbolic(unittest.TestCase):

    # results is what export_assets returns each time it is called
    # gives back what the menu returned, what it printed and how it called export_assets
    def run_menu(self, answers, results=()):
        output = io.StringIO()
        with patch("builtins.input", side_effect=answers), redirect_stdout(output), \
                patch("src.export_assets.export_assets", side_effect=list(results)) as export:
            result = export_assets_menu(PATH)
        return result, output.getvalue(), export.call_args_list

    # P1, n = "" -> True
    def test_p1_go_back(self):
        result, output, calls = self.run_menu([""])
        self.assertIs(result, True)
        self.assertEqual(output, "\n Export Assets to CSV\n")
        self.assertEqual(calls, [])

    # P2, n = ".csv" -> bad name message
    def test_p2_name_only_csv(self):
        result, output, calls = self.run_menu([".csv", ""])
        self.assertIs(result, True)
        self.assertIn(BAD_NAME, output)
        self.assertEqual(calls, [])

    # P3, n != "" and n != ".csv" and not allowed(n) -> bad name message
    def test_p3_name_not_allowed(self):
        result, output, calls = self.run_menu(["reports/june", ""])
        self.assertIs(result, True)
        self.assertIn(BAD_NAME, output)
        self.assertEqual(calls, [])

    # P4, ok n and d != "" and some of F not in E -> bad details message
    def test_p4_detail_unknown(self):
        result, output, calls = self.run_menu(["report", "colour", ""])
        self.assertIs(result, True)
        self.assertIn(BAD_DETAILS, output)
        self.assertEqual(calls, [])

    # P5, ok n and d != "" and all of F in E and F has a repeat -> bad details message
    def test_p5_detail_repeated(self):
        result, output, calls = self.run_menu(["report", "name, Name", ""])
        self.assertIs(result, True)
        self.assertIn(BAD_DETAILS, output)
        self.assertEqual(calls, [])

    # P6, ok n and d = "" and R = False -> False
    def test_p6_all_details_failed(self):
        result, output, calls = self.run_menu(["report", ""], [False])
        self.assertIs(result, False)
        self.assertIn(UNABLE, output)
        self.assertEqual(calls, [call("report", None, False, PATH)])

    # P7, ok n and d = "" and tuple(R) and c = 0 -> no assets message
    def test_p7_all_details_no_assets(self):
        result, output, calls = self.run_menu(["report", "", ""], [(0, CSV_PATH)])
        self.assertIs(result, True)
        self.assertIn("No assets to export", output)
        self.assertNotIn("Saved to", output)

    # P8, ok n and d = "" and tuple(R) and c != 0 -> count and path printed
    def test_p8_all_details_exported(self):
        result, output, calls = self.run_menu(["report", "", ""], [(4, CSV_PATH)])
        self.assertIs(result, True)
        self.assertIn("Assets exported: 4\nSaved to: report.csv\n", output)
        self.assertEqual(calls, [call("report", None, False, PATH)])

    # P9, ok n and d = "" and R = None and y not in (y, yes) -> cancelled message
    def test_p9_all_details_not_replaced(self):
        result, output, calls = self.run_menu(["report", "", "n", ""], [None])
        self.assertIs(result, True)
        self.assertIn("Export cancelled", output)
        self.assertEqual(calls, [call("report", None, False, PATH)])

    # P10, ok n and d = "" and R = None and y in (y, yes) and second R = False -> False
    def test_p10_all_details_replace_failed(self):
        result, output, calls = self.run_menu(["report", "", "y"], [None, False])
        self.assertIs(result, False)
        self.assertIn(UNABLE, output)

    # P11, ok n and d = "" and R = None and y in (y, yes) and tuple(second R) and c = 0 -> no assets message
    def test_p11_all_details_replace_no_assets(self):
        result, output, calls = self.run_menu(["report", "", "yes", ""], [None, (0, CSV_PATH)])
        self.assertIs(result, True)
        self.assertIn("No assets to export", output)

    # P12, ok n and d = "" and R = None and y in (y, yes) and tuple(second R) and c != 0 -> count and path printed
    def test_p12_all_details_replaced(self):
        result, output, calls = self.run_menu(["report", "", "y", ""], [None, (4, CSV_PATH)])
        self.assertIs(result, True)
        self.assertIn("Assets exported: 4", output)
        self.assertEqual(calls, [call("report", None, False, PATH), call("report", None, True, PATH)])

    # P13 to P19 are the same as P6 to P12 but with ok F, so d != "" and all of F in E and no repeats

    # P13, ok n and ok F and R = False -> False
    def test_p13_some_details_failed(self):
        result, output, calls = self.run_menu(["report", "name"], [False])
        self.assertIs(result, False)
        self.assertIn(UNABLE, output)

    # P14, ok n and ok F and tuple(R) and c = 0 -> no assets message
    def test_p14_some_details_no_assets(self):
        result, output, calls = self.run_menu(["report", "name", ""], [(0, CSV_PATH)])
        self.assertIs(result, True)
        self.assertIn("No assets to export", output)

    # P15, ok n and ok F and tuple(R) and c != 0 -> count and path printed
    def test_p15_some_details_exported(self):
        result, output, calls = self.run_menu(["report", "Asset ID, value", ""], [(4, CSV_PATH)])
        self.assertIs(result, True)
        self.assertIn("Assets exported: 4\nSaved to: report.csv\n", output)
        self.assertEqual(calls, [call("report", ["asset_id", "value"], False, PATH)])

    # P16, ok n and ok F and R = None and y not in (y, yes) -> cancelled message
    def test_p16_some_details_not_replaced(self):
        result, output, calls = self.run_menu(["report", "name", "", ""], [None])
        self.assertIs(result, True)
        self.assertIn("Export cancelled", output)

    # P17, ok n and ok F and R = None and y in (y, yes) and second R = False -> False
    def test_p17_some_details_replace_failed(self):
        result, output, calls = self.run_menu(["report", "name", "y"], [None, False])
        self.assertIs(result, False)
        self.assertIn(UNABLE, output)

    # P18, ok n and ok F and R = None and y in (y, yes) and tuple(second R) and c = 0 -> no assets message
    def test_p18_some_details_replace_no_assets(self):
        result, output, calls = self.run_menu(["report", "name", "y", ""], [None, (0, CSV_PATH)])
        self.assertIs(result, True)
        self.assertIn("No assets to export", output)

    # P19, ok n and ok F and R = None and y in (y, yes) and tuple(second R) and c != 0 -> count and path printed
    def test_p19_some_details_replaced(self):
        result, output, calls = self.run_menu(["report", "name", "YES", ""], [None, (4, CSV_PATH)])
        self.assertIs(result, True)
        self.assertIn("Assets exported: 4", output)
        self.assertEqual(calls, [call("report", ["name"], False, PATH), call("report", ["name"], True, PATH)])


if __name__ == "__main__":
    unittest.main()