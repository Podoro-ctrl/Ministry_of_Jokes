import sys # <-- LINT ERROR (F401): 'sys' imported but unused.
from moj import app

# LINT ERROR (E302): expected 2 blank lines, found 1
@app.route('/')
@app.route('/index')
def index():
    """The main 'Hello World' route."""
    # LINT ERROR (E501): This comment is intentionally way, way, way too long to demonstrate a line-length error that flake8 will catch, forcing the student to re-format it or break it up.
    return "Hello World!"
