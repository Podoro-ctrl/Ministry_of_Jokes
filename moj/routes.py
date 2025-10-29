from moj import app


@app.route('/')
@app.route('/index')
def index():
    """The main 'Hello World' route."""
    # This comment was shortened to comply with the line-length rule (E501).
    return "Hello World!"
