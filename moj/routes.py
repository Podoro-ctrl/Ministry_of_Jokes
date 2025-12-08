from moj import app, db
from flask import render_template, redirect, url_for, request, flash, abort, jsonify
from flask_login import login_user, logout_user, current_user, login_required
from moj.decorators import admin_required, author_required
from moj.models import User, Joke, Rating, UserAction
from moj.forms import (
    LoginForm,
    RegistrationForm,
    JokeForm,
    ChangePasswordForm,
    AdminJokeForm,
    AdminUserForm,
    RatingForm,
)
import requests
import os


@app.route('/')
@app.route('/index')
@login_required
def index():
    """Renders the main index.html page with a feed of jokes."""
    # 1. Query the database
    jokes_list = Joke.query.order_by(Joke.timestamp.desc()).all()

    # 2. Pass the list to the template
    return render_template('index.html', title='Home', jokes=jokes_list)


@app.route('/submit_joke', methods=['GET', 'POST'])
@login_required
def submit_joke():
    form = JokeForm()

    if form.validate_on_submit():

        ai_rating = None
        ai_score = None

        ai_url = app.config.get('AI_SERVICE_URL')
        try:
            response = requests.post(
                f"{ai_url}/rate_joke",
                json={'body': form.body.data},
                timeout=2
            )

            if response.status_code == 200:
                ai_data = response.json()  # e.g., {"rating": "Dad Joke", "score": 2}
                ai_rating = ai_data.get("rating")
                ai_score = ai_data.get("score")

                flash(
                    f"AI Analysis: {ai_rating} (Score: {ai_score})",
                    "info"
                )
            else:
                flash("AI Service returned an error.", "warning")

            # 1. Initialize variables with safe defaults (None)
            ai_rating = None
            ai_score = None

            # 2. Assign if API call was successful
            if api_resp.status_code == 200:
                ai_data = api_resp.json()
                ai_rating = ai_data.get('rating')
                ai_score = ai_data.get('score')

            # 3. Create the Joke object
            joke = Joke(
                body=form.body.data,
                author=current_user,
                ai_rating=ai_rating,  # <-- New Field
                ai_score=ai_score     # <-- New Field
            )
            db.session.add(joke)
        except requests.exceptions.RequestException:
            flash("AI Service unavailable. Joke saved without AI rating.", "warning")

        joke = Joke(
            body=form.body.data,
            author=current_user,
            ai_rating=ai_rating,   # NEW FIELD
            ai_score=ai_score      # NEW FIELD
        )

        db.session.add(joke)
        db.session.commit()

        flash("Your joke has been submitted!", "success")
        return redirect(url_for('index'))

    return render_template('submit_joke.html', title='Submit Joke', form=form)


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
        new_action = UserAction(
            user=current_user,
            action_type=UserAction.LOGIN
        )
        db.session.add(new_action)
        db.session.commit()

        # 2. LOG THE USER LOGIN (Core Task 2)
        new_action = UserAction(
            user=current_user,
            action_type=UserAction.LOGIN  # Use the constant
        )
        db.session.add(new_action)
        db.session.commit()

        return redirect(url_for('index'))

    return render_template('login.html', title='Sign In', form=form)  # Pass 'form'


@app.route('/logout')
def logout():
    logout_user()
    return redirect(url_for('login'))  # Send them to login page


@app.route('/change_password', methods=['GET', 'POST'])
@login_required
def change_password():
    form = ChangePasswordForm()
    if form.validate_on_submit():
        if not current_user.check_password(form.old_password.data):
            flash('Incorrect old password.')
            return redirect(url_for('change_password'))

        current_user.set_password(form.new_password.data)
        db.session.commit()
        flash('Your password has been changed successfully.')
        return redirect(url_for('profile', username=current_user.username))

    return render_template('change_password.html',
                           title='Change Password',
                           form=form)


@app.route('/staff_lounge')
@login_required  # This is the AuthN (authentication) check
def staff_lounge():
    return f"Welcome to the staff lounge, {current_user.username}!"


@app.route('/admin_panel')
@login_required
@admin_required
def admin_panel():
    users = User.query.order_by(User.username).all()
    jokes = Joke.query.order_by(Joke.timestamp.desc()).all()

    # A clean, fast, and maintainable query
    admin_types = [UserAction.ADMIN_EDIT_JOKE, UserAction.ADMIN_EDIT_USER]
    actions = UserAction.query.filter(
        UserAction.action_type.in_(admin_types)  # Using .in_()
    ).order_by(UserAction.timestamp.desc()).all()

    return render_template(
        'admin_panel.html',
        title="Admin Panel",
        users=users,
        jokes=jokes,
        actions=actions,
    )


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

    return render_template('register.html', title='Register', form=form)


@app.route('/profile/<username>')  # <-- This is a dynamic route!
@login_required
def profile(username):
    """
    Shows a user's profile page, complete with their jokes.
    """
    # 1. Query for the user, or return a 404
    #    This is the "R" in CRUD for the User model.
    user = User.query.filter_by(username=username).first_or_404()

    # 2. Query for that user's jokes
    #    This is the "R" in CRUD for the Joke model, filtered!
    jokes = Joke.query.filter_by(
        author=user
    ).order_by(Joke.timestamp.desc()).all()

    # 3. Pass the user and their jokes to the template
    return render_template('profile.html', user=user, jokes=jokes)


