import os
from flask import Flask, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

# Get the absolute path of the directory this file is in
basedir = os.path.abspath(os.path.dirname(__file__))

app = Flask(__name__)

db = SQLAlchemy(app)
migrate = Migrate(app, db)

import models from project import models

# Use SQLite. The database file will be named 'moj.db'
# and stored in the same directory as this file.
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'moj.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
migrate = Migrate(app, db)
# --- End Database Configuration ---

@app.route("/")
def hello_world():
	"""
	A simple 'Hello World' endpoint to verify the app is
	running.
	"""
	return jsonify({
	"message": "Ministry of Jokes is now open!",
	"version": 0.1
})
