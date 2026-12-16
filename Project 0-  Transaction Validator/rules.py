"""Rule-based transaction validation examples.

These limits and currency-country mappings are illustrative, not financial
or regulatory rules.
"""

ALLOWED_CURRENCIES = {
    "USD": ["US"],
    "EUR": ["FR", "DE", "IT"],
    "GBP": ["GB"],
    "CHF": ["CH"],
    "MYR": ["MY"],
    "EGP": ["EG"],
}

MAX_TRANSACTION = {
    "USD": 10000,
    "EUR": 8800,
    "GBP": 7400,
    "CHF": 8300,
    "MYR": 43000,
    "EGP": 500000,
}


def is_currency_allowed(country, currency):
    """Return whether a currency is listed for a country code."""
    if not isinstance(country, str) or not isinstance(currency, str):
        return False

    country = country.strip().upper()
    currency = currency.strip().upper()
    return country in ALLOWED_CURRENCIES.get(currency, [])


def is_amount_within_limit(currency, amount):
    """Return whether a positive amount is within the illustrative limit."""
    if not isinstance(currency, str):
        return False

    try:
        amount = float(amount)
    except (TypeError, ValueError):
        return False

    currency = currency.strip().upper()
    limit = MAX_TRANSACTION.get(currency)
    return limit is not None and 0 < amount <= limit
