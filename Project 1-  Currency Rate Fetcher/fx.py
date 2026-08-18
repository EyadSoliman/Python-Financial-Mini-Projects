import requests
from config import API_KEY

def get_fx_rate(base_currency, target_currency):
    """
    Fetches the foreign exchange rate for a given base currency to a target currency.

    Args:
        base_currency (str): The currency code of the base currency (e.g., 'USD').
        target_currency (str): The currency code of the target currency (e.g., 'EUR').

    Returns:
        float: The exchange rate from base_currency to target_currency.
    """
    url = f"https://v6.exchangerate-api.com/v6/{API_KEY}/latest/{base_currency}"
    response = requests.get(url)

    if response.status_code != 200:
        raise Exception(f"Error fetching data: {response.status_code}")

    data = response.json()

    if target_currency not in data['conversion_rates']:
        raise Exception(f"Currency {target_currency} not found in conversion_rates.")

    return data['conversion_rates'][target_currency]