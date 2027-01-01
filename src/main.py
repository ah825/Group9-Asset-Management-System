from src.asset_status import standardise_status
from src.available_ids import find_available_ids
from src.category_values import calculate_category_values
from src.compare_assets import compare_assets_menu
from src.currency import convert_value
from src.edit_asset import edit_asset
from src.export_assets import export_assets_menu
from src.filter_assets import filter_assets_menu
from src.find_duplicates import find_duplicate_assets
from src.highest_lowest_assets import highest_lowest_assets_menu
from src.insurance import calculate_insurance_cost
from src.inventory_report import generate_inventory_report
from src.location_values import calculate_location_values
from src.organise_categories import organise_categories
from src.page_assets import page_assets_menu
from src.pick_assets import pick_assets_menu
from src.remove_asset import remove_asset
from src.replacement_budget import calculate_replacement_budget
from src.search_assets import search_assets_menu
from src.sort_assets import sort_assets_by_id
from src.storage import add_asset, init_storage
from src.unrecognised_statuses import find_unrecognised_statuses
from src.values import calculate_asset_values
from src.view_all_assets import view_all_assets, view_all_assets_menu


def run_feature(name, file_path=None):
    # add_asset always saves to the real file because it has no file path
    if name == "Add an asset":
        return add_asset()

    assets = view_all_assets(file_path=file_path)
    if not isinstance(assets, list):
        return False

    # these features all work on one asset so it is found first
    if name in ("Edit an asset", "Remove an asset", "Convert an asset value", "Calculate insurance cost"):
        asset_id = input("Enter the asset id: ").strip()
        asset = None
        for record in assets:
            if str(record.get("asset_id")) == asset_id:
                asset = record
                break
        if asset is None:
            return "No asset has that id"

        if name == "Edit an asset":
            changed = dict(asset)
            for field in ("name", "category", "value", "status", "location"):
                answer = input(f"Enter the {field} (or press Enter to keep {asset.get(field)}): ").strip()
                if answer == "":
                    continue
                if field == "value":
                    try:
                        answer = float(answer)
                    except ValueError:
                        return False
                changed[field] = answer
            return edit_asset(changed, file_path)

        if name == "Remove an asset":
            answer = input(f"Are you sure you want to remove {asset.get('name')}? (y/n): ")
            if answer.strip().lower() not in ("y", "yes"):
                return "The asset was not removed"
            return remove_asset(asset["asset_id"], file_path)

        if name == "Convert an asset value":
            return convert_value(asset.get("value"), input("Enter the currency (USD, EUR or JPY): "))

        return calculate_insurance_cost(asset)

    if name == "View assets by category":
        return organise_categories(input("Enter the category: "), file_path)

    if name == "Sort saved assets by id":
        return sort_assets_by_id(file_path)

    if name == "Standardise a status":
        return standardise_status(input("Enter the status: "))

    if name == "Find duplicate assets":
        return [asset for group in find_duplicate_assets(file_path) for asset in group]

    if name == "Find available ids":
        return find_available_ids(file_path)

    if name == "Find unrecognised statuses":
        return find_unrecognised_statuses(file_path)

    if name == "Inventory report":
        report = generate_inventory_report(assets)
        if report is None:
            return False
        return {"total assets": report[0], **report[1]}

    if name == "Total and average value":
        values = calculate_asset_values(assets)
        if values is None:
            return False
        return {"total": f"{values[0]:,.2f}", "average": f"{values[1]:,.2f}"}

    if name == "Value by category":
        values = calculate_category_values(assets)
        if values is None:
            return False
        return {category: f"total {value['total']:,.2f}, average {value['average']:,.2f}"
                for category, value in values.items()}

    if name == "Value by location":
        return calculate_location_values(assets)

    if name == "Replacement budget":
        ids = input("Enter the asset ids, separated by commas: ")
        percentage = input("Enter the contingency percentage (or press Enter for 0): ").strip()
        try:
            return calculate_replacement_budget(assets, [int(number) for number in ids.split(",")],
                                                float(percentage or 0))
        except ValueError:
            return False

    return False


# None means the feature has no menu of its own so run_feature is used
FEATURES = {
    "Add an asset": None,
    "Edit an asset": None,
    "Remove an asset": None,
    "View all assets": view_all_assets_menu,
    "View assets by category": None,
    "Page through assets": page_assets_menu,
    "Filter assets": filter_assets_menu,
    "Search assets": search_assets_menu,
    "Sort saved assets by id": None,
    "Compare two assets": compare_assets_menu,
    "Highest and lowest value assets": highest_lowest_assets_menu,
    "Pick assets for audit": pick_assets_menu,
    "Export assets to CSV": export_assets_menu,
    "Find duplicate assets": None,
    "Find available ids": None,
    "Find unrecognised statuses": None,
    "Standardise a status": None,
    "Inventory report": None,
    "Total and average value": None,
    "Value by category": None,
    "Value by location": None,
    "Convert an asset value": None,
    "Calculate insurance cost": None,
    "Replacement budget": None,
}


def main_menu(file_path=None):
    if not init_storage(file_path):
        print("Unable to set up the storage file")
        return False

    names = list(FEATURES)
    while True:
        print("\n Asset Management System")
        for number, name in enumerate(names, start=1):
            print(f"{number}. {name}")
        print("0. Exit")

        # anything that isnt a whole number is treated as -1 so it gets the same message
        try:
            choice = int(input("Choose a feature: "))
        except ValueError:
            choice = -1

        if choice == 0:
            answer = input("Are you sure you want to exit? (y/n): ")
            if answer.strip().lower() in ("y", "yes"):
                print("Goodbye")
                return True
            continue

        if not 1 <= choice <= len(names):
            print("Choose a number from the menu")
            continue

        name = names[choice - 1]
        # any error is caught here so a feature cant close the program
        try:
            if FEATURES[name] is not None:
                FEATURES[name](file_path)
                continue
            print(f"\n {name}")
            result = run_feature(name, file_path)
        except Exception as error:
            result = f"Something went wrong: {error}"

        if result is None or result is False:
            print("Unable to do that, check your answers and the saved assets")
        elif result is True:
            print("Done")
        elif isinstance(result, str):
            print(result)
        elif isinstance(result, float):
            print(f"{result:,.2f}")
        elif not result:
            print("There is nothing to show")
        elif isinstance(result, dict):
            for key, value in result.items():
                print(f"{key.replace('_', ' ')}: {value}")
        elif isinstance(result[0], dict):
            header = f"{'ID':<6}{'Name':<25}{'Category':<20}{'Status':<14}{'Location':<16}{'Value':>12}"
            print(header)
            print("-" * len(header))
            for asset in result:
                print(
                    f"{str(asset.get('asset_id', 'N/A')):<6}"
                    f"{str(asset.get('name', 'N/A')):<25}"
                    f"{str(asset.get('category', 'N/A')):<20}"
                    f"{str(asset.get('status', 'N/A')):<14}"
                    f"{str(asset.get('location', 'N/A')):<16}"
                    f"{str(asset.get('value', 'N/A')):>12}"
                )
        else:
            print(", ".join(str(number) for number in result))
        input("\nPress Enter to go back to the main menu")


if __name__ == "__main__":
    main_menu()