
import os

def save_transaction(transaction: dict, currency_symbol):
    
    """
    Save a transaction to data/transactions.csv file.

    Args:
        transaction (dict): Must contain 'Type', 'Amount', 'Description'.

    Returns:
        bool: True if successful.
    """
    
    os.makedirs("data", exist_ok=True)  # ensure folder exists

    tx_type = transaction.get("Type", "").strip()  # tx = transaction
    amount = float(transaction.get("Amount", 0))
    description = transaction.get("Description", "").replace(",", " ")

    with open("data/transactions.csv", "a") as file:
        file.write(f"{tx_type},{amount:.2f},{description}\n")

    print(f"Saved transaction: {tx_type}, {currency_symbol} {amount:.2f}, {description}")
    return True



def load_transactions():
    
    """
    Load all transactions from data/transactions.csv file.

    Returns:
        list: List of transactions as dictionaries.
    """
    
    transactions = []

    if not os.path.exists("data/transactions.csv"):
        return transactions  # Return empty list if file doesn't exist

    with open("data/transactions.csv", "r") as file:
        for line in file:
            try:
                tx_type, amount, description = line.strip().split(",", 2)
                
                transactions.append({
                    
                    "Type": tx_type,
                    "Amount": float(amount),
                    "Description": description

                })
            except ValueError:
                print(f"Skipped malformed line: {line.strip()}")

    return transactions