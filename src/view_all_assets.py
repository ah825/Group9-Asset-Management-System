import json
import math
from pathlib import Path

from src.filter_assets import filter_assets_menu
from src.organise_categories import organise_categories

PROJECT_ROOT = Path(__file__).resolve().parent.parent
FIELDS = ("asset_id", "name", "category", "value", "status", "location")


def view_all_assets(sort_by="asset_id", descending=False, file_path=None):
    if sort_by not in FIELDS or not isinstance(descending, bool):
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

    sortable = []
    unsortable = []

    for asset in assets:
        if not isinstance(asset, dict):
            continue

        value = asset.get(sort_by)
        if sort_by in ("asset_id", "value"):
            if type(value) in (int, float) and math.isfinite(value):
                sortable.append((value, asset))
            else:
                unsortable.append(asset)
        elif isinstance(value, str) and value.strip():
            sortable.append((value.strip().lower(), asset))
        else:
            unsortable.append(asset)

    sortable.sort(key=lambda pair: pair[0], reverse=descending)

    # assets with a missing or invalid value go at the end
    return [pair[1] for pair in sortable] + unsortable


def view_all_assets_menu(file_path=None):
    sort_by = "asset_id"
    descending = False
    category = None

    print("\n View All Assets")

    while True:
        all_assets = view_all_assets(sort_by, descending, file_path)
        if not isinstance(all_assets, list):
            print("Unable to load assets")
            return False

        shown = all_assets
        if category is not None:
            in_category = organise_categories(category, file_path)
            if not isinstance(in_category, list):
                print("Unable to load category")
                return False
            shown = [asset for asset in all_assets if asset in in_category]

        print(f"\nCategory: {category if category is not None else 'all'}")
        print(f"Sorted by: {sort_by.replace('_', ' ')} ({'descending' if descending else 'ascending'})")

        if not shown:
            print("There are no assets to view")
        else:
            header = f"{'ID':<6}{'Name':<25}{'Category':<20}{'Status':<14}{'Location':<16}{'Value':>12}"
            print(header)
            print("-" * len(header))

        total_value = 0
        for asset in shown:
            value = asset.get("value")
            if type(value) in (int, float) and math.isfinite(value):
                total_value += value
                value = f"{value:,.2f}"
            print(
                f"{str(asset.get('asset_id', 'N/A')):<6}"
                f"{str(asset.get('name', 'N/A')):<25}"
                f"{str(asset.get('category', 'N/A')):<20}"
                f"{str(asset.get('status', 'N/A')):<14}"
                f"{str(asset.get('location', 'N/A')):<16}"
                f"{str(value if value is not None else 'N/A'):>12}"
            )
        print(f"Total assets: {len(shown)}")
        print(f"Total value: {total_value:,.2f}")

        print("\n1. Sort assets")
        print("2. View by category")
        print("3. Filter assets")
        choice = input("Choose an option (or press Enter to go back): ").strip()

        if choice == "":
            return True

        if choice == "1":
            for number, field in enumerate(FIELDS, start=1):
                print(f"{number}. {field.replace('_', ' ')}")
            pick = input("Choose a field number to sort by: ").strip()
            if pick not in ("1", "2", "3", "4", "5", "6"):
                print("Invalid option")
                continue
            direction = input("Enter 1 for ascending or 2 for descending: ").strip()
            if direction not in ("1", "2"):
                print("Invalid option")
                continue
            sort_by = FIELDS[int(pick) - 1]
            descending = direction == "2"

        elif choice == "2":
            # spaces and capitals are ignored, the same as organise_categories
            found = {}
            for asset in all_assets:
                value = asset.get("category")
                if isinstance(value, str) and value.strip():
                    found.setdefault(value.replace(" ", "").lower(), " ".join(value.split()))
            options = sorted(found.values(), key=str.lower)
            if not options:
                print("There are no categories to view")
                continue

            for number, option in enumerate(options, start=1):
                print(f"{number}. {option}")
            pick = input("Choose a category number (leave blank for all): ").strip()

            if pick == "":
                category = None
            elif pick.isdecimal() and 1 <= int(pick) <= len(options):
                category = options[int(pick) - 1]
            else:
                print("Invalid option")

        elif choice == "3":
            filter_assets_menu(file_path)

        else:
            print("Invalid option")


if __name__ == "__main__":
    view_all_assets_menu()