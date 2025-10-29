from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from moj.config import Config

<<<<<<< HEAD
# Two blank lines before top-level code
=======

>>>>>>> c926e952ccff4d6e592b358f85d1904a77be26da
app = Flask(__name__)
app.config.from_object(Config)

db = SQLAlchemy(app)
migrate = Migrate(app, db)

try:
<<<<<<< HEAD
    # Example of catching all exceptions correctly (avoid bare 'except')
    pass
except Exception:
    # This is intentionally catching all exceptions for testing
=======
    # Placeholder for code that may raise exceptions
    pass
except Exception:  # Explicit exception instead of bare except
    # This is bad practice! We are doing it to test the linter.
>>>>>>> c926e952ccff4d6e592b358f85d1904a77be26da
    pass


from moj import routes, models  # noqa: E402