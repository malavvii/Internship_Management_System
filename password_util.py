"""
password_util.py — wraps all password hashing / verification in one
place.

Currently stores and compares PLAIN TEXT passwords, which is fine for
coursework but should never be used in production.

TO UPGRADE TO BCRYPT LATER:
    1. pip install bcrypt
    2. Replace the body of hash_password() with:
           import bcrypt
           return bcrypt.hashpw(raw_password.encode(), bcrypt.gensalt()).decode()
    3. Replace the body of verify_password() with:
           import bcrypt
           return bcrypt.checkpw(raw_password.encode(), stored_hash.encode())
    4. No other file needs to change -- every DAO function calls only
       these two functions.
"""


def hash_password(raw_password: str) -> str:
    """Called before INSERT-ing a new user's password."""
    # Plain text for now -- swap in bcrypt.hashpw() when ready.
    return raw_password


def verify_password(raw_password: str, stored_hash: str) -> bool:
    """Called when checking a login attempt against the stored value."""
    # Plain text comparison for now -- swap in bcrypt.checkpw() when ready.
    return raw_password is not None and raw_password == stored_hash
