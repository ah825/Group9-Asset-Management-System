import math

def calculate_asset_values(assets):
    if not isinstance(assets, list):
        return None

    if not assets:
        return 0.0, 0.0

    total = 0.0

    for asset in assets:
        if not isinstance(asset, dict):
            return None

        if "value" not in asset:
            return None

        value = asset["value"]

        if type(value) not in (int, float):
            return None

        if not math.isfinite(value) or value < 0:
            return None

        total += value

    average = total / len(assets)

    return total, average
