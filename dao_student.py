"""
dao_student.py — data access functions for the student table.
"""

from db import get_connection
from password_util import hash_password, verify_password


def validate_login(email: str, password: str):
    """Used by the login route."""
    conn = get_connection()
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute(
            """SELECT student_id, name, department, email, phone,
                      academic_year, password
               FROM student WHERE email = %s""",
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
        cursor.execute("SELECT student_id FROM student WHERE email = %s", (email,))
        exists = cursor.fetchone() is not None
        cursor.close()
        return exists
    finally:
        conn.close()


def register(name, department, email, phone, academic_year, password) -> bool:
    """Used by the registration route."""
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(
            """INSERT INTO student (name, department, email, phone, academic_year, password)
               VALUES (%s, %s, %s, %s, %s, %s)""",
            (name, department, email, phone, academic_year, hash_password(password)),
        )
        conn.commit()
        success = cursor.rowcount > 0
        cursor.close()
        return success
    finally:
        conn.close()
