import json
import random
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent


def pick_assets(count, location=None, file_path=None):
    # type is used because True would count as 1 with isinstance
    if type(count) is not int or count < 1:
        return False

    if location is not None and (not isinstance(location, str) or location.strip() == ""):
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

    available = []
    for asset in assets:
        if not isinstance(asset, dict):
            continue

        # retired assets are not in use anymore so they are skipped
        status = asset.get("status")
        if isinstance(status, str) and "".join(status.split()).lower() == "retired":
            continue

        # spaces and capitals are ignored
        if location is not None:
            actual = asset.get("location")
            if not isinstance(actual, str):
                continue
            if "".join(actual.split()).lower() != "".join(location.split()).lower():
                continue

        available.append(asset)

    # sample never picks the same asset twice, all of them are picked if there are fewer than count
    return random.sample(available, min(count, len(available)))