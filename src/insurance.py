from src.storage import validate_asset

# Yearly insurance rate for each category (share of the asset's value)
CATEGORY_RATES = [("Electronics", 0.05), ("Vehicles", 0.08), ("Property", 0.01)]
# Rate for any other category
DEFAULT_RATE = 0.03
# 10% off while an asset is in repair
REPAIR_DISCOUNT = 0.10
# Lowest yearly cost for an asset worth more than £0
MINIMUM_CHARGE = 10.0


def clean(text):
    # Remove all spaces/tabs and capital letters, so "In Repair" and " in  repair " match
    return ''.join(text.split()).lower()


def calculate_insurance_cost(asset):
    # Asset must pass the same checks as a saved asset
    valid, error = validate_asset(asset)
    if not valid:
        return False

    status = clean(asset['status'])

    # Retired assets are not insured
    if status == 'retired':
        return 0.0

    # Find the rate for the asset's category, or keep the default rate
    rate = DEFAULT_RATE
    for category, category_rate in CATEGORY_RATES:
        if clean(category) == clean(asset['category']):
            rate = category_rate
            break

    cost = asset['value'] * rate

    # Discount while the asset is being repaired
    if status == 'inrepair':
        cost = cost * (1 - REPAIR_DISCOUNT)

    # Any asset worth something costs at least the minimum charge
    if asset['value'] > 0 and cost < MINIMUM_CHARGE:
        cost = MINIMUM_CHARGE

    return round(cost, 2)