import os

def load_csv(filepath = "data/transactions.csv"):
    
    """
    Load transactions from a CSV file.

    Args:
        filepath (str): Path to the CSV file.

    Returns:
        list: A list of transaction dictionaries
    """
    
    transactions = []

    if not os.path.exists(filepath):
        print(f"File not found: {filepath}")
        return transactions

    with open(filepath, "r") as file:
        lines = file.readlines()

        if not lines:
            return transactions

        headers = lines[0].strip().split(",")

        for line in lines[1:]:
            values = line.strip().split(",")
            if len(values) != len(headers):
                continue  # Skip malformed lines
            transaction = {headers[i]: values[i].strip() for i in range(len(headers))}
            transactions.append(transaction)

    return transactions