"""
db.py — single place that owns the MySQL connection details.

Every route/DAO function calls get_connection() to get a fresh
connection, uses it in a `with` block (or manually closes it), and
never builds SQL strings by hand -- every query in this project uses
%s placeholders (parameterized queries) to avoid SQL injection.
"""

import mysql.connector
from mysql.connector import Error

# ---- Update these four values to match your local MySQL setup ----
DB_CONFIG = {
    "host": "localhost",
    "port": 3306,
    "user": "root",
    "password": "igomia",
    "database": "internship_management",
}


def get_connection():
    """
    Returns a new MySQL connection. Callers are responsible for closing
    it (a `with` block or a try/finally) to avoid leaking connections.
    """
    try:
        return mysql.connector.connect(**DB_CONFIG)
    except Error as e:
        # Re-raise with a clearer message; routes catch this and show
        # a friendly error instead of a stack trace.
        raise RuntimeError(f"Could not connect to MySQL: {e}") from e
