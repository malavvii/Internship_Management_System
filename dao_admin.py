"""
dao_admin.py — data access functions for the admin table.
Only login is required for Admin, so this module stays intentionally
small.
"""

from db import get_connection
from password_util import verify_password


def validate_login(email: str, password: str):
    """
    Looks up an admin by email and verifies the supplied password.
    Returns a dict with admin_id/name/email on success, or None if the
    email does not exist or the password does not match.
    """
    conn = get_connection()
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute(
            "SELECT admin_id, name, email, password FROM admin WHERE email = %s",
            (email,),
        )
        row = cursor.fetchone()
        cursor.close()

        if row and verify_password(password, row["password"]):
            return {
                "admin_id": row["admin_id"],
                "name": row["name"],
                "email": row["email"],
            }
        return None
    finally:
        conn.close()
