import json
from pathlib import Path


def organise_categories():
    category = input('Enter the category of assets you would like to see: ')

    # Strip any spaces and make it all lowercase
    category = category.replace(' ', '').lower()

    # Project root folder so it can run anywhere
    PROJECT_ROOT = Path(__file__).resolve().parent.parent
    file_path = f"{PROJECT_ROOT}/data/assets.json"

    # Read all the assets from the file
    with open(file_path, 'r') as file:
        data = json.load(file)
        assets = data.get('assets')
        organised_assets = []
        for asset in assets:
            asset_category = asset.get('category').lower()
            if asset_category == category:
                organised_assets.append(asset)
        if len(organised_assets) == 0:
            print('No assets matches this category')
            return
        else:
            print(organised_assets)
            return

organise_categories()