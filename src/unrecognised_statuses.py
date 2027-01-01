import json
from json import JSONDecodeError
from pathlib import Path

from src.asset_status import standardise_status

PROJECT_ROOT = Path(__file__).resolve().parent.parent


def find_unrecognised_statuses(file_path=None):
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

    unrecognised = []
    for asset in assets:
        # Skip anything that isn't a proper asset
        if not isinstance(asset, dict):
            continue

        status = asset.get('status')

        # Skip records with no status, or a status that isn't text
        if not isinstance(status, str):
            continue

        # standardise_status returns False for anything that isn't one of the standard statuses
        if standardise_status(status) is False:
            unrecognised.append(asset)

    return unrecognised