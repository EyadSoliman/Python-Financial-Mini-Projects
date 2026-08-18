from encryptor import encrypt_and_store


def log_transaction(transaction):
    
    """
    Logs a transaction securely by encrypting and storing it.

    Args:
        transaction (dict): A dictionary containing transaction details.
    """
    
    try:
        encrypt_and_store(transaction)
        print("Transaction logged and encrypted successfully.")
        
    except Exception as e:
        print(f"Failed to log transaction: {e}")
