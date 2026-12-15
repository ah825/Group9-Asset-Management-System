import math

# Fixed example exchange rates: 1 GBP = this many of each currency
EXCHANGE_RATES = [("USD", 1.27), ("EUR", 1.17), ("JPY", 190.0)]


def convert_value(value, currency):
    # Value must be a number
    if type(value) not in (int, float):
        return False

    # Value must be a real amount that isn't negative (rejects infinity and NaN)
    if not math.isfinite(value) or value < 0:
        return False

    # Currency code must be text
    if not isinstance(currency, str):
        return False

    # Ignore spaces and capital letters, so " usd " and "USD" both work
    code = ''.join(currency.split()).upper()

    # Find the rate for this currency and convert, rounded to 2 decimal places
    for currency_code, rate in EXCHANGE_RATES:
        if currency_code == code:
            return round(value * rate, 2)

    # Unknown currency code
    return False