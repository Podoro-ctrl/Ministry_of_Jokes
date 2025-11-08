def test_hello_world(client):
    """
    GIVEN a configured test client (from conftest.py)
    WHEN the '/' route is requested (GET)
    THEN check that the response is a 302 (redirect)
    """
    # The index route is now protected by @login_required
    # An unauthenticated client should be redirected.
    response = client.get('/')
    assert response.status_code == 302
    assert 'login' in response.location  # Check that it redirects to login


def test_edit_joke(client, app):
    """
    GIVEN a logged-in user who has submitted a joke
    WHEN they POST updated text to /edit_joke/<joke_id>
    THEN the joke body should be updated in the database
    """
    from moj.models import User, Joke
    from moj import db

    # 1. Create and log in a user
    with app.app_context():
        user = User(username='testuser', email='test@example.com')
        user.set_password('password')
        db.session.add(user)
        db.session.commit()

        # Create a joke for this user
        joke = Joke(body='Original Joke', author=user)
        db.session.add(joke)
        db.session.commit()
        joke_id = joke.id

    # Log in the user
    client.post(
        '/login', data={'username': 'testuser', 'password': 'password'}, follow_redirects=True)

    # 2. Update the joke via POST
    response = client.post(
        f'/edit_joke/{joke_id}', data={'body': 'Updated Joke'}, follow_redirects=True)
    assert response.status_code == 200

    # 3. Check that the joke body was updated in the database
    with app.app_context():
        updated_joke = Joke.query.get(joke_id)
        assert updated_joke.body == 'Updated Joke'


def test_cannot_edit_others_joke(client, app):
    """
    GIVEN two users (user_a and user_b)
    WHEN user_b tries to edit a joke owned by user_a
    THEN the response should be 403 and the joke should not change
    """
    from moj.models import User, Joke
    from moj import db

    with app.app_context():
        # Create both users
        user_a = User(username='user_a', email='a@example.com')
        user_a.set_password('password')
        user_b = User(username='user_b', email='b@example.com')
        user_b.set_password('password')
        db.session.add_all([user_a, user_b])
        db.session.commit()

        # Create a joke for user_a
        joke = Joke(body='User A Joke', author=user_a)
        db.session.add(joke)
        db.session.commit()
        joke_id = joke.id

    # Log in as user_b
    client.post(
        '/login', data={'username': 'user_b', 'password': 'password'}, follow_redirects=True)

    # Try to edit user_a's joke
    response = client.post(
        f'/edit_joke/{joke_id}', data={'body': 'User B Tries Edit'}, follow_redirects=True)
    assert response.status_code == 403  # Forbidden

    # Check the joke is unchanged
    with app.app_context():
        same_joke = Joke.query.get(joke_id)
        assert same_joke.body == 'User A Joke'
