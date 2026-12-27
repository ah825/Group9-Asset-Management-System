import math

def calculate_location_values(assets):

    if not isinstance(assets, list):
        return None

    if not assets:
        return {}

    location_values = {}

    #validate each asset
    for asset in assets:
        if not isinstance(asset, dict):
            return None

        if "location" not in asset or "value" not in asset:
            return None

        location = asset["location"]
        value = asset["value"]

        if not isinstance(location, str) or not location.strip():
            return None

        if type(value) not in (int, float):
            return None

        if not math.isfinite(value) or value < 0:
            return None

        #normalise names
        location = location.strip().lower()

        #initialise new names
        if location not in location_values:
            location_values[location] = 0.0

        location_values[location] += value

    #round totals after all values accumulated
    for location in location_values:
        location_values[location] = round(location_values[location], 2)

    return location_values
