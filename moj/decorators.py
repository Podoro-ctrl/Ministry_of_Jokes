from functools import wraps
from flask import abort, request
from flask_login import current_user


def admin_required(f):
    """
    A decorator to restrict access to admin users.
    Must be used *after* @login_required so current_user is authenticated,
    but this decorator also defends against anonymous users.
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        # If not logged in or not admin -> 403
        if not getattr(current_user, "is_authenticated", False) or current_user.role != "admin":
            abort(403)
        return f(*args, **kwargs)
    return decorated_function


def author_required(f):
    """
    A decorator to ensure the current_user is the author of an object (a Joke).
    Assumes the route supplies `joke_id` (either as a kwarg or in request.view_args).
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        # get joke_id from kwargs or view_args
        joke_id = kwargs.get("joke_id") or (request.view_args or {}).get("joke_id")
        if joke_id is None:
            # route didn't provide id; treat as bad request or not found
            abort(400)

        # lazy import to avoid circular import (models may import routes)
        from moj.models import Joke

        joke = Joke.query.get_or_404(joke_id)

        # check authentication + authorship
        if not getattr(current_user, "is_authenticated", False) or joke.author != current_user:
            abort(403)

        return f(*args, **kwargs)
    return decorated_function