"""Encrypt transaction records locally with Fernet.

This is a learning demonstration, not production key management.
Only encrypted records are written by this module.
"""
from pathlib import Path
import json

from cryptography.fernet import Fernet, InvalidToken

from key_manager import load_key, PROJECT_DIR

DEFAULT_ENCRYPTED_PATH = PROJECT_DIR / "encrypted_logs" / "secure_transactions.json.enc"


def encrypt_and_store(transaction, enc_filepath=DEFAULT_ENCRYPTED_PATH):
    """Append a transaction to the encrypted JSON record.

    Existing encrypted data is preserved. Invalid ciphertext or a mismatched
    key causes a clear failure instead of silently resetting the record.
    """
    encrypted_path = Path(enc_filepath)

    try:
        fernet = Fernet(load_key())
        transactions = []

        if encrypted_path.exists():
            encrypted_data = encrypted_path.read_bytes()
            if encrypted_data:
                decrypted_data = fernet.decrypt(encrypted_data)
                loaded = json.loads(decrypted_data.decode("utf-8"))
                if not isinstance(loaded, list):
                    raise ValueError("Encrypted record must contain a JSON list.")
                transactions = loaded

        transactions.append(transaction)
        encrypted_json = json.dumps(transactions, indent=2).encode("utf-8")
        encrypted_path.parent.mkdir(parents=True, exist_ok=True)
        encrypted_path.write_bytes(fernet.encrypt(encrypted_json))
        return True

    except (InvalidToken, json.JSONDecodeError, UnicodeDecodeError, ValueError, OSError) as exc:
        print(f"Unable to securely store transaction: {exc}")
        return False
    except Exception as exc:
        print(f"Encryption operation failed: {exc}")
        return False
