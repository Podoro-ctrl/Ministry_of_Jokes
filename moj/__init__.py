from flask import Flask
from moj.config import Config
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate


app = Flask(__name__)
app.config.from_object(Config)

db = SQLAlchemy(app)
migrate = Migrate(app, db)

try:
    # Placeholder for code that may raise exceptions
    pass
except Exception:  # Explicit exception instead of bare except
    # This is bad practice! We are doing it to test the linter.
    pass


from moj import routes, models  # noqa: E402