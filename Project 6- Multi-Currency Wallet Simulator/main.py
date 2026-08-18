from wallet import Wallet

def main():
    print("=== Multi-Currency Wallet Simulator ===")

    wallet_a = Wallet("Alice")
    wallet_b = Wallet("Bob")

    while True:
        print("\n--- Main Menu ---")
        print("1. Add Funds")
        print("2. Convert Currency")
        print("3. Transfer Funds")
        print("4. View Balances")
        print("5. View Transaction History")
        print("6. Exit")

        try:
            choice = int(input("Enter your choice (1-6): "))
        except ValueError:
            print("Please enter a valid number between 1 and 6.")
            continue

        if choice == 1:
            name = input("Which wallet? (Alice/Bob): ").strip().capitalize()
            wallet = wallet_a if name == "Alice" else wallet_b if name == "Bob" else None

            if wallet:
                currency = input("Currency (USD, EUR, GBP, MYR, CHF): ").strip().upper()
                try:
                    amount = float(input("Amount to add: "))
                    if amount <= 0:
                        raise ValueError
                    wallet.add_funds(currency, amount)
                except ValueError:
                    print("Invalid amount. Please enter a positive number.")
            else:
                print("Wallet not found.")

        elif choice == 2:
            name = input("Which wallet? (Alice/Bob): ").strip().capitalize()
            wallet = wallet_a if name == "Alice" else wallet_b if name == "Bob" else None

            if wallet:
                from_currency = input("Convert from (e.g. USD): ").strip().upper()
                to_currency = input("Convert to (e.g. EUR): ").strip().upper()
                try:
                    amount = float(input("Amount to convert: "))
                    rate = float(input("Enter conversion rate: "))
                    if amount <= 0 or rate <= 0:
                        raise ValueError
                    wallet.convert_currency(from_currency, to_currency, amount, rate)
                except ValueError:
                    print("Invalid input. Amount and rate must be positive numbers.")
            else:
                print("Wallet not found.")

        elif choice == 3:
            from_name = input("Transfer from (Alice/Bob): ").strip().capitalize()
            to_name = input("Transfer to (Alice/Bob): ").strip().capitalize()

            from_wallet = wallet_a if from_name == "Alice" else wallet_b if from_name == "Bob" else None
            to_wallet = wallet_b if to_name == "Bob" else wallet_a if to_name == "Alice" else None

            if from_wallet and to_wallet and from_wallet != to_wallet:
                currency = input("Currency (USD, EUR, GBP, MYR, CHF): ").strip().upper()
                try:
                    amount = float(input("Amount to transfer: "))
                    if amount <= 0:
                        raise ValueError
                    from_wallet.transfer(to_wallet, currency, amount)
                except ValueError:
                    print("Invalid amount. Please enter a positive number.")
            else:
                print("Invalid wallet names or same source/destination.")

        elif choice == 4:
            wallet_a.show_balances()
            wallet_b.show_balances()

        elif choice == 5:
            name = input("Show history for which wallet? (Alice/Bob): ").strip().capitalize()
            wallet = wallet_a if name == "Alice" else wallet_b if name == "Bob" else None
            if wallet:
                wallet.show_history()
            else:
                print("Wallet not found.")

        elif choice == 6:
            print("Exiting simulator. Goodbye!")
            break

        else:
            print("Invalid option. Try again.")

if __name__ == "__main__":
    main()
