from validator import validate_transaction

test_cases = [
    {
        "name": "Valid transaction",
        "data": {
            "sender": "Alice",
            "receiver": "Bob",
            "amount": 5000,
            "currency": "USD",
            "sender_country": "US"
        }
    },
    {
        "name": "Missing amount",
        "data": {
            "sender": "Alice",
            "receiver": "Bob",
            "currency": "USD",
            "sender_country": "US"
        }
    },
    {
        "name": "Invalid currency for country",
        "data": {
            "sender": "Alice",
            "receiver": "Bob",
            "amount": 1000,
            "currency": "EGP",
            "sender_country": "US"
        }
    },
    {
        "name": "Amount exceeds limit",
        "data": {
            "sender": "Alice",
            "receiver": "Bob",
            "amount": 20000,
            "currency": "USD",
            "sender_country": "US"
        }
    },
    {
        "name": "Sender same as receiver",
        "data": {
            "sender": "Alice",
            "receiver": "Alice",
            "amount": 1000,
            "currency": "USD",
            "sender_country": "US"
        }
    }
]

def get_transaction_input():
    print("=== Transaction Validator ===\n")
    sender = input("Enter sender name: ").strip()
    receiver = input("Enter receiver name: ").strip()
    amount_input = input("Enter amount: ").strip()
    currency = input("Enter currency (e.g., USD): ").strip().upper()
    sender_country = input("Enter sender country (e.g., US): ").strip().upper()

    try:
        amount = float(amount_input)
    except ValueError:
        print("❌ Amount must be a number.")
        return None

    return {
        "sender": sender,
        "receiver": receiver,
        "amount": amount,
        "currency": currency,
        "sender_country": sender_country
    }

def main():
    while True:
        data = get_transaction_input()
        if data:
            is_valid = validate_transaction(data)
            print("Transaction is valid." if is_valid else "Transaction is invalid.")

        again = input("\nDo you want to validate another transaction? (yes/no): ").strip().lower()
        if again not in ("yes", "y"):
            print("Goodbye")
            break

if __name__ == "__main__":
    main()