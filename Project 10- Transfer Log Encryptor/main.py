from datetime import datetime

from logger import log_transaction


def main():
    print("=== Transfer Log Encryptor ===")

    while True:
        print("\n1. Log a Transaction")
        print("2. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            txn_id = input("Transaction ID (TX...): ").strip()
            sender = input("From: ").strip()
            receiver = input("To: ").strip()
            currency = input("Currency (e.g., USD, EUR): ").strip().upper()

            try:
                amount = float(input("Amount: ").strip())
                if amount <= 0:
                    raise ValueError
            except ValueError:
                print("Invalid amount. Please enter a positive number.")
                continue

            if not all((txn_id, sender, receiver, currency)):
                print("All transaction fields are required.")
                continue

            transaction = {
                "id": txn_id,
                "from": sender,
                "to": receiver,
                "amount": amount,
                "currency": currency,
                "timestamp": datetime.now().isoformat(timespec="seconds"),
            }
            log_transaction(transaction)

        elif choice == "2":
            print("Exiting. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter 1 or 2.")


if __name__ == "__main__":
    main()
