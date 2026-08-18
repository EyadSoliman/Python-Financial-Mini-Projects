import logging
import os
import time
from datetime import datetime

os.makedirs('logs', exist_ok=True)

logging.basicConfig(
    filename='logs/transfer.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def log_step(message):
    logging.info(message)
    print(f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')} - {message}")

def generate_transfer_id():
    return f"TR-{int(time.time())}-{os.urandom(4).hex().upper()}"
   
def simulate_transfer(data: dict):
    sender = data.get("sender")
    receiver = data.get("receiver")
    amount = data.get("amount")
    currency = data.get("currency", "USD")



    transfer_id = generate_transfer_id()
    log_step(f"Transfer {transfer_id} initiated from {sender} to {receiver} of {currency} {amount:.2f}")
    time.sleep(1)

    log_step("Transfer routed via secure network...")
    time.sleep(1)

    log_step("Processing transaction through bank systems...")
    time.sleep(1)

    log_step(f"Transfer confirmed: {currency} {amount:.2f} sent from {sender} to {receiver}\n")