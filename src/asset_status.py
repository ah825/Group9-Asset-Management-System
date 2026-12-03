# The only statuses an asset can have, written in their standard form
VALID_STATUSES = ["Available", "In Use", "In Repair", "Retired"]


def standardise_status(status):
    # Status must be text (rejects numbers, None, lists, True/False etc.)
    if not isinstance(status, str):
        return False

    # Remove all spaces/tabs and ignore capital letters, so "in use", " IN USE " and "inuse" all match
    cleaned = ''.join(status.split()).lower()

    # Status was empty or only spaces
    if cleaned == '':
        return False

    # Compare with each allowed status, cleaned the same way
    for valid_status in VALID_STATUSES:
        if ''.join(valid_status.split()).lower() == cleaned:
            return valid_status

    # Not one of the allowed statuses
    return False