import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent


def page_assets(page, page_size, file_path=None):
    # type is used because True would count as 1 with isinstance
    if type(page) is not int or page < 1:
        return False

    if type(page_size) is not int or page_size < 1:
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

    records = []
    for asset in assets:
        if isinstance(asset, dict):
            records.append(asset)

    if not records:
        return [], 0

    # rounded up so the last page still counts when it isnt full
    pages = (len(records) + page_size - 1) // page_size

    # None means the page doesnt exist, False means something went wrong
    if page > pages:
        return None

    start = (page - 1) * page_size
    return records[start:start + page_size], pages