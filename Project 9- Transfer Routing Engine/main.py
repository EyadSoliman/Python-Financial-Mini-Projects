# main.py

from routing_engine import choose_best_route

def main():
    print("=== Transfer Routing Engine ===\n")

    try:
        amount = float(input("Enter transaction amount: "))
    except ValueError:
        print("Invalid input. Please enter a valid numeric amount.")
        return

    from_currency = input("Enter sender currency (e.g. USD): ").strip().upper()
    to_currency = input("Enter receiver currency (e.g. EUR): ").strip().upper()

    if not from_currency or not to_currency:
        print("Currency codes cannot be empty.")
        return

    transaction_data = {
        "amount": amount,
        "from_currency": from_currency,
        "to_currency": to_currency
    }

    result = choose_best_route(transaction_data)

    if "error" in result:
        print(f"\nError: {result['error']}")
        return

    selected = result["selected_route"]
    assert isinstance(selected, dict)
    
    score = result["score"]

    print("\n--- Best Transfer Route ---")
    print(f"Route Name      : {selected['name']}")
    print(f"Cost (USD)      : {selected['fees']:.2f}")
    print(f"Speed (hrs)     : {selected['speed']}")
    print(f"FX Rate         : {selected['fx_rate']}")
    print(f"Reliability     : {selected['reliability']}")
    print(f"Total Score     : {score}/100")
    print("----------------------------")

if __name__ == "__main__":
    main()
