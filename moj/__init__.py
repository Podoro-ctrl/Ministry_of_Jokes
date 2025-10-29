from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from moj.config import Config

# Two blank lines before top-level code
app = Flask(__name__)
app.config.from_object(Config)

db = SQLAlchemy(app)
migrate = Migrate(app, db)

try:
    # Example of catching all exceptions correctly (avoid bare 'except')
    pass
except Exception:
    # This is intentionally catching all exceptions for testing
    pass

from moj import routes, models
