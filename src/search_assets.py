import json
import math
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
SEARCH_FIELDS = ("name", "asset_id")


def search_assets(query, search_by="name", file_path=None):
    if search_by not in SEARCH_FIELDS:
        return False
    if not isinstance(query, str) or query.strip() == "":
        return False

    # an id has to be a positive whole number, a name can be any part of the name
    if search_by == "asset_id":
        if not query.strip().isdecimal() or int(query) <= 0:
            return False
        wanted = int(query)
    else:
        wanted = " ".join(query.split()).lower()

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

    found = []

    for asset in assets:
        if not isinstance(asset, dict):
            continue

        actual = asset.get(search_by)
        if search_by == "asset_id":
            # type is checked so True isnt treated as asset 1
            if type(actual) is int and actual == wanted:
                found.append(asset)
        elif isinstance(actual, str) and wanted in " ".join(actual.split()).lower():
            found.append(asset)

    return found