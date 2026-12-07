import json
from json import JSONDecodeError
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent


def find_available_ids(file_path=None):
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

    # Collect every ID that is already used
    used_ids = set()
    for asset in assets:
        # Skip anything that isn't a proper asset
        if not isinstance(asset, dict):
            continue

        # ID must be a positive whole number (not True/False), the same rule as validate_asset
        asset_id = asset.get('asset_id')
        if type(asset_id) is not int or asset_id <= 0:
            continue

        used_ids.add(asset_id)

    # No valid IDs in the file, so there is no highest ID to count up to
    if len(used_ids) == 0:
        return []

    # Every number from 1 up to the highest ID that no asset is using
    available_ids = []
    for number in range(1, max(used_ids) + 1):
        if number not in used_ids:
            available_ids.append(number)

    return available_ids