import sys # <-- LINT ERROR (F401): 'sys' imported but unused.
import os

basedir = os.path.abspath(os.path.dirname(__file__))

# LINT ERROR (E302): expected 2 blank lines, found 1
class Config:
    """Set Flask configuration variables."""
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'you-will-never-guess'
    
    # Database configuration
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or         'sqlite:///' + os.path.join(basedir, 'app.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
# <-- LINT ERROR (W292): no newline at end of file. You must add one!