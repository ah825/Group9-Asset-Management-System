import json
from json import JSONDecodeError
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

def organise_categories(category, file_path=None):
    # Category must be text and not empty or just spaces
    if not isinstance(category, str) or category.strip() == '':
        return False

    # Strip any spaces and make it all lowercase
    category = category.replace(' ', '').lower()

    # File path must be text or a Path
    if file_path is not None and not isinstance(file_path, (str, Path)):
        return False

    # Project root folder so it can run anywhere
    if file_path is None:
        path = f"{PROJECT_ROOT}/data/assets.json"
    else:
        path = file_path

    # Read all the assets from the file
    try:
        with open(path, 'r') as file:
            data = json.load(file)

            # File must be an object with an assets list
            if not isinstance(data, dict):
                return False
            assets = data.get('assets')
            if not isinstance(assets, list):
                return False

            organised_assets = []

            for asset in assets:
                # Skip anything that isn't a proper asset with a text category
                if not isinstance(asset, dict):
                    continue
                asset_category = asset.get('category')
                if not isinstance(asset_category, str):
                    continue

                asset_category = asset_category.replace(' ', '').lower()
                if asset_category == category:
                    organised_assets.append(asset)

            return organised_assets
    # Missing file, or the path is a folder
    except OSError:
        return False
    except JSONDecodeError:
        return False

if __name__ == "__main__":
    print(organise_categories('Electronics'))