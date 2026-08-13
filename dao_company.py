"""
dao_company.py — data access functions for the company table.
"""

from db import get_connection
from password_util import hash_password, verify_password


def validate_login(email: str, password: str):
    """Used by the login route."""
    conn = get_connection()
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute(
            """SELECT company_id, company_name, location, email,
                      contact_number, password
               FROM company WHERE email = %s""",
            (email,),
        )
        row = cursor.fetchone()
        cursor.close()

        if row and verify_password(password, row["password"]):
            row.pop("password")
            return row
        return None
    finally:
        conn.close()


def email_exists(email: str) -> bool:
    """Used by the registration route before inserting."""
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT company_id FROM company WHERE email = %s", (email,))
        exists = cursor.fetchone() is not None
        cursor.close()
        return exists
    finally:
        conn.close()


def register(company_name, location, email, contact_number, password) -> bool:
    """Used by the registration route."""
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(
            """INSERT INTO company (company_name, location, email, contact_number, password)
               VALUES (%s, %s, %s, %s, %s)""",
            (company_name, location, email, contact_number, hash_password(password)),
        )
        conn.commit()
        success = cursor.rowcount > 0
        cursor.close()
        return success
    finally:
        conn.close()
