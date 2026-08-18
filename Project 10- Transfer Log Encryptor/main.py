from logger import log_transaction
from datetime import datetime

def main():
    print("=== Transfer Log Encryptor ===\n")

    while True:
        print("\n1. Log a Transaction")
        print("2. Exit")
        choice = int(input("Choose an option: "))

        if choice == 1:
            txn_id = input("Transaction ID (TX...): ").strip()
            sender = input("From: ").strip()
            receiver = input("To: ").strip()
            currency = input("Currency (e.g., USD, EUR): ").strip().upper()
            

            try:
                amount = float(input("Amount: ").strip())
                
            except ValueError:
                print("Invalid amount. Please enter a number.")
                continue

            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            transaction = {
                "id": txn_id,
                "from": sender,
                "to": receiver,
                "amount": amount,
                "currency": currency,
                "timestamp": timestamp
            }

            log_transaction(transaction)

        elif choice == 2:
            print("Exiting. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter 1 or 2.")

if __name__ == "__main__":
    main()