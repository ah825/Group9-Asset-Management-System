import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent


def page_assets(page, page_size, file_path=None):
    # type is used because True would count as 1 with isinstance
    if type(page) is not int or page < 1:
        return False

    if type(page_size) is not int or page_size < 1:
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

    records = []
    for asset in assets:
        if isinstance(asset, dict):
            records.append(asset)

    if not records:
        return [], 0

    # rounded up so the last page still counts when it isnt full
    pages = (len(records) + page_size - 1) // page_size

    # None means the page doesnt exist, False means something went wrong
    if page > pages:
        return None

    start = (page - 1) * page_size
    return records[start:start + page_size], pages


def page_assets_menu(file_path=None):
    print("\n Page Through Assets")

    while True:
        answer = input("\nEnter how many assets to show on each page (or press Enter to go back): ").strip()
        if answer == "":
            return True

        # anything that isnt a whole number is treated as 0 so it gets the same message
        try:
            page_size = int(answer)
        except ValueError:
            page_size = 0
        if page_size >= 1:
            break
        print("Enter a whole number of at least 1")

    page = 1
    while True:
        results = page_assets(page, page_size, file_path)
        if not isinstance(results, tuple):
            print("Unable to load assets")
            return False

        shown, pages = results
        if pages == 0:
            print("There are no assets to view")
            return True

        header = f"{'ID':<6}{'Name':<25}{'Category':<20}{'Status':<14}{'Location':<16}{'Value':>12}"
        print(f"\n{header}")
        print("-" * len(header))
        for asset in shown:
            print(
                f"{str(asset.get('asset_id', 'N/A')):<6}"
                f"{str(asset.get('name', 'N/A')):<25}"
                f"{str(asset.get('category', 'N/A')):<20}"
                f"{str(asset.get('status', 'N/A')):<14}"
                f"{str(asset.get('location', 'N/A')):<16}"
                f"{str(asset.get('value', 'N/A')):>12}"
            )
        print(f"Page {page} of {pages}")

        print("\n1. Next page")
        print("2. Previous page")
        print("3. Go to a page")
        choice = input("Choose an option (or press Enter to go back): ").strip()

        if choice == "":
            return True

        if choice == "1":
            if page == pages:
                print("You are already on the last page")
            else:
                page += 1

        elif choice == "2":
            if page == 1:
                print("You are already on the first page")
            else:
                page -= 1

        elif choice == "3":
            try:
                new_page = int(input(f"Enter a page number from 1 to {pages}: "))
            except ValueError:
                new_page = 0
            if 1 <= new_page <= pages:
                page = new_page
            else:
                print("That page does not exist")

        else:
            print("Invalid option")


if __name__ == "__main__":
    page_assets_menu()