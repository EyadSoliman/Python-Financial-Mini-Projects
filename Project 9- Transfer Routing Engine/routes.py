
def get_available_routes(amount: float, from_currency: str, to_currency: str) -> list[dict]:
    rate = FX_RATES.get((from_currency, to_currency), 1.0)

    routes = [
        {
            "name": "Direct Bank Transfer",
            "fees": 0.02 * amount,
            "speed": 48,
            "fx_rate": rate - 0.01,
            "reliability": 0.95
        },
        {
            "name": "Via EU Bank",
            "fees": 0.03 * amount,
            "speed": 72,
            "fx_rate": rate,
            "reliability": 0.90
        },
        {
            "name": "Blockchain / Crypto",
            "fees": 0.002 * amount,
            "speed": 0.5,
            "fx_rate": rate + 0.01,
            "reliability": 0.85
        }
    ]
    return routes



FX_RATES = {
    ("USD", "EUR"): 0.92,
    ("USD", "GBP"): 0.78,
    ("USD", "MYR"): 4.68,
    ("USD", "CHF"): 0.91,
    ("USD", "EGP"): 47.0,
    ("EUR", "USD"): 1.09,
    ("GBP", "USD"): 1.28,
    ("MYR", "USD"): 0.21,
    ("CHF", "USD"): 1.10,
    ("EGP", "USD"): 0.021
}
