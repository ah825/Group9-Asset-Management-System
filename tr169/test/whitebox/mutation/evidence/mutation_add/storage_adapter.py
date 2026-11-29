from safe_runner import random_add_asset as safe_add_asset


def random_add_asset(
    asset_id: str,
    name: str,
    category: str,
    value: str,
    status: str,
    location: str
) -> bool:

    return safe_add_asset(
        asset_id, name, category,
        value, status, location
    )