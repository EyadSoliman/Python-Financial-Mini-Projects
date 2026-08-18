from cryptography.fernet import Fernet
import os

def generate_key(filepath="secret.key"):
    
    """
    Generates a Fernet-compatible encryption key and saves it to a file.
    """
    
    key = Fernet.generate_key()
    
    with open(filepath, "wb") as f:
        f.write(key)
    return key

def load_key(filepath="secret.key"):
    
    """
    Loads the encryption key from the specified file.
    If it doesn't exist, it creates one.
    """
    
    if not os.path.exists(filepath):
        return generate_key(filepath)
    
    with open(filepath, "rb") as f:
        return f.read()
