"""Reusable decorators for role-based access control."""

from functools import wraps

from flask import abort
from flask_login import current_user


def admin_required(func):
    """Ensure the current user is authenticated and has the admin role."""

    @wraps(func)
    def wrapper(*args, **kwargs):
        if not current_user.is_authenticated or current_user.role != 'admin':
            abort(403)
        return func(*args, **kwargs)

    return wrapper
