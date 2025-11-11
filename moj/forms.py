# In moj/forms.py
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField, SubmitField
from wtforms.validators import DataRequired, ValidationError, Email, EqualTo
from moj.models import User
from wtforms import TextAreaField
from wtforms.validators import Length


class LoginForm(FlaskForm):
    """Form for user login."""
    username = StringField('Username', validators=[DataRequired()])
    password = PasswordField('Password', validators=[DataRequired()])
    remember_me = BooleanField('Remember Me')
    submit = SubmitField('Sign In')


class RegistrationForm(FlaskForm):
    """Form for new user registration."""
    username = StringField('Username', validators=[DataRequired()])
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired()])
    password2 = PasswordField(
        'Repeat Password', validators=[DataRequired(), EqualTo('password')])
    submit = SubmitField('Register')

    # Custom validator
    def validate_username(self, username):
        user = User.query.filter_by(username=username.data).first()
        if user is not None:
            raise ValidationError('Please use a different username.')

    # Custom validator
    def validate_email(self, email):
        user = User.query.filter_by(email=email.data).first()
        if user is not None:
            raise ValidationError('Please use a different email address.')


class ChangePasswordForm(FlaskForm):
    """Form for changing the user's password."""
    old_password = PasswordField('Old Password', validators=[DataRequired()])
    new_password = PasswordField('New Password', validators=[DataRequired()])
    new_password2 = PasswordField(
        'Repeat New Password', validators=[DataRequired(), EqualTo('new_password')]
    )
    submit = SubmitField('Change Password')


class JokeForm(FlaskForm):
    """Form for submitting a new joke."""
    body = TextAreaField('Joke Body', validators=[
        DataRequired(), Length(min=1, max=280)])
    submit = SubmitField('Submit Joke')


class AdminJokeForm(JokeForm):
    """
    Extends the base JokeForm with a mandatory
    justification field for admin actions.
    """
    # We inherit 'body' and 'submit' from JokeForm

    # We just add the new field:
    justification = TextAreaField('Admin Justification',
                                  validators=[DataRequired(), Length(min=5, max=256)])

class AdminUserForm(FlaskForm):
    """Form for submitting a new admin joke."""
    user = TextAreaField('User', validators=[DataRequired()])
    role = TextAreaField('Role', validators=[DataRequired()])
    justification = TextAreaField(
        'Admin Justification', validators=[DataRequired(), Length(min=5, max=255)])
    submit = SubmitField('Update User Role')
    
    def validate_username(self, username):
        user = = User.query.filter_by(username=username.data).first()
        if user is None:
            raise ValidationError("Please enter a valid username.")

