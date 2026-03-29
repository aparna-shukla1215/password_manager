import json
import os
from cryptography.fernet import Fernet

DB_FILE = "database.json"
KEY_FILE = "key.key"


# ---------------- KEY HANDLING ----------------

def load_key():
    """Load or create encryption key."""
    if not os.path.exists(KEY_FILE):
        key = Fernet.generate_key()
        with open(KEY_FILE, "wb") as f:
            f.write(key)
        return key

    with open(KEY_FILE, "rb") as f:
        return f.read()


# ---------------- ENCRYPTION FUNCTIONS ----------------

def encrypt(text, fernet):
    """Encrypt plain text."""
    return fernet.encrypt(text.encode()).decode()


def decrypt(token, fernet):
    """Decrypt encrypted token."""
    return fernet.decrypt(token.encode()).decode()


# ---------------- DATABASE FUNCTIONS ----------------

def load_database():
    """Load the password database."""
    if not os.path.exists(DB_FILE):
        return {}
    with open(DB_FILE, "r") as f:
        return json.load(f)


def save_database(data):
    """Save data to JSON file."""
    with open(DB_FILE, "w") as f:
        json.dump(data, f, indent=4)
