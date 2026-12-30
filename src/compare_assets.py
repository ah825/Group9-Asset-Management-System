import json
import math
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
COMPARE_FIELDS = ("name", "category", "status", "location", "value")


def compare_assets(first_id, second_id, file_path=None):
    # type is checked so True isnt treated as asset 1
    for asset_id in (first_id, second_id):
        if type(asset_id) is not int or asset_id <= 0:
            return False
    if first_id == second_id:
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

    first = None
    second = None

    for asset in assets:
        if not isinstance(asset, dict) or type(asset.get("asset_id")) is not int:
            continue
        if first is None and asset["asset_id"] == first_id:
            first = asset
        elif second is None and asset["asset_id"] == second_id:
            second = asset

    # ids that dont exist are returned so the menu can show which ones
    missing = []
    if first is None:
        missing.append(first_id)
    if second is None:
        missing.append(second_id)
    if missing:
        return missing, [], None

    details = []
    for field in COMPARE_FIELDS:
        first_detail = first.get(field)
        second_detail = second.get(field)
        # spaces and capitals are ignored when both details are text
        if isinstance(first_detail, str) and isinstance(second_detail, str):
            same = "".join(first_detail.split()).lower() == "".join(second_detail.split()).lower()
        else:
            same = first_detail == second_detail
        details.append((field, first_detail, second_detail, same))

    # there is only a difference when both values are valid
    for value in (first.get("value"), second.get("value")):
        if type(value) not in (int, float) or not math.isfinite(value) or value < 0:
            return missing, details, None

    return missing, details, round(abs(first["value"] - second["value"]), 2)