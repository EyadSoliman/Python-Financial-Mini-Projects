def log_transaction(status: str, message: str):
    
    """
    Logs transaction status and message to logs/currency_log.txt.
    """
    from datetime import datetime
    import os

    log_dir = "logs"
    os.makedirs(log_dir, exist_ok=True)

    with open(f"{log_dir}/currency_log.txt", "a") as file:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        file.write(f"[{timestamp}] [{status.upper()}] {message}\n")