transaction_log = []

def flagged_countries(sender_country, recipient_country):
    
    """
    Check if a transaction involves any flagged countries.

    Args:
        sender_country (str): ISO code of sender's country.
        recipient_country (str): ISO code of recipient's country.

    Returns:
        int: Risk score for flagged countries.
    """
    
    suspicious_countries = [
        "RU", "KP", "SY", "SD", "SS", "VE", "CU", "BY", "MM",
        "ZW", "CW", "NG", "IQ", "AF", "YE", "LB", "LY", "SO"
    ]

    risk = 0
    if sender_country in suspicious_countries:
        risk += 30
    if recipient_country in suspicious_countries:
        risk += 30

    return risk


def suspicious_amount(amount):
    
    """
    Check if the transaction amount is unusually high.

    Args:
        amount (float): The amount of the transaction.

    Returns:
        int: Risk score based on amount thresholds.
    """
    
    if amount > 10000:
        return 40
    elif amount > 5000:
        return 20
    else:
        return 0


def suspicious_hours(time_str):
    
    """
    Check if the transaction is made during unusual hours (e.g. 00:00–04:00).

    Args:
        time_str (str): Time of transaction in HH:MM format.

    Returns:
        int: Risk score for suspicious time.
    """
    
    hour = int(time_str.split(":")[0])
    if 0 <= hour < 4:
        return 10
    return 0


def frequent_transactions(sender_id, transaction_log):
    
    """
    Check if sender has made many recent transactions (e.g. >5 in a short period).

    Args:
        sender_id (str): Sender's unique identifier.
        transaction_log (list): List of past transactions (dicts).

    Returns:
        int: Risk score for frequency.
    """
    
    count = 0
    for tx in transaction_log:
        if tx.get("sender") == sender_id:
            count += 1

    if count > 5:
        return 20
    elif count > 3:
        return 10
    else:
        return 0