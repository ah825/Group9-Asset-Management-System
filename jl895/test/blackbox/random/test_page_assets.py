# black box testing - random testing
# tool: unittest + random, seeded so the same inputs come up every run
# random asset files, pages and page sizes are made, then the result is checked
# against what the user story says should be on the page

import json
import random
import string
import tempfile
import unittest
from pathlib import Path

from src.page_assets import page_assets


def random_assets(rng, count):
    return [{
        "asset_id": rng.randint(1, 9999),
        "name": "".join(rng.choices(string.ascii_letters, k=rng.randint(3, 10))),
        "category": rng.choice(["Electronics", "Furniture"]),
        "value": rng.randint(0, 5000),
        "status": rng.choice(["Available", "In Use", "Retired"]),
        "location": rng.choice(["Office", "Warehouse"]),
    } for _ in range(count)]


def random_junk(rng):
    return rng.choice([5, "Dell Laptop", None, True, [1, 2], 1.5])


# splits the assets into pages by taking them off the front, a different way to how the code does it
def expected_pages(assets, page_size):
    left, pages = list(assets), []
    while left:
        pages.append(left[:page_size])
        del left[:page_size]
    return pages


class TestPageAssetsRandom(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "assets.json"

    def tearDown(self):
        self.temp.cleanup()

    # writes the assets with some junk records mixed in, the assets stay in the same order
    def write_with_junk(self, rng, assets):
        everything = list(assets)
        for _ in range(rng.randint(0, 5)):
            everything.insert(rng.randint(0, len(everything)), random_junk(rng))
        self.path.write_text(json.dumps({"assets": everything}), encoding="utf-8")

    # R1, goes through every page of random files, every asset should be shown once and in order
    def test_r1_random_every_page(self):
        rng = random.Random(1)
        for i in range(200):
            with self.subTest(iteration=i):
                assets, page_size = random_assets(rng, rng.randint(1, 20)), rng.randint(1, 8)
                self.write_with_junk(rng, assets)
                pages = expected_pages(assets, page_size)
                for number, shown in enumerate(pages, start=1):
                    self.assertEqual(page_assets(number, page_size, self.path), (shown, len(pages)))
                self.assertIsNone(page_assets(len(pages) + 1, page_size, self.path))

    # R2, random page numbers and sizes, pages that dont exist should give None
    def test_r2_random_page_numbers(self):
        rng = random.Random(2)
        for i in range(200):
            with self.subTest(iteration=i):
                assets = random_assets(rng, rng.randint(1, 20))
                self.write_with_junk(rng, assets)
                page, page_size = rng.randint(1, 6), rng.choice([rng.randint(1, 5), rng.randint(1, 5), 1000])
                pages = expected_pages(assets, page_size)
                result = page_assets(page, page_size, self.path)
                if page <= len(pages):
                    self.assertEqual(result, (pages[page - 1], len(pages)))
                else:
                    self.assertIsNone(result)

    # R3, files with only junk or nothing in them, there should be no pages
    def test_r3_random_nothing_to_show(self):
        rng = random.Random(3)
        for i in range(200):
            with self.subTest(iteration=i):
                self.write_with_junk(rng, [])
                self.assertEqual(page_assets(rng.randint(1, 10), rng.randint(1, 10), self.path), ([], 0))

    # R4, random invalid arguments should always give False
    def test_r4_random_invalid_arguments(self):
        rng = random.Random(4)
        self.write_with_junk(rng, random_assets(rng, 10))
        for i in range(200):
            with self.subTest(iteration=i):
                args = {"page": 1, "page_size": rng.randint(1, 10), "file_path": self.path}
                wrong = rng.choice(list(args))
                if wrong == "file_path":
                    args[wrong] = rng.choice([rng.randint(-5, 5), 1.5, ["a.json"], {"path": "a"}])
                else:
                    args[wrong] = rng.choice([0, -rng.randint(1, 100), rng.uniform(1, 10), "1", None, True, [1]])
                self.assertIs(page_assets(**args), False)

    # R5, random broken file contents should always give False
    def test_r5_random_broken_files(self):
        rng = random.Random(5)
        broken_contents = [
            lambda: "{" + "".join(rng.choices(string.ascii_letters + string.punctuation, k=rng.randint(0, 30))),
            lambda: json.dumps(random_assets(rng, 3)),
            lambda: json.dumps({"items": random_assets(rng, 3)}),
            lambda: json.dumps({"assets": rng.choice([5, "assets", None, True, {"a": 1}])}),
            lambda: json.dumps(rng.choice([5, "text", None, 1.5])),
        ]
        for i in range(200):
            with self.subTest(iteration=i):
                self.path.write_text(rng.choice(broken_contents)(), encoding="utf-8")
                self.assertIs(page_assets(1, rng.randint(1, 10), self.path), False)


if __name__ == "__main__":
    unittest.main()