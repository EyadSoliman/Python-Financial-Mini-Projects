import os

def load_csv():
    
    """
    Load a CSV file and return its contents as a list of dictionaries.
    Each dictionary represents a row in the CSV file with column names as keys.
    """
    
    transactions = []
    filepath = "data/transactions.csv"
    
    if not os.path.exists(filepath):
        print(f"File not found: {filepath}")
        return transactions

    with open(filepath, "r") as file:
        lines = file.readlines()
        headers = lines[0].strip().split(",")

        for line in lines[1:]:
            values = line.strip().split(",")
            if len(values) != len(headers):
                print(f"Skipped malformed line: {line.strip()}")
                continue
            transaction = {headers[i]: values[i].strip() for i in range(len(headers))}
            transactions.append(transaction)

    return transactions


def is_suspicious(transaction):
    
    """
    Check if a transaction is suspicious based on predefined criteria.
    
    Args:
        transaction (dict): A dictionary representing a transaction.
        
    Returns:
        bool: True if the transaction is suspicious, False otherwise.
    """
    
    suspicious_countries = ["KP", "IR", "SY", "VE", "SD", "RU", "NG"]

    try:
        amount = float(transaction.get("amount", 0))
        country = transaction.get("country", "").strip().upper()

        if amount >= 7000:  # suspicious threshold
            return True
        if country in suspicious_countries:
            return True

    except (ValueError, TypeError):
        return False

    return False


def evaluate_all(transactions):
    
    """
    Evaluate all transactions and classify them as suspicious or not.
    
    Args:
        transactions (list): A list of transaction dictionaries.
        
    Returns:
        list: A list of tuples with transaction ID and classification result.
    """
    
    results = []
    for transaction in transactions:
        if is_suspicious(transaction):
            results.append((transaction.get("id"), "Suspicious"))
        else:
            results.append((transaction.get("id"), "Not Suspicious"))
    return results


def log_result(results):
    
    """
    Log any detected fraud to fraud_log.txt
    """
    
    os.makedirs("data", exist_ok=True)

    with open("log/fraud_log.txt", "w") as file:
        for transaction_id, status in results:
            file.write(f"Transaction ID: {transaction_id}, Status: {status}\n")


if __name__ == "__main__":
    transactions = load_csv()
    results = evaluate_all(transactions)
    log_result(results)

    print("\n--- Transaction Evaluation ---")
    for tx, (tx_id, status) in zip(transactions, results):
        actual = tx.get("is_fraud", "Unknown")
        print(f"ID: {tx_id} → Predicted: {status} | Actual: {actual}")