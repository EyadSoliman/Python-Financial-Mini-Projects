from fx import get_fx_rate
from fee import calculate_fee


def get_user_input():
    """Prompt for currency codes and a positive amount."""
    base_currency = input("Enter the base currency (e.g., USD): ").strip().upper()
    target_currency = input("Enter the target currency (e.g., EUR): ").strip().upper()

    if base_currency == target_currency:
        print("Base and target currencies cannot be the same.")
        return get_user_input()

    try:
        amount = float(input(f"Enter the amount in {base_currency}: "))
        if amount <= 0:
            raise ValueError
    except ValueError:
        print("Invalid amount. Please enter a positive number.")
        return get_user_input()

    return base_currency, target_currency, amount


def main():
    print("Welcome to the Currency Converter")
    base_currency, target_currency, amount = get_user_input()

    try:
        fx_rate = get_fx_rate(base_currency, target_currency)
        result = calculate_fee(amount, fx_rate)

        print(f"Exchange Rate ({base_currency} -> {target_currency}): {fx_rate}")
        print(f"Converted Amount: {result['converted_amount']} {target_currency}")
        print(f"Platform Fee (2%): {result['fee']} {target_currency}")
        print(f"Final Amount Received: {result['final_amount']} {target_currency}")
    except (RuntimeError, ValueError) as exc:
        print(f"Unable to complete conversion: {exc}")


if __name__ == "__main__":
    main()
