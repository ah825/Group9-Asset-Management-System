import json
import math
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
COMPARE_FIELDS = ("name", "category", "status", "location", "value")


def compare_assets(first_id, second_id, file_path=None):
    # type is checked so True isnt treated as asset 1
    for asset_id in (first_id, second_id):
        if type(asset_id) is not int or asset_id <= 0:
            return False
    if first_id == second_id:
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

    first = None
    second = None

    for asset in assets:
        if not isinstance(asset, dict) or type(asset.get("asset_id")) is not int:
            continue
        if first is None and asset["asset_id"] == first_id:
            first = asset
        elif second is None and asset["asset_id"] == second_id:
            second = asset

    # ids that dont exist are returned so the menu can show which ones
    missing = []
    if first is None:
        missing.append(first_id)
    if second is None:
        missing.append(second_id)
    if missing:
        return missing, [], None

    details = []
    for field in COMPARE_FIELDS:
        first_detail = first.get(field)
        second_detail = second.get(field)
        # spaces and capitals are ignored when both details are text
        if isinstance(first_detail, str) and isinstance(second_detail, str):
            same = "".join(first_detail.split()).lower() == "".join(second_detail.split()).lower()
        else:
            same = first_detail == second_detail
        details.append((field, first_detail, second_detail, same))

    # there is only a difference when both values are valid
    for value in (first.get("value"), second.get("value")):
        if type(value) not in (int, float) or not math.isfinite(value) or value < 0:
            return missing, details, None

    return missing, details, round(abs(first["value"] - second["value"]), 2)


def compare_assets_menu(file_path=None):
    print("\n Compare Two Assets")

    while True:
        first = input("\nEnter the first asset id (or press Enter to go back): ").strip()
        if first == "":
            return True
        second = input("Enter the second asset id: ").strip()

        if not first.isdecimal() or not second.isdecimal() or int(first) <= 0 or int(second) <= 0:
            print("Asset ids must be positive whole numbers")
            continue
        if int(first) == int(second):
            print("Enter two different asset ids")
            continue

        results = compare_assets(int(first), int(second), file_path)
        if not isinstance(results, tuple):
            print("Unable to load assets")
            return False

        missing, details, difference = results
        if missing:
            for asset_id in missing:
                print(f"No asset found with id {asset_id}")
            continue

        header = f"{'Detail':<12}{f'Asset {int(first)}':<25}{f'Asset {int(second)}':<25}{'Result':<9}"
        print(f"\n{header}")
        print("-" * len(header))
        for field, first_detail, second_detail, same in details:
            print(
                f"{field.capitalize():<12}"
                f"{str(first_detail if first_detail is not None else 'N/A'):<25}"
                f"{str(second_detail if second_detail is not None else 'N/A'):<25}"
                f"{'Same' if same else 'Different'}"
            )

        if difference is None:
            print("Difference in value: N/A")
        else:
            print(f"Difference in value: {difference:,.2f}")


if __name__ == "__main__":
    compare_assets_menu()