exchange_rates = {
    
    # USD pairs
    ("USD", "EUR"): 0.92,
    ("EUR", "USD"): 1.09,
    ("USD", "GBP"): 0.78,
    ("GBP", "USD"): 1.28,
    ("USD", "MYR"): 4.70,
    ("MYR", "USD"): 0.21,
    ("USD", "CHF"): 0.90,
    ("CHF", "USD"): 1.11,

    # EUR pairs
    ("EUR", "GBP"): 0.85,
    ("GBP", "EUR"): 1.17,
    ("EUR", "MYR"): 5.10,
    ("MYR", "EUR"): 0.20,
    ("EUR", "CHF"): 0.98,
    ("CHF", "EUR"): 1.02,

    # GBP pairs
    ("GBP", "MYR"): 6.00,
    ("MYR", "GBP"): 0.17,
    ("GBP", "CHF"): 1.15,
    ("CHF", "GBP"): 0.87,

    # MYR & CHF direct
    ("MYR", "CHF"): 0.19,
    ("CHF", "MYR"): 5.26,
}

def get_rate(from_currency: str, to_currency: str):
    
    """
    Returns the exchange rate from one currency to another.
    
    Args:
        from_currency (str): The source currency code.
        to_currency (str): The target currency code.
    
    Returns:
        float: The exchange rate from source to target.
    
    Raises:
        ValueError: If no exchange rate is available.
    """
    
    rate = exchange_rates.get((from_currency.upper(), to_currency.upper()))
    
    if rate is None:
        raise ValueError(f"Exchange rate not available for {from_currency} to {to_currency}")
    return rate