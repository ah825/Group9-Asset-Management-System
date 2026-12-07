import json
from json import JSONDecodeError
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent


def clean(text):
    # Remove all spaces/tabs and capital letters, so "Dell Laptop" and " dell  laptop " match
    return ''.join(text.split()).lower()


def find_duplicate_assets(file_path=None):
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
    # Missing file, or the path is a folder
    except OSError:
        return False
    # File is not valid JSON
    except JSONDecodeError:
        return False

    # File must be an object with an assets list
    if not isinstance(data, dict):
        return False
    assets = data.get('assets')
    if not isinstance(assets, list):
        return False

    # Group the assets that have the same name, category and location
    groups = {}
    for asset in assets:
        # Skip anything that isn't a proper asset
        if not isinstance(asset, dict):
            continue

        name = asset.get('name')
        category = asset.get('category')
        location = asset.get('location')

        # Skip records where the name, category or location isn't text
        if not isinstance(name, str) or not isinstance(category, str) or not isinstance(location, str):
            continue

        key = (clean(name), clean(category), clean(location))

        # Skip records where any of the three is blank
        if '' in key:
            continue

        # Add the asset to its group, or start a new group
        if key in groups:
            groups[key].append(asset)
        else:
            groups[key] = [asset]

    # Only groups with more than one asset are duplicates
    duplicates = []
    for group in groups.values():
        if len(group) > 1:
            duplicates.append(group)

    return duplicates