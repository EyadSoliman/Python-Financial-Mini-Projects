from tracker import add_income, add_expense, show_summary
from storage import save_transaction, load_transactions

currency_symbol = input("Enter currency symbol or name (default is $): ").upper() or "$"
def menu():
    
    """Display a simple menu and handle user input."""

    print("\nWelcome to the Budget Tracker!\n")
    print("1. Add Income")
    print("2. Add Expense")
    print("3. View Transactions")
    print("4. Exit\n")

    while True:
        try:
            choice = int(input("Please enter your choice (1-4): "))
            
        except ValueError:
            print("Invalid input. Please enter a number between 1 and 4.")
            continue

        if choice == 1:
            
            # Add income
            try:
                amount = float(input("Enter income amount: "))
                if amount <= 0:
                    raise ValueError("Amount must be positive.")
                description = input("Enter income description (optional): ")
                result = add_income(amount, description)
                print(result)

                save_transaction({"Type": "Income", "Amount": amount, "Description": description}, currency_symbol)

            except ValueError:
                print(f"Invalid input")

        elif choice == 2:
            
            # Add expense
            try:
                amount = float(input("Enter expense amount: "))
                if amount <= 0:
                    raise ValueError("Amount must be positive.")
                description = input("Enter expense description (optional): ")
                result = add_expense(amount, description)
                print(result)
                
                save_transaction({"Type": "Expense", "Amount": amount, "Description": description}, currency_symbol)
            except ValueError:
                print(f"Invalid input")

        elif choice == 3:
            
            # View transactions
            transactions = load_transactions()

            if not transactions:
                print("No transactions found.")
            else:
                print("\n--- All Transactions ---")

                for t in transactions:
                    print(f"{t['Type']}: {currency_symbol} {t['Amount']:.2f} - {t['Description']}")
                print("------------------------")

                # Validates transactions before calculating totals
                total_income = sum(t["Amount"] for t in transactions if t["Type"] == "Income")
                total_expense = sum(t["Amount"] for t in transactions if t["Type"] == "Expense")

                print(show_summary(total_income, total_expense, currency_symbol))

        elif choice == 4:
            print("Exiting the menu. Goodbye!")
            break

        else:
            print("Invalid choice, please try again.")


if __name__ == "__main__":
    menu()