import csv
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
EXPORT_FIELDS = ("asset_id", "name", "category", "value", "status", "location")
INVALID_CHARACTERS = '<>:"/\\|?*'


def export_assets(file_name, fields=None, replace=False, file_path=None):
    if not isinstance(file_name, str) or any(character in INVALID_CHARACTERS for character in file_name):
        return False
    # .csv is taken off here so it is never added twice
    name = file_name.strip()
    if name.lower().endswith(".csv"):
        name = name[:-4].strip()
    if name == "":
        return False

    if fields is None:
        fields = EXPORT_FIELDS
    if not isinstance(fields, (list, tuple)) or len(fields) == 0:
        return False
    chosen = []
    for field in fields:
        if field not in EXPORT_FIELDS or field in chosen:
            return False
        chosen.append(field)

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

    # details that are missing are left blank
    rows = []
    for asset in assets:
        if isinstance(asset, dict):
            rows.append([asset[field] if asset.get(field) is not None else "" for field in chosen])

    # the csv is saved in the same folder as the assets, no file is made when there is nothing to export
    export_path = path.parent / f"{name}.csv"
    if not rows:
        return 0, export_path

    # x only makes new files, so None is returned if the file is already there and the menu can ask first
    # utf-8-sig is used so excel shows symbols and accents properly
    try:
        with export_path.open("w" if replace else "x", newline="", encoding="utf-8-sig") as file:
            writer = csv.writer(file)
            writer.writerow(chosen)
            writer.writerows(rows)
    except FileExistsError:
        return None
    except (OSError, ValueError):
        return False

    return len(rows), export_path


def export_assets_menu(file_path=None):
    print("\n Export Assets to CSV")

    while True:
        file_name = input("\nEnter a name for the CSV file (or press Enter to go back): ").strip()
        if file_name == "":
            return True
        if file_name.lower() == ".csv" or any(character in INVALID_CHARACTERS for character in file_name):
            print(f"File name cannot be blank or contain any of {INVALID_CHARACTERS}")
            continue

        print(f"Details: {', '.join(EXPORT_FIELDS)}")
        answer = input("Enter the details to include, separated by commas (or press Enter for all): ").strip()
        fields = None
        if answer != "":
            fields = ["_".join(field.lower().split()) for field in answer.split(",")]
            if any(field not in EXPORT_FIELDS for field in fields) or len(set(fields)) != len(fields):
                print("Details must be from the list and only entered once")
                continue

        results = export_assets(file_name, fields, False, file_path)
        if results is None:
            if input("That file already exists, replace it? (y/n): ").strip().lower() not in ("y", "yes"):
                print("Export cancelled")
                continue
            results = export_assets(file_name, fields, True, file_path)

        if not isinstance(results, tuple):
            print("Unable to load assets or save the file")
            return False

        count, export_path = results
        if count == 0:
            print("No assets to export")
        else:
            print(f"Assets exported: {count}")
            print(f"Saved to: {export_path}")


if __name__ == "__main__":
    export_assets_menu()