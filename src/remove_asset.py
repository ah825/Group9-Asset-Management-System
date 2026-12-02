import json
from pathlib import Path
import os
import tempfile
from src.storage import validate_asset

PROJECT_ROOT = Path(__file__).resolve().parent.parent

def remove_asset(assetId, file_path=None):
    # ID must be a positive whole number (not True/False)
    if type(assetId) is not int or assetId <= 0:
        return False

    if file_path is None:
        path = f'{PROJECT_ROOT}/data/assets.json'
    else:
        path = Path(file_path)

    # Read the assets and delete the one that matches the id passed in
    try:
        with open(path, 'r') as file:
            assets = (json.load(file)).get('assets')

            found_asset = False
            for index, item in enumerate(assets):
                if item['asset_id'] == assetId:
                    assets.pop(index)
                    found_asset = True
                    break

            if not found_asset:
                return False
    # Missing file, folder path, invalid JSON, or wrong file/record structure
    except (OSError, json.decoder.JSONDecodeError, AttributeError, TypeError, KeyError):
        return False

    temp_path = None

    # Write to a temporary file path, then replace the original file with it
    try:
        with tempfile.NamedTemporaryFile(
            mode='w',
            dir=Path(path).parent,
            delete=False
        ) as temp_file:
            temp_path = Path(temp_file.name)
            json.dump({'assets': assets}, temp_file, indent=4)

        os.replace(temp_path, path)
        return True
    # Writing failed
    except (OSError, TypeError, ValueError):
        return False
    # Remove the temp file if it was left behind
    finally:
        if temp_path is not None:
            try:
                temp_path.unlink(missing_ok=True)
            except OSError:
                pass