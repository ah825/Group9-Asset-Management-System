import math
def calculate_category_values(assets):

    if not isinstance(assets, list):
        return None

    if not assets:
        return {}

    category_values = {}

    #validate each asset first
    for asset in assets:
        if not isinstance(asset, dict):
            return None

        if "category" not in asset or "value" not in asset:
            return None

        category = asset["category"]
        value = asset["value"]

        if not isinstance(category, str) or not category.strip():
            return None

        if type(value) not in (int, float):
            return None

        if not math.isfinite(value) or value < 0:
            return None

        #normalise categories
        category = category.strip().lower()


        #initialise calucations for new categories
        if category not in category_values:
            category_values[category] = {
                "total": 0.0,
                "count": 0
            }

        category_values[category]["total"] += value
        category_values[category]["count"] += 1


    #calculate average
    for category in category_values:
        total = category_values[category]["total"]
        count = category_values[category]["count"]

        category_values[category] = {
            "total": round(total, 2),
            "average": round(total / count, 2),
        }

    return category_values

