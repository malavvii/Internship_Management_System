"""
auth.py — session guard decorators, used the way includes/auth-check.jsp
was used in the JSP version: put @login_required (or @role_required)
on any route that should not be reachable by an anonymous or
wrong-role visitor.
"""

from functools import wraps
from flask import session, redirect, url_for


def login_required(view_func):
    """Bounces anonymous visitors back to the login page."""
    @wraps(view_func)
    def wrapped(*args, **kwargs):
        if "role" not in session:
            return redirect(url_for("login"))
        return view_func(*args, **kwargs)
    return wrapped


def role_required(required_role):
    """Bounces anonymous visitors AND visitors with the wrong role."""
    def decorator(view_func):
        @wraps(view_func)
        def wrapped(*args, **kwargs):
            if session.get("role") != required_role:
                return redirect(url_for("login"))
            return view_func(*args, **kwargs)
        return wrapped
    return decorator