@app.route('/edit_joke/<int:joke_id>', methods=['GET', 'POST'])
@login_required
@author_required
def edit_joke(joke_id):
    """Edit an existing joke."""
    joke = Joke.query.get_or_404(joke_id)

    form = JokeForm()

    if form.validate_on_submit():
        # Update and save
        joke.body = form.body.data.strip()
        db.session.commit()
        flash('Your joke has been updated!', 'success')
        return redirect(url_for('profile', username=current_user.username))

    elif request.method == 'GET':
        # Pre-populate on initial load
        form.body.data = joke.body

    return render_template('edit_joke.html',
                           title='Edit Joke',
                           form=form,
                           joke=joke)


@app.route('/rate_joke/<int:joke_id>', methods=['GET', 'POST'])
@login_required
def rate_joke(joke_id):
    joke = Joke.query.get_or_404(joke_id)
    form = RatingForm()

    # --- RBAC / Business Logic Checks ---
    # 1. You can't rate your own joke
    if joke.author == current_user:
        flash("You cannot rate your own joke.", "error")
        return redirect(url_for('index'))

    # 2. You can only rate a joke once
    existing_rating = Rating.query.filter_by(
        user_id=current_user.id,
        joke_id=joke.id,
    ).first()
    if existing_rating:
        flash("You have already rated this joke.", "info")
        return redirect(url_for('index'))
    # --- End Checks ---

    if form.validate_on_submit():
        new_rating = Rating(
            score=form.score.data,
            user_id=current_user.id,
            joke_id=joke.id,
        )
        db.session.add(new_rating)
        db.session.commit()
        flash("Your rating has been submitted!", "success")
        return redirect(url_for('index'))

    return render_template(
        'rate_joke.html',
        title='Rate Joke',
        form=form,
        joke=joke,
    )


@app.route('/delete_joke/<int:joke_id>', methods=['POST'])
@login_required
def delete_joke(joke_id):
    """Delete an existing joke - POST only."""
    joke = Joke.query.get_or_404(joke_id)

    # Only the author can delete
    if joke.author != current_user:
        abort(403)

    db.session.delete(joke)
    db.session.commit()
    flash('Joke deleted.', 'success')
    return redirect(url_for('profile', username=current_user.username))


@app.route('/admin/edit_joke/<int:joke_id>', methods=['GET', 'POST'])
@login_required
@admin_required  # (from A12)
def admin_edit_joke(joke_id):
    # 1. RBAC Check
    joke = Joke.query.get_or_404(joke_id)
    form = AdminJokeForm()  # <-- Use the new admin form

    if form.validate_on_submit():
        # 2. Perform the action
        joke.body = form.body.data

        new_action = UserAction(
            user=current_user,
            action_type=UserAction.ADMIN_EDIT_JOKE,  # <-- Use the constant!
            target_type="Joke",
            target_id=joke.id,
            details=form.justification.data  # <-- Save the justification!
        )
        db.session.add(new_action)

        db.session.commit()

        flash('Admin edit successful. Action logged.')
        return redirect(url_for('admin_panel'))

    elif request.method == 'GET':
        form.body.data = joke.body

    return render_template(
        'admin_edit_joke.html',
        title='Admin Edit Joke',
        form=form,
        joke=joke,
    )


@app.route('/admin/edit_user/<int:user_id>', methods=['GET', 'POST'])
@login_required
@admin_required
def admin_edit_user(user_id):
    """Admin can edit user attributes like role."""
    # Query for the user being edited (404 if missing)
    user = User.query.get_or_404(user_id)

    form = AdminUserForm()

    if form.validate_on_submit():
        # Update role if it changed
        if user.role != form.role.data:
            user.role = form.role.data

        new_action = UserAction(
            user=current_user,
            action_type=UserAction.ADMIN_EDIT_USER,
            target_type="User",
            target_id=user.id,
            details=form.justification.data
        )

        db.session.add(new_action)

        # Commit saves all changes (and any audit log you add later)
        # 3. LOG THE ADMIN ACTION (Core Task 1)
        new_action = UserAction(
            user=current_user,
            action_type=UserAction.ADMIN_EDIT_USER,  # Use the constant!
            target_type="User",
            target_id=user.id,
            details=form.justification.data  # Save the justification!
        )
        db.session.add(new_action)

        # Commit saves all changes (user role update + audit log)
        db.session.commit()

        flash(f"Updated {user.username}'s role to '{user.role}'. Action logged.", 'success')
        return redirect(url_for('admin_panel'))

    elif request.method == 'GET':
        # Pre-populate current role on initial load
        form.role.data = user.role

    return render_template(
        'admin_edit_user.html',
        title='Edit User (Admin)',
        form=form,
        user=user,
    )


@app.route('/my_activity')
@login_required
def my_activity():
    """Display the current user's activity log."""
    # Query for all actions by the current user, most recent first
    actions = UserAction.query.filter_by(
        user=current_user
    ).order_by(UserAction.timestamp.desc()).all()

    return render_template(
        'my_activity.html',
        title='My Activity',
        actions=actions
    )


@app.route('/api/jokes', methods=['GET'])
def api_jokes():
    jokes = Joke.query.order_by(Joke.timestamp.desc()).all()

    jokes_list = []
    for joke in jokes:
        jokes_list.append({
            'id': joke.id,
            'body': joke.body,
            'timestamp': joke.timestamp.isoformat() if joke.timestamp else None,
            'author_username': joke.author.username,
            'ai_rating': joke.ai_rating
            # NOTE: Only expose data you want the public to see!
        })

    return jsonify({'jokes': jokes_list, 'count': len(jokes_list)})
