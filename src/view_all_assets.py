import json
import math
from pathlib import Path

from src.organise_categories import organise_categories

PROJECT_ROOT = Path(__file__).resolve().parent.parent
FIELDS = ("asset_id", "name", "category", "value", "status", "location")


def view_all_assets(sort_by="asset_id", descending=False, file_path=None):
    if sort_by not in FIELDS or not isinstance(descending, bool):
        return False

    if file_path is not None and not isinstance(file_path, (str, Path)):
        return False

    if file_path is None:
        path = PROJECT_ROOT / "data" / "assets.json"
    else:
        path = Path(file_path)

    # ValueError covers invalid json and files that arent utf-8
    try:
        with path.open("r", encoding="utf-8") as file:
            data = json.load(file)
    except (OSError, ValueError):
        return False

    if not isinstance(data, dict):
        return False
    assets = data.get("assets")
    if not isinstance(assets, list):
        return False

    sortable = []
    unsortable = []

    for asset in assets:
        if not isinstance(asset, dict):
            continue

        value = asset.get(sort_by)
        if sort_by in ("asset_id", "value"):
            if type(value) in (int, float) and math.isfinite(value):
                sortable.append((value, asset))
            else:
                unsortable.append(asset)
        elif isinstance(value, str) and value.strip():
            sortable.append((value.strip().lower(), asset))
        else:
            unsortable.append(asset)

    sortable.sort(key=lambda pair: pair[0], reverse=descending)

    # assets with a missing or invalid value go at the end
    return [pair[1] for pair in sortable] + unsortable