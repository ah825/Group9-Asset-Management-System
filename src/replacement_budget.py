import math

def calculate_replacement_budget(assets, asset_ids, contingency_percentage=0):
    #validate input types
    if not isinstance(assets, list):
        return None

    if not isinstance(asset_ids, list):
        return None

    #validate contingency percentage
    if type(contingency_percentage) not in (int, float):
        return None

    if not 0 <= contingency_percentage <= 100:
        return None

    #validate ids
    selected_ids = set()

    for asset_id in asset_ids:
        if type(asset_id) is not int or asset_id < 0:
            return None

        if asset_id in selected_ids:
            return None

        selected_ids.add(asset_id)


    #build lookup dict
    asset_lookup = {}
    for asset in assets:
        if not isinstance(asset, dict):
            return None

        if "asset_id" not in asset or "value" not in asset:
            return None

        asset_id = asset["asset_id"]
        value = asset["value"]

        if type(asset_id) is not int or asset_id <= 0:
            return None

        if asset_id in asset_lookup:
            return None

        if type(value) not in (int, float):
            return None

        try:
            if not math.isfinite(value) or value < 0:
                return None

        except OverflowError:
            return None

        asset_lookup[asset_id] = value

    #calculate replacement cost
    base_cost = 0.0

    for asset_id in asset_ids:
        if asset_id not in asset_lookup:
            return None

        base_cost += asset_lookup[asset_id]

    #calculate contingency and final budget
    contingency_cost = base_cost * (contingency_percentage / 100)
    total_budget = base_cost + contingency_cost

    if not math.isfinite(total_budget):
        return None

    return {
        "replacement_count": len(selected_ids),
        "base_cost": round(base_cost, 2),
        "contingency_cost": round(contingency_cost, 2),
        "total_budget": round(total_budget, 2),
    }

if __name__ == "__main__":
    assets = [
        {"asset_id": 1, "value": 1000},
        {"asset_id": 2, "value": 300},
        {"asset_id": 3, "value": 500},
        {"asset_id": 4, "value": 2000}
    ]

    print(calculate_replacement_budget(assets, [1, 3], 10))
    print(calculate_replacement_budget(assets, [1, 3]))
    print(calculate_replacement_budget(assets, [], 10))
    print(calculate_replacement_budget(assets, [1, 1], 10))
    print(calculate_replacement_budget(assets, [5], 10))


