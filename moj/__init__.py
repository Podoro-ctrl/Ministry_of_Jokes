import sys # <-- LINT ERROR (F401): 'sys' imported but unused.
from flask import Flask
from moj.config import Config
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

# LINT ERROR (E302): expected 2 blank lines, found 1
app = Flask(__name__)
app.config.from_object(Config)

db = SQLAlchemy(app)
migrate = Migrate(app, db)

try:
    # LINT ERROR (E722): do not use bare 'except'
    pass
except:
    # This is bad practice! We are doing it to test the linter.
    pass

from moj import routes, models
