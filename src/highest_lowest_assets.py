import json
import math
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent


def highest_lowest_assets(category=None, file_path=None):
    if category is not None and (not isinstance(category, str) or category.strip() == ""):
        return False

    if file_path is not None and not isinstance(file_path, (str, Path)):
        return False

    if file_path is None:
        path = PROJECT_ROOT / "data" / "assets.json"
    else:
        path = Path(file_path)

    # ValueError covers invalid json and files that arent utf-8
    try:
        with path.open("r", encoding="utf-8") as file:
            data = json.load(file)
    except (OSError, ValueError):
        return False

    if not isinstance(data, dict):
        return False
    assets = data.get("assets")
    if not isinstance(assets, list):
        return False

    highest = []
    lowest = []

    for asset in assets:
        if not isinstance(asset, dict):
            continue

        # spaces and capitals are ignored, the same as organise_categories
        if category is not None:
            actual = asset.get("category")
            if not isinstance(actual, str):
                continue
            if "".join(actual.split()).lower() != "".join(category.split()).lower():
                continue

        # assets with a missing or invalid value are skipped
        value = asset.get("value")
        if type(value) not in (int, float) or not math.isfinite(value) or value < 0:
            continue

        # a list is kept so assets with the same value are all included
        if not highest or value > highest[0]["value"]:
            highest = [asset]
        elif value == highest[0]["value"]:
            highest.append(asset)

        if not lowest or value < lowest[0]["value"]:
            lowest = [asset]
        elif value == lowest[0]["value"]:
            lowest.append(asset)

    return highest, lowest


def highest_lowest_assets_menu(file_path=None):
    print("\n Highest and Lowest Value Assets")

    while True:
        print("\n1. Check all assets")
        print("2. Check one category")
        choice = input("Choose an option (or press Enter to go back): ").strip()

        if choice == "":
            return True

        if choice not in ("1", "2"):
            print("Invalid option")
            continue

        category = None
        if choice == "2":
            category = input("Enter the category to check: ").strip()
            if category == "":
                print("Category cannot be blank")
                continue

        results = highest_lowest_assets(category, file_path)
        if not isinstance(results, tuple):
            print("Unable to load assets")
            return False

        highest, lowest = results
        if not highest:
            if category is None:
                print("No assets with a valid value found")
            else:
                print(f"No assets with a valid value found in '{category}'")
            continue

        header = f"{'ID':<6}{'Name':<25}{'Category':<20}{'Status':<14}{'Location':<16}{'Value':>12}"
        for title, assets in (("Highest value", highest), ("Lowest value", lowest)):
            print(f"\n{title}")
            print(header)
            print("-" * len(header))
            for asset in assets:
                print(
                    f"{str(asset.get('asset_id', 'N/A')):<6}"
                    f"{str(asset.get('name', 'N/A')):<25}"
                    f"{str(asset.get('category', 'N/A')):<20}"
                    f"{str(asset.get('status', 'N/A')):<14}"
                    f"{str(asset.get('location', 'N/A')):<16}"
                    f"{asset['value']:>12,.2f}"
                )


if __name__ == "__main__":
    highest_lowest_assets_menu()