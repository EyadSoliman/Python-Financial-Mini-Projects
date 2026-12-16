import requests
from config import API_KEY


def get_fx_rate(base_currency: str, target_currency: str) -> float:
    """Fetch an exchange rate from ExchangeRate-API.

    The API key must be supplied through the EXCHANGERATE_API_KEY
    environment variable.
    """
    if not API_KEY:
        raise RuntimeError(
            "Missing API key. Set the EXCHANGERATE_API_KEY environment variable."
        )

    base_currency = base_currency.strip().upper()
    target_currency = target_currency.strip().upper()

    if not base_currency or not target_currency:
        raise ValueError("Base and target currency codes are required.")

    url = f"https://v6.exchangerate-api.com/v6/{API_KEY}/latest/{base_currency}"

    try:
        response = requests.get(url, timeout=15)
        response.raise_for_status()
        data = response.json()
    except requests.RequestException as exc:
        raise RuntimeError(f"Exchange-rate request failed: {exc}") from exc
    except ValueError as exc:
        raise RuntimeError("The exchange-rate service returned invalid JSON.") from exc

    if data.get("result") != "success":
        reason = data.get("error-type", "Unknown API error")
        raise RuntimeError(f"Exchange-rate API error: {reason}")

    rates = data.get("conversion_rates", {})
    if target_currency not in rates:
        raise ValueError(
            f"Currency {target_currency} was not found in the API response."
        )

    return float(rates[target_currency])
