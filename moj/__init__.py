import sys
from flask import Flask
from moj.config import Config
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager
from flask_cors import CORS

# Initialize extensions without app
db = SQLAlchemy()
migrate = Migrate()
login = LoginManager()
app = None  # Declare app at module level

def create_app(config_class=Config):
    global app  # Make it accessible globally
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Enable CORS for all routes and all origins (*)
    CORS(app)

    # Initialize extensions with app
    db.init_app(app)
    migrate.init_app(app, db)
    login.init_app(app)
    login.login_view = 'login'

    return app


# Create the app instance for Flask CLI
app = create_app()

# Import routes AFTER app is created
from moj import routes, models, commands, decorators