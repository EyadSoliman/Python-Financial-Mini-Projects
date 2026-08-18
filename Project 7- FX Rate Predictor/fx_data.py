import os

def load_fx_rates(base_currency, target_currency, filepath="data/fx_rates.csv"):
    
    """
    Load and filter historical FX rates from CSV for the specified currency pair.

    Args:
        base_currency (str): The base currency (e.g. 'USD')
        target_currency (str): The target currency (e.g. 'EUR')
        filepath (str): Path to the CSV file

    Returns:
        list: A list of tuples (day_number, rate)
    """
    
    if not os.path.exists(filepath):
        print(f"File not found: {filepath}")
        return []

    with open(filepath, "r") as file:
        lines = file.readlines()

    if not lines:
        return []

    headers = lines[0].strip().split(",")
    
    if headers != ["date", "from", "to", "rate"]:
        print("CSV headers are incorrect or missing.")
        return []

    filtered = []
    day_number = 1

    for line in lines[1:]:
        
        date, from_curr, to_curr, rate = line.strip().split(",")

        if from_curr == base_currency and to_curr == target_currency:
            
            try:
                rate = float(rate)
                filtered.append((day_number, rate))
                day_number += 1
                
            except ValueError:
                continue

    return filtered