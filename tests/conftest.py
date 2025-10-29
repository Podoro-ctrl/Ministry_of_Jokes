import sys # <-- LINT ERROR (F401): 'sys' imported but unused.
import pytest
from moj import app as flask_app

# LINT ERROR (E302): expected 2 blank lines, found 1
@pytest.fixture
def app():
    """Create and configure a new app instance for each test."""
    x=5 # <-- LINT ERROR (E225): missing whitespace around operator
    flask_app.config.update({
        "TESTING": True,
    })
    yield flask_app

@pytest.fixture
def client(app):
    """A test client for the app."""
    return app.test_client()
