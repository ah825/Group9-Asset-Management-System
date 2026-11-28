import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

def organise_categories(category):
    file_path = f"{PROJECT_ROOT}/data/assets.json"

    with open(file_path, 'r') as file:
        data = json.load(file)
        assets = data.get('assets')
        organised_assets = []
        for asset in assets:
            asset_category = asset.get('category')
            if asset_category == category:
                organised_assets.append(asset)
        return organised_assets

print(organise_categories('Electronics'))