from cryptography.fernet import Fernet
import json
import os
from key_manager import load_key

def encrypt_and_store(transaction, enc_filepath="encrypted_logs/secure_transactions.json.enc", plain_filepath="data/logs.txt"):
    try:
        key = load_key()
        fernet = Fernet(key)

        # Load existing encrypted data
        try:
            with open(enc_filepath, "rb") as file:
                encrypted_data = file.read()
                if encrypted_data:
                    decrypted_data = fernet.decrypt(encrypted_data).decode()
                    transactions = json.loads(decrypted_data)
                else:
                    transactions = []
        except (FileNotFoundError, Exception):
            transactions = []

        # Append new transaction
        transactions.append(transaction)

        # Encrypt and write to encrypted file
        encrypted_json = fernet.encrypt(json.dumps(transactions).encode())
        os.makedirs(os.path.dirname(enc_filepath), exist_ok=True)
        with open(enc_filepath, "wb") as file:
            file.write(encrypted_json)

        # Also save plaintext log for human readability (optional)
        log_entry = json.dumps(transaction, indent=2)
        with open(plain_filepath, "a") as log_file:
            log_file.write(log_entry + "\n")

        return True

    except Exception as e:
        print(f"Failed to log transaction: {e}")
        return False
