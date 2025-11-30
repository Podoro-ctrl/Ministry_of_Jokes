from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField, SubmitField, SelectField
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
        'Repeat Password', validators=[DataRequired(), EqualTo('password')]
    )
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
    body = TextAreaField(
        'Joke Body',
        validators=[DataRequired(), Length(min=1, max=280)],
    )
    submit = SubmitField('Submit Joke')


class AdminJokeForm(JokeForm):
    """
    Extends the base JokeForm with a mandatory
    justification field for admin actions.
    """
    # We inherit 'body' and 'submit' from JokeForm
    justification = TextAreaField(
        'Admin Justification',
        validators=[DataRequired(), Length(min=5, max=256)],
    )


class AdminUserForm(FlaskForm):
    """Form for admins to edit user attributes."""
    role = SelectField(
        'Role',
        choices=[('user', 'User'), ('admin', 'Admin')],
        validators=[DataRequired()]
    )
    justification = TextAreaField(
        'Justification',
        validators=[
            DataRequired(),
            Length(min=10, max=256, message="Justification must be between 10 and 256 characters.")
        ]
    )
    justification = TextAreaField(
        'Admin Justification',
        validators=[DataRequired(), Length(min=5, max=256)],
    )
    force_reset = BooleanField('Require password reset on next login')
    submit = SubmitField('Save')


class RatingForm(FlaskForm):
    """Form for submitting a rating for a joke."""
    # We use 'coerce=int' to make sure the data comes back as a number
    score = SelectField(
        'Rating (1-5)',
        choices=[
            (1, '1 Star'),
            (2, '2 Stars'),
            (3, '3 Stars'),
            (4, '4 Stars'),
            (5, '5 Stars'),
        ],
        coerce=int,
    )
    submit = SubmitField('Submit Rating')
