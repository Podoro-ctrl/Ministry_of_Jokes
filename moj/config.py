import os

basedir = os.path.abspath(os.path.dirname(__file__))


class Config:
    """Set Flask configuration variables."""

    # CRITICAL: Flask-WTF (forms) requires a SECRET_KEY
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'you-will-never-guess-this-secret'

    # Database configuration
    SQLALCHEMY_DATABASE_URI = (
        os.environ.get('DATABASE_URL') or 'sqlite:///' + os.path.join(basedir, 'moj.db')
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Default to localhost for local testing. Override in production with environment variable.
    AI_SERVICE_URL = os.environ.get('AI_SERVICE_URL') or 'http://localhost:5001'