# black box testing - random testing
# tool: unittest + random, seeded so the same inputs come up every run
# random answers are typed into the menu, then the pages and messages shown
# are checked against what the user story says should happen

import io
import json
import random
import re
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from src.page_assets import page_assets_menu

BAD_NUMBER = "Enter a whole number of at least 1"
LAST_PAGE = "You are already on the last page"
FIRST_PAGE = "You are already on the first page"
NO_PAGE = "That page does not exist"
BAD_OPTION = "Invalid option"


def random_bad_number(rng):
    return rng.choice(["0", str(-rng.randint(1, 50)), "2.5", "two", "1a", "!"])


class TestPageAssetsMenuRandom(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    # the names are numbered so its easy to see which assets are on each page
    def write_assets(self, count):
        assets = [{"asset_id": i, "name": f"Asset{i}", "category": "Electronics",
                   "value": i, "status": "Available", "location": "Office"} for i in range(1, count + 1)]
        self.path.write_text(json.dumps({"assets": assets}), encoding="utf-8")

    def run_menu(self, answers):
        output = io.StringIO()
        with patch("builtins.input", side_effect=answers) as fake_input, redirect_stdout(output):
            result = page_assets_menu(self.path)
        # every answer should have been used
        self.assertEqual(fake_input.call_count, len(answers))
        return result, output.getvalue()

    # picks out the assets, page numbers and messages from what was printed, in order
    def read_output(self, output):
        words = [BAD_NUMBER, LAST_PAGE, FIRST_PAGE, NO_PAGE, BAD_OPTION]
        return re.findall(r"Asset\d+|Page \d+ of \d+|" + "|".join(words), output)

    # what should be shown for one page
    def expected_page(self, count, page_size, page):
        pages = len(range(0, count, page_size))
        numbers = [i for i in range(1, count + 1) if (page - 1) * page_size < i <= page * page_size]
        return [f"Asset{i}" for i in numbers] + [f"Page {page} of {pages}"]

    # R1, random choices are made one after another and each page should be the right one
    def test_r1_random_moving_around(self):
        rng = random.Random(1)
        for i in range(200):
            with self.subTest(iteration=i):
                count, page_size = rng.randint(1, 15), rng.randint(1, 6)
                pages = len(range(0, count, page_size))
                self.write_assets(count)
                answers, page = [str(page_size)], 1
                expected = self.expected_page(count, page_size, page)
                for _ in range(rng.randint(1, 10)):
                    choice = rng.choice(["1", "2", "3", "bad"])
                    if choice == "1":
                        answers.append("1")
                        if page == pages:
                            expected.append(LAST_PAGE)
                        else:
                            page = page + 1
                    elif choice == "2":
                        answers.append("2")
                        if page == 1:
                            expected.append(FIRST_PAGE)
                        else:
                            page = page - 1
                    elif choice == "3":
                        wanted = rng.randint(0, pages + 1)
                        answers += ["3", str(wanted)]
                        if wanted in (0, pages + 1):
                            expected.append(NO_PAGE)
                        else:
                            page = wanted
                    else:
                        answers.append(rng.choice(["0", "4", "next", "-1", "1.0", "?"]))
                        expected.append(BAD_OPTION)
                    expected += self.expected_page(count, page_size, page)
                result, output = self.run_menu(answers + [""])
                self.assertIs(result, True)
                self.assertEqual(self.read_output(output), expected)

    # R2, random page sizes that arent valid, it should ask again each time
    def test_r2_random_bad_page_sizes(self):
        rng = random.Random(2)
        self.write_assets(5)
        for i in range(200):
            with self.subTest(iteration=i):
                bad = [random_bad_number(rng) for _ in range(rng.randint(1, 5))]
                page_size = rng.randint(1, 8)
                result, output = self.run_menu(bad + [str(page_size), ""])
                self.assertIs(result, True)
                self.assertEqual(self.read_output(output),
                                 [BAD_NUMBER] * len(bad) + self.expected_page(5, page_size, 1))

    # R3, random page numbers that dont exist, it should stay on the same page
    def test_r3_random_bad_page_numbers(self):
        rng = random.Random(3)
        self.write_assets(10)
        for i in range(200):
            with self.subTest(iteration=i):
                page = rng.randint(1, 5)
                bad = rng.choice([random_bad_number(rng), str(rng.randint(6, 100)), ""])
                result, output = self.run_menu(["2", "3", str(page), "3", bad, ""])
                self.assertIs(result, True)
                shown = self.expected_page(10, 2, page)
                self.assertEqual(self.read_output(output),
                                 self.expected_page(10, 2, 1) + shown + [NO_PAGE] + shown)

    # R4, files that are broken or have nothing to view should end the menu with a message
    def test_r4_random_files_without_pages(self):
        rng = random.Random(4)
        for i in range(200):
            with self.subTest(iteration=i):
                empty = rng.choice([True, False])
                if empty:
                    content = rng.choice(['{"assets": []}', '{"assets": [5, null]}', '{"assets": ["Laptop"]}'])
                else:
                    content = rng.choice(["{not json", "[]", "{}", '{"assets": 5}', ""])
                self.path.write_text(content, encoding="utf-8")
                result, output = self.run_menu([str(rng.randint(1, 20))])
                self.assertIs(result, empty)
                self.assertIn("There are no assets to view\n" if empty else "Unable to load assets\n", output)
                self.assertNotIn("Page 1", output)


if __name__ == "__main__":
    unittest.main()