"""Local Fernet key management for the encryption demonstration."""
from pathlib import Path

from cryptography.fernet import Fernet

PROJECT_DIR = Path(__file__).resolve().parent
DEFAULT_KEY_PATH = PROJECT_DIR / "secret.key"


def generate_key(filepath=DEFAULT_KEY_PATH):
    """Generate and save a Fernet key, creating its parent directory."""
    key_path = Path(filepath)
    key_path.parent.mkdir(parents=True, exist_ok=True)
    key = Fernet.generate_key()
    key_path.write_bytes(key)
    return key


def load_key(filepath=DEFAULT_KEY_PATH):
    """Load the existing key or create one if it does not exist."""
    key_path = Path(filepath)
    if not key_path.exists():
        return generate_key(key_path)

    key = key_path.read_bytes().strip()
    # Validate the key immediately so a damaged key fails clearly.
    Fernet(key)
    return key
