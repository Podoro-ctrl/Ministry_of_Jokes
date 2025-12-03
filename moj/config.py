import os


basedir = os.path.abspath(os.path.dirname(__file__))


class Config:
    """Set Flask configuration variables."""

    # CRITICAL: Flask-WTF (forms) requires a SECRET_KEY
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'you-will-never-guess-this-secret'

    # This will grab the Postgres URL from docker-compose (via DATABASE_URL)
    # Falls back to local SQLite if not provided.
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
        'sqlite:///' + os.path.join(basedir, 'moj.db')

    SQLALCHEMY_TRACK_MODIFICATIONS = False