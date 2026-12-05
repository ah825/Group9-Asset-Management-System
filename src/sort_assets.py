import json
import os
import tempfile
from pathlib import Path
from src.storage import PROJECT_ROOT


def sort_assets_by_id(file_path=None):
    #Allow other storage paths for testing
    if file_path is None:
        path = PROJECT_ROOT / "data" / "assets.json"
    else:
        path = Path(file_path)

    try:
        with path.open("r", encoding="utf-8") as file:
            data = json.load(file)

        #Valid storage structure before processing
        if not isinstance(data, dict):
            return False

        if not isinstance(data.get("assets"), list):
            return False

    except (OSError, ValueError):
        return False

    assets = data["assets"]

    if not assets:
        return True

    #Validate identifiers
    seen_ids = set()

    for asset in assets:
        if not isinstance(asset, dict):
            return False

        if "asset_id" not in asset:
            return False

        asset_id = asset["asset_id"]

        if type(asset_id) is not int or asset_id <= 0:
            return False

        if asset_id in seen_ids:
            return False

        seen_ids.add(asset_id)

    #sorting
    data["assets"] = sorted(assets, key=lambda asset: asset["asset_id"])

    #atomic replacement for if error occurs during writing
    temp_path = None

    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent, delete=False) as temp_file:
            temp_path = Path(temp_file.name)
            json.dump(data, temp_file, indent=4)

        os.replace(temp_path, path)
        return True

    except (OSError, ValueError, TypeError):
        return False

    finally:
        #temp file cleanup
        if temp_path is not None:
            try:
                temp_path.unlink(missing_ok=True)
            except (OSError):
                pass
