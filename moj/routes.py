from moj import app


@app.route('/')
@app.route('/index')
def index():
    """The main 'Hello World' route."""
<<<<<<< HEAD
    # This comment was shortened to comply with the line-length rule (E501).
=======

    # This comment was too long; split or shorten it to stay under 100 characters.
    # It demonstrates line-length errors caught by flake8.
>>>>>>> c926e952ccff4d6e592b358f85d1904a77be26da
    return "Hello World!"
