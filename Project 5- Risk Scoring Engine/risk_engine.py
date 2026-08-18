import rules


def get_risk_score(transaction):
    
    """
    Calculates a total risk score for a given transaction.

    Args:
        transaction (dict): A single transaction record.

    Returns:
        int: Risk score between 0 and 100.
    """

    score = 0
    max_score = 100

    sender_country = transaction.get("sender_country", "")
    recipient_country = transaction.get("recipient_country", "")
    amount = float(transaction.get("amount", 0))
    time_str = transaction.get("time", "00:00")
    sender_id = transaction.get("sender", "")

    # Apply rule-based scoring using the shared log
    score += rules.flagged_countries(sender_country, recipient_country)
    score += rules.suspicious_amount(amount)
    score += rules.suspicious_hours(time_str)
    score += rules.frequent_transactions(sender_id, rules.transaction_log)

    # Store current transaction in global log
    rules.transaction_log.append(transaction)

    return min(score, max_score)