from routes import get_available_routes

def choose_best_route(transaction_data: dict) -> dict:
    """
    Chooses the best transfer route based on weighted logic.

    Args:
        transaction_data (dict): Includes 'amount', 'from_currency', 'to_currency'

    Returns:
        dict: Best route and its score
    """

    amount = float(transaction_data.get("amount", 0))
    from_currency = transaction_data.get("from_currency", "").upper()
    to_currency = transaction_data.get("to_currency", "").upper()

    available_routes = get_available_routes(amount, from_currency, to_currency)

    if not available_routes:
        return {"error": "No valid routes found."}

    best_route = None
    best_score = -1

    # Find normalization bounds
    max_cost = max(route["fees"] for route in available_routes)
    max_speed = max(route["speed"] for route in available_routes)
    max_fx = max(route["fx_rate"] for route in available_routes)

    for route in available_routes:
        cost_score = 1 - (route["fees"] / max_cost) if max_cost else 0
        speed_score = 1 - (route["speed"] / max_speed) if max_speed else 0
        fx_score = route["fx_rate"] / max_fx if max_fx else 0
        reliability_score = route["reliability"]

        total_score = (
            0.25 * cost_score +
            0.25 * speed_score +
            0.25 * fx_score +
            0.25 * reliability_score
        )

        if total_score > best_score:
            best_score = total_score
            best_route = route

    return {
        "selected_route": best_route,
        "score": round(best_score * 100, 2)
    }
