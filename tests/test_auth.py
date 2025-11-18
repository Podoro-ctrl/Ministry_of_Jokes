from moj.models import User, UserAction
from moj import db


def test_register_new_user(client):
    """
    GIVEN a client and a new user's details
    WHEN the '/register' route is posted to (POST)
    THEN check that the user is created in the database and they are
            redirected to the login page.
    """
    # 1. Post the form data to the register route
    response = client.post('/register', data={
        'username': 'newuser',
        'email': 'new@example.com',
        'password': 'password123',
        'password2': 'password123'
    }, follow_redirects=True)  # <-- 'follow_redirects' is key!

    # 2. Check the response
    assert response.status_code == 200
    # Check that we were redirected to the login page
    assert b'Sign In' in response.data
    assert b'Congratulations' in response.data  # Check for flash message

    # 3. Check the database
    user = User.query.filter_by(username='newuser').first()
    assert user is not None
    assert user.email == 'new@example.com'
    assert user.check_password('password123')
    assert not user.check_password('wrongpassword')


def test_login_and_logout_user(client, app):
    """
    GCIVEN a client and a test user
    WHEN the '/login' and '/logout' routes are used
    THEN check that the user session is managed correctly.
    """
    # --- Create a test user in the database ---
    # We need a user to log in *with*
    with app.app_context():
        user = User(username='testuser', email='test@example.com')
        user.set_password('testpassword')
        db.session.add(user)
        db.session.commit()

    # --- Test Login ---
    response = client.post('/login', data={
        'username': 'testuser',
        'password': 'testpassword'
    }, follow_redirects=True)

    assert response.status_code == 200
    assert b'Home' in response.data  # Redirected to index
    assert b'Sign In' not in response.data  # Login link is gone
    assert b'Logout' in response.data  # Logout link appears

    # --- Test Logout ---
    response = client.get('/logout', follow_redirects=True)

    assert response.status_code == 200
    assert b'Sign In' in response.data  # Redirected to login
    assert b'Logout' not in response.data  # Logout link is gone


def test_change_password(client, app):
    """Test that a logged-in user can change their password."""

    # 1. Register a new user
    client.post(
        "/register",
        data={
            "username": "testuser",
            "email": "test@example.com",
            "password": "oldpassword",
            "password2": "oldpassword",
        },
        follow_redirects=True,
    )

    # 2. Log in with the old password
    client.post(
        "/login",
        data={"username": "testuser", "password": "oldpassword"},
        follow_redirects=True,
    )

    # 3. Change password (correct old password)
    response = client.post(
        "/change_password",
        data={
            "old_password": "oldpassword",
            "new_password": "newpassword",
            "new_password2": "newpassword",
        },
        follow_redirects=True,
    )

    # Assert success message appears
    assert b"Your password has been changed successfully." in response.data

    # 4. Log out
    client.get("/logout", follow_redirects=True)

    # 5. Try logging in with old password → should fail
    response = client.post(
        "/login",
        data={"username": "testuser", "password": "oldpassword"},
        follow_redirects=True,
    )
    assert b"Invalid username or password" in response.data

    # 6. Log in with new password → should succeed
    response = client.post(
        "/login",
        data={"username": "testuser", "password": "newpassword"},
        follow_redirects=True,
    )
    assert b"Home" in response.data or b"Your Jokes" in response.data


def test_login_creates_log_entry(client):
    '''
    GIVEN: a valid user in the database
    WHEN: the client posts to /login with the correct credentials
    THEN: a new UserAction row is created in the database with the a
    ction_type=UserAction.LOGIN and linked to that user
    '''
    # Create a new user and log them in.
    client.post(
        "/register",
        data={
            "username": "testuser",
            "email": "test@example.com",
            "password": "password",
            "password2": "password",
        },
        follow_redirects=True,
    )

    client.post(
        "/login",
        data={"username": "testuser", "password": "password"},
        follow_redirects=True,
    )

    user = User.query.filter_by(username="testuser").first()

    action = UserAction.query.filter_by(
        action_type=UserAction.LOGIN,
        user_id=user.id,
    ).first()
    
    db.session.commit()

    assert action is not None
    assert action.user_id == user.id
