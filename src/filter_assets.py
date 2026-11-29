import json
import math
from json import JSONDecodeError
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent


def filter_assets(category=None, status=None, location=None,
                  min_value=None, max_value=None, file_path=None):
    text_filters = {}
    for key, value in (("category", category), ("status", status), ("location", location)):
        if value is None:
            continue
        if not isinstance(value, str) or value.strip() == "":
            return False
        text_filters[key] = " ".join(value.split()).lower()

    for value in (min_value, max_value):
        if value is not None and (type(value) not in (int, float) or not math.isfinite(value) or value < 0):
            return False
    if min_value is not None and max_value is not None and min_value > max_value:
        return False

    if file_path is not None and not isinstance(file_path, (str, Path)):
        return False

    if file_path is None:
        path = PROJECT_ROOT / "data" / "assets.json"
    else:
        path = Path(file_path)

    try:
        with path.open("r", encoding="utf-8") as file:
            data = json.load(file)
    except (OSError, JSONDecodeError):
        return False

    if not isinstance(data, dict):
        return False
    assets = data.get("assets")
    if not isinstance(assets, list):
        return False

    matching_assets = []

    for asset in assets:
        if not isinstance(asset, dict):
            continue

        matches_text = True
        for key, wanted in text_filters.items():
            actual = asset.get(key)
            if not isinstance(actual, str) or " ".join(actual.split()).lower() != wanted:
                matches_text = False
                break
        if not matches_text:
            continue

        if min_value is not None or max_value is not None:
            value = asset.get("value")
            if type(value) not in (int, float) or not math.isfinite(value) or value < 0:
                continue
            if min_value is not None and value < min_value:
                continue
            if max_value is not None and value > max_value:
                continue

        matching_assets.append(asset)

    return matching_assets


def filter_assets_menu(file_path=None):
    filters: dict[str, str | float | None] = {
        "category": None, "status": None, "location": None,
        "min_value": None, "max_value": None,
    }

    print("\n Filter Assets")

    while True:
        active = [f"{key.replace('_', ' ')} = {value}" for key, value in filters.items() if value is not None]
        print(f"\nCurrent filters: {', '.join(active) if active else 'none'}")
        print("1. Filter by category")
        print("2. Filter by status")
        print("3. Filter by location")
        print("4. Filter by value range")
        print("5. Clear filters")
        choice = input("Choose an option (or press Enter to go back): ").strip()

        if choice == "":
            return True

        if choice in ("1", "2", "3"):
            key = ("category", "status", "location")[int(choice) - 1]

            all_assets = filter_assets(file_path=file_path)
            if not isinstance(all_assets, list):
                print("Unable to load assets")
                continue
            found = {}
            for asset in all_assets:
                value = asset.get(key)
                if isinstance(value, str) and value.strip():
                    found.setdefault(" ".join(value.split()).lower(), " ".join(value.split()))
            options = sorted(found.values(), key=str.lower)
            if not options:
                print(f"There are no {key} values to filter by")
                continue

            print(f"\nExisting {key} options:")
            for number, option in enumerate(options, start=1):
                print(f"{number}. {option}")
            pick = input(f"Choose a {key} number (leave blank to remove this filter): ").strip()

            if pick == "":
                filters[key] = None
            elif pick.isdecimal() and 1 <= int(pick) <= len(options):
                filters[key] = options[int(pick) - 1]
            else:
                print("Invalid option")
                continue

        elif choice == "4":
            min_text = input("Enter minimum value (leave blank for no minimum): ").strip()
            max_text = input("Enter maximum value (leave blank for no maximum): ").strip()
            try:
                min_value = float(min_text) if min_text else None
                max_value = float(max_text) if max_text else None
            except ValueError:
                print("Values must be non-negative numbers")
                continue
            if any(value is not None and (not math.isfinite(value) or value < 0) for value in (min_value, max_value)):
                print("Values must be non-negative numbers")
                continue
            if min_value is not None and max_value is not None and min_value > max_value:
                print("Minimum value cannot be more than maximum value")
                continue
            filters["min_value"], filters["max_value"] = min_value, max_value

        elif choice == "5":
            filters = {key: None for key in filters}
            print("Filters cleared")
            continue

        else:
            print("Invalid option")
            continue

        results = filter_assets(**filters, file_path=file_path)
        if not isinstance(results, list):
            print("Unable to filter assets")
            continue
        if not results:
            print("No assets match the current filters.\nMatching assets: 0")
            continue

        header = f"{'ID':<6}{'Name':<25}{'Category':<20}{'Status':<14}{'Location':<16}{'Value':>12}"
        print(header)
        print("-" * len(header))
        for asset in results:
            value = asset.get("value")
            if type(value) in (int, float):
                value = f"{value:,.2f}"
            print(
                f"{str(asset.get('asset_id', 'N/A')):<6}"
                f"{str(asset.get('name', 'N/A')):<25}"
                f"{str(asset.get('category', 'N/A')):<20}"
                f"{str(asset.get('status', 'N/A')):<14}"
                f"{str(asset.get('location', 'N/A')):<16}"
                f"{str(value if value is not None else 'N/A'):>12}"
            )
        print(f"Matching assets: {len(results)}")


if __name__ == "__main__":
    filter_assets_menu()