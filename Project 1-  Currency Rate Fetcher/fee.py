def calculate_fee(amount: float, rate: float, fee_percentage: float = 2.0) -> dict:
    """
    Converts the amount using the exchange rate, applies the fee, and returns all details.

    :param amount: Original amount in base currency.
    :param rate: Exchange rate from base to target currency.
    :param fee_percentage: Platform fee percentage to apply (default is 2%).
    :return: Dictionary with converted_amount, fee, and final_amount.
    """
    
    if amount < 0 or rate < 0 or fee_percentage < 0:
        raise ValueError("Amount, rate, and fee must be non-negative.")

    converted_amount = amount * rate
    fee = converted_amount * (fee_percentage / 100)
    final_amount = converted_amount - fee

    return {
        "converted_amount": round(converted_amount, 2),
        "fee": round(fee, 2),
        "final_amount": round(final_amount, 2)
    }