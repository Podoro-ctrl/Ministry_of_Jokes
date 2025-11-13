from functools import wraps
from flask import abort
from flask_login import current_user


def admin_required(f):
    """
    A decorator to restrict access to admin users.
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if current_user.role != "admin":
            abort(403)

        # If the check passes, run the original route function
        return f(*args, **kwargs)
    return decorated_function
