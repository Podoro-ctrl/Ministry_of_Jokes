from moj import app


@app.route('/')
@app.route('/index')
def index():
    """The main 'Hello World' route."""

    # This comment was too long; split or shorten it to stay under 100 characters.
    # It demonstrates line-length errors caught by flake8.
    return "Hello World!"
