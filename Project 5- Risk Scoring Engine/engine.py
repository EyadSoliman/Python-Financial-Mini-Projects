import rules

def get_risk_score(transaction):
    """
    Aggregate risk score for a transaction based on multiple rules.
    """
    sender_country = transaction.get("sender_country", "").strip().upper()
    recipient_country = transaction.get("recipient_country", "").strip().upper()
    amount = float(transaction.get("amount", 0))
    time = transaction.get("time", "")
    sender_id = transaction.get("sender", "")

    total_score = 0

    total_score += rules.flagged_countries(sender_country, recipient_country)
    total_score += rules.suspicious_amount(amount)
    total_score += rules.suspicious_hours(time)
    total_score += rules.frequent_transactions(sender_id, rules.transaction_log)

    rules.transaction_log.append(transaction)

    return min(total_score, 100)