# Import the 'db' object from your main application file
# (e.g., from app import db  OR  from project import db)
# In moj/models.py
from moj import db
import datetime

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), index=True, unique=True, nullable=False)
    email = db.Column(db.String(120), index=True, unique=True, nullable=False)
    # Note: In a real app, this would be hashed and salted!
    password_hash = db.Column(db.String(128))
    # 'Joke' is the name of the class for the relationship
    jokes = db.relationship('Joke', backref='author', lazy='dynamic')

    def __repr__(self):
        return '<User {}>'.format(self.username)

class Joke(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    body = db.Column(db.String(280), nullable=False)
    timestamp = db.Column(db.DateTime, index=True, default=datetime.datetime.utcnow)
    # 'user.id' refers to the 'user' table and its 'id' column
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))

    def __repr__(self):
        return '<Joke {}>'.format(self.body)
