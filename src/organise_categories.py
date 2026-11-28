import json
from json import JSONDecodeError
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

def organise_categories(category, file_path=None):
    if category == '':
        return False

    # Strip any spaces and make it all lowercase
    category = category.replace(' ', '').lower()

    # Project root folder so it can run anywhere
    if file_path is None:
        path = f"{PROJECT_ROOT}/data/assets.json"
    else:
        path = file_path

    # Read all the assets from the file
    try:
        with open(path, 'r') as file:
            data = json.load(file)
            assets = data.get('assets')
            organised_assets = []

            for asset in assets:
                asset_category = asset.get('category').replace(' ', '').lower()
                if asset_category == category:
                    organised_assets.append(asset)

            return organised_assets
    except FileNotFoundError:
        return False
    except JSONDecodeError:
        return False

print(organise_categories('Electronics'))