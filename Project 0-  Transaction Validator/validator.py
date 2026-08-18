def log_transaction(status, message):
    """
    Log the transaction status and message.
    """
    with open("Project 0-  Transaction Validator/logs/transaction_log.txt", "a") as log_file:
        log_file.write(f"Status: {status}: Message: {message}\n")
        
from rules import is_currency_allowed, is_amount_within_limit

    
def validate_transaction(data):
    """
    Validate the transaction based on predefined rules.
    
    Args:
        transaction (dict): A dictionary containing transaction details.
        
    Returns:
        bool: True if the transaction is valid, False otherwise.
    """
    required_fields = ["sender", "receiver", "amount", "currency", "sender_country"]
    
    #1. Check required fields
    
    for field in required_fields:
        if field not in data or not data[field]:
            log_transaction("FAILED", f"Missing or empty field: {field}")
            return False
        
    #2. Check sender and receiver are not the same
    if data["sender"] == data["receiver"]:
        log_transaction("FAILED", "Sender and receiver cannot be the same")
        return False
    
    # 3. Validate currency-country rule
    if not is_currency_allowed(data["sender_country"], data["currency"]):
        log_transaction("FAILED", "Currency not allowed in sender's country")
        return False
    
    #4. Validate amount limit
    if not is_amount_within_limit(data['currency'], data['amount']):
        log_transaction("FAILED", "Amount exceeds limit")
        return False

    #5. All checks passed
    log_transaction("VALID", "Transaction is valid")
    return True
