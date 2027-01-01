import json
import random
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent


def pick_assets(count, location=None, file_path=None):
    # type is used because True would count as 1 with isinstance
    if type(count) is not int or count < 1:
        return False

    if location is not None and (not isinstance(location, str) or location.strip() == ""):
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

    available = []
    for asset in assets:
        if not isinstance(asset, dict):
            continue

        # retired assets are not in use anymore so they are skipped
        status = asset.get("status")
        if isinstance(status, str) and "".join(status.split()).lower() == "retired":
            continue

        # spaces and capitals are ignored
        if location is not None:
            actual = asset.get("location")
            if not isinstance(actual, str):
                continue
            if "".join(actual.split()).lower() != "".join(location.split()).lower():
                continue

        available.append(asset)

    # sample never picks the same asset twice, all of them are picked if there are fewer than count
    return random.sample(available, min(count, len(available)))


def pick_assets_menu(file_path=None):
    print("\n Pick Assets for Audit")

    while True:
        answer = input("\nEnter how many assets to pick (or press Enter to go back): ").strip()
        if answer == "":
            return True

        # anything that isnt a whole number is treated as 0 so it gets the same message
        try:
            count = int(answer)
        except ValueError:
            count = 0
        if count < 1:
            print("Enter a whole number of at least 1")
            continue

        location = input("Enter a location (or press Enter for all locations): ").strip()
        if location == "":
            location = None

        picked = pick_assets(count, location, file_path)
        if not isinstance(picked, list):
            print("Unable to load assets")
            return False

        if not picked:
            if location is None:
                print("No assets to pick from")
            else:
                print(f"No assets to pick from in '{location}'")
            continue

        if len(picked) < count:
            print(f"You asked for {count} but only {len(picked)} could be picked")

        header = f"{'ID':<6}{'Name':<25}{'Category':<20}{'Status':<14}{'Location':<16}"
        print(f"\nAssets to check: {len(picked)}")
        print(header)
        print("-" * len(header))
        for asset in picked:
            print(
                f"{str(asset.get('asset_id', 'N/A')):<6}"
                f"{str(asset.get('name', 'N/A')):<25}"
                f"{str(asset.get('category', 'N/A')):<20}"
                f"{str(asset.get('status', 'N/A')):<14}"
                f"{str(asset.get('location', 'N/A')):<16}"
            )


if __name__ == "__main__":
    pick_assets_menu()