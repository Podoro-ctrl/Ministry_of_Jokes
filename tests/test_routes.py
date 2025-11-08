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
    with app.app_context():
        from moj.models import User, Joke
        from moj import db
        user = User(username='edituser', email='edit@example.com')
        user.set_password('password')
        db.session.add(user)
        db.session.commit()
        joke = Joke(body='Original joke', author=user)
        db.session.add(joke)
        db.session.commit()
        joke_id = joke.id

    client.post(
        '/login',
        data={'username': 'edituser', 'password': 'password'},
        follow_redirects=True
    )
    response = client.post(
        f'/edit_joke/{joke_id}',
        data={'body': 'Updated joke'},
        follow_redirects=True
    )
    assert response.status_code == 200
    with app.app_context():
        joke = Joke.query.get(joke_id)
        assert joke.body == 'Updated joke'


def test_cannot_edit_others_joke(client, app):
    with app.app_context():
        from moj.models import User, Joke
        from moj import db
        user_a = User(username='usera', email='a@example.com')
        user_a.set_password('passworda')
        user_b = User(username='userb', email='b@example.com')
        user_b.set_password('passwordb')
        db.session.add_all([user_a, user_b])
        db.session.commit()
        joke = Joke(body='User A joke', author=user_a)
        db.session.add(joke)
        db.session.commit()
        joke_id = joke.id

    client.post(
        '/login',
        data={'username': 'userb', 'password': 'passwordb'},
        follow_redirects=True
    )
    response = client.post(
        f'/edit_joke/{joke_id}',
        data={'body': 'Attempted edit'},
        follow_redirects=True
    )
    assert response.status_code == 403
    with app.app_context():
        joke = Joke.query.get(joke_id)
        assert joke.body == 'User A joke'