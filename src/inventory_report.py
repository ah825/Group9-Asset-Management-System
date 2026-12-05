def generate_inventory_report(assets):
    #None if invalid data
    if not isinstance(assets, list):
        return None

    if not assets:
        return 0, {}

    category_counts = {}

    #Validate each asset
    for asset in assets:
        if not isinstance(asset, dict):
            return None

        if "category" not in asset:
            return None

        category = asset["category"]

        if not isinstance(category, str):
            return None

        if not category.strip():
            return None

        #Normalise categories
        category = category.strip().lower()

        if category in category_counts:
            category_counts[category] += 1
        else:
            category_counts[category] = 1

    return len(assets), category_counts
