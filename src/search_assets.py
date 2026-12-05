import json
import math
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
SEARCH_FIELDS = ("name", "asset_id")


def search_assets(query, search_by="name", file_path=None):
    if search_by not in SEARCH_FIELDS:
        return False
    if not isinstance(query, str) or query.strip() == "":
        return False

    # an id has to be a positive whole number, a name can be any part of the name
    if search_by == "asset_id":
        if not query.strip().isdecimal() or int(query) <= 0:
            return False
        wanted = int(query)
    else:
        wanted = " ".join(query.split()).lower()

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

    found = []

    for asset in assets:
        if not isinstance(asset, dict):
            continue

        actual = asset.get(search_by)
        if search_by == "asset_id":
            # type is checked so True isnt treated as asset 1
            if type(actual) is int and actual == wanted:
                found.append(asset)
        elif isinstance(actual, str) and wanted in " ".join(actual.split()).lower():
            found.append(asset)

    return found


def search_assets_menu(file_path=None):
    print("\n Search Assets")

    while True:
        print("\n1. Search by name")
        print("2. Search by asset id")
        choice = input("Choose an option (or press Enter to go back): ").strip()

        if choice == "":
            return True

        if choice not in ("1", "2"):
            print("Invalid option")
            continue

        search_by = SEARCH_FIELDS[int(choice) - 1]
        query = input(f"Enter the {search_by.replace('_', ' ')} to search for: ").strip()

        if query == "":
            print("Search cannot be blank")
            continue
        if search_by == "asset_id" and (not query.isdecimal() or int(query) <= 0):
            print("Asset id must be a positive whole number")
            continue

        results = search_assets(query, search_by, file_path)
        if not isinstance(results, list):
            print("Unable to load assets")
            return False

        if not results:
            print(f"No assets found for {search_by.replace('_', ' ')} '{query}'")
            continue

        header = f"{'ID':<6}{'Name':<25}{'Category':<20}{'Status':<14}{'Location':<16}{'Value':>12}"
        print(header)
        print("-" * len(header))
        for asset in results:
            value = asset.get("value")
            if type(value) in (int, float) and math.isfinite(value):
                value = f"{value:,.2f}"
            print(
                f"{str(asset.get('asset_id', 'N/A')):<6}"
                f"{str(asset.get('name', 'N/A')):<25}"
                f"{str(asset.get('category', 'N/A')):<20}"
                f"{str(asset.get('status', 'N/A')):<14}"
                f"{str(asset.get('location', 'N/A')):<16}"
                f"{str(value if value is not None else 'N/A'):>12}"
            )
        print(f"Assets found: {len(results)}")


if __name__ == "__main__":
    search_assets_menu()