# This file contains the rules for the payment system, including allowed currencies and maximum transaction amounts.

# Define the allowed currencies and their corresponding countries
ALLOWED_CURRENCIES = {
    
    "USD": ["US", "CA", "MX", "MYR", "CHF", "GBP"],
    "EUR": ["FR", "DE", "IT"],
    "GBP": ["GB"],
    "CHF": ["CH"],
    "MYR": ["MY"],
    "EGP": ["EG"],
}

# Define the maximum transaction amounts for each currency
MAX_TRANSACTION = {
    
    "USD": 10000,
    "EUR": 8800,
    "GBP": 7400,
    "CHF": 8300,
    "MYR": 43000,
    "EGP": 500000,
}

def is_currency_allowed(country, currency):
    """
    Check if the given currency is allowed for the specified country.
    
    Args:
        country (str): The country code (e.g., 'US', 'MY').
        currency (str): The currency code (e.g., 'USD', 'MYR').
    
    Returns:
        bool: True if the currency is allowed, False otherwise.
    """
    return currency in ALLOWED_CURRENCIES and country in ALLOWED_CURRENCIES[currency]


def is_amount_within_limit(currency, amount):
    """
    Check if the transaction amount is within the allowed limit for the specified currency.
    
    Args:
        currency (str): The currency code (e.g., 'USD', 'EUR').
        amount (float): The transaction amount.
        
    Returns:
        bool: True if the amount is within the limit, False otherwise.
    """
    return currency in MAX_TRANSACTION and amount <= MAX_TRANSACTION[currency]