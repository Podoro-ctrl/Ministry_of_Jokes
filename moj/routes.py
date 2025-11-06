from moj import app, db
from flask import render_template, redirect, url_for, request, flash, abort
from flask_login import login_user, logout_user, current_user, login_required
from moj.models import User, Joke
from moj.forms import LoginForm, RegistrationForm, ChangePasswordForm


@app.route('/')
@app.route('/index')
@login_required  # Now the index requires you to be logged in!
def index():
    return render_template('index.html', title='Home')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('index'))

    form = LoginForm()  # Instantiate the form
    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()
        if user is None or not user.check_password(form.password.data):
            flash('Invalid username or password')
            return redirect(url_for('login'))
        login_user(user, remember=form.remember_me.data)
        return redirect(url_for('index'))

    return render_template('login.html', title='Sign In', form=form)  # Pass 'form'


@app.route('/logout')
def logout():
    logout_user()
    return redirect(url_for('login'))  # Send them to login page


@app.route('/staff_lounge')
@login_required  # This is the AuthN (authentication) check
def staff_lounge():
    return f"Welcome to the staff lounge, {current_user.username}!"


@app.route('/admin_panel')
@login_required  # 1. They must be logged in...
def admin_panel():
    # 2. ...and they MUST be an admin! (AuthZ)
    if current_user.role != 'admin':
        abort(403)  # "Forbidden" error

    return f"Welcome to the ADMIN PANEL, {current_user.username}."


@app.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('index'))

    form = RegistrationForm()  # Instantiate the form
    if form.validate_on_submit():
        user = User(username=form.username.data, email=form.email.data)
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.commit()
        flash('Congratulations, you are now a registered user!')
        return redirect(url_for('login'))

    return render_template('register.html', title='Register', form=form)  # Pass 'form'

@app.route('/change_password', methods=['GET', 'POST'])
@login_required
def change_password():
    form = ChangePasswordForm()
    if form.validate_on_submit():
        # 1) Verify current password
        if not current_user.check_password(form.old_password.data):
            flash('Current password is incorrect.', 'error')
        # 2) Optional sanity check: prevent reusing the same password
        elif form.old_password.data == form.new_password.data:
            flash('New password must be different from the current password.', 'warning')
        else:
            # 3) Set and persist the new password
            current_user.set_password(form.new_password.data)
            db.session.commit()
            flash('Your password has been updated.', 'success')
            return redirect(url_for('index'))
    return render_template('change_password.html', title='Change Password', form=form)