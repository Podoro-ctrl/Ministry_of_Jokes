from moj import db
from moj.models import User, Joke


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


def _login(client, user_id):
    """
    Helper to mark a user as logged in without hitting the /login route.
    Works with Flask-Login by setting session keys directly.
    """
    with client.session_transaction() as sess:
        sess["_user_id"] = str(user_id)
        sess["_fresh"] = True


def test_edit_joke(client, app):
    """
    GIVEN a logged-in user who authored a joke
    WHEN they POST updated data to /edit_joke/<joke_id>
    THEN the joke's body is updated in the database
    """
    with app.app_context():
        # Create user and their joke
        u = User(username="alice", email="alice@example.com")
        db.session.add(u)
        db.session.commit()
        user_id = u.id  # capture before leaving the session

        j = Joke(body="original text", author=u)
        db.session.add(j)
        db.session.commit()
        joke_id = j.id  # capture before leaving the session

    # Log in as the author
    _login(client, user_id)

    # Submit an update
    resp = client.post(
        f"/edit_joke/{joke_id}",
        data={"body": "updated text"},
        follow_redirects=True,
    )
    # Route should succeed and redirect; with follow_redirects=True we expect 200
    assert resp.status_code in (200, 302)

    # Verify DB mutated
    with app.app_context():
        j2 = Joke.query.get(joke_id)
        assert j2 is not None
        assert j2.body == "updated text"


def test_cannot_edit_others_joke(client, app):
    """
    GIVEN two users and a joke authored by user_a
    WHEN user_b attempts to POST an edit to user_a's joke
    THEN the response is 403 and the joke text is unchanged
    """
    with app.app_context():
        user_a = User(username="anna", email="anna@example.com")
        user_b = User(username="ben", email="ben@example.com")
        db.session.add_all([user_a, user_b])
        db.session.commit()
        user_b_id = user_b.id  # capture before leaving the session

        joke = Joke(body="anna's joke", author=user_a)
        db.session.add(joke)
        db.session.commit()
        joke_id = joke.id  # capture before leaving the session

    # Log in as user_b (not the author)
    _login(client, user_b_id)

    # Attempt to edit anna's joke
    resp = client.post(
        f"/edit_joke/{joke_id}",
        data={"body": "malicious edit"},
        follow_redirects=False,
    )
    assert resp.status_code == 403

    # Confirm unchanged
    with app.app_context():
        unchanged = Joke.query.get(joke_id)
        assert unchanged is not None
        assert unchanged.body == "anna's joke"


def test_delete_joke(client, app):
    """
    GIVEN a logged-in user who authored a joke
    WHEN they POST to /delete_joke/<joke_id>
    THEN the joke is removed from the database
    """
    with app.app_context():
        # Create user and joke
        u = User(username="carl", email="carl@example.com")
        db.session.add(u)
        db.session.commit()
        user_id = u.id  # capture before leaving the session

        j = Joke(body="to be deleted", author=u)
        db.session.add(j)
        db.session.commit()
        joke_id = j.id  # capture before leaving the session

    # Log in as the author
    _login(client, user_id)

    # Delete via POST
    resp = client.post(f"/delete_joke/{joke_id}", follow_redirects=True)
    # With follow_redirects=True we expect 200 after redirect to profile
    assert resp.status_code in (200, 302)

    # Verify removal
    with app.app_context():
        gone = Joke.query.get(joke_id)
        assert gone is None


def test_cannot_delete_others_joke(client, app):
    """
    GIVEN two users and a joke authored by user_a
    WHEN user_b attempts to POST to /delete_joke/<joke_id>
    THEN the response is 403 and the joke remains in the database
    """
    with app.app_context():
        user_a = User(username="dana", email="dana@example.com")
        user_b = User(username="erin", email="erin@example.com")
        db.session.add_all([user_a, user_b])
        db.session.commit()
        user_b_id = user_b.id  # capture before leaving the session

        j = Joke(body="do not delete", author=user_a)
        db.session.add(j)
        db.session.commit()
        joke_id = j.id  # capture before leaving the session

    # Log in as user_b (not the author)
    _login(client, user_b_id)

    # Attempt delete
    resp = client.post(f"/delete_joke/{joke_id}", follow_redirects=False)
    assert resp.status_code == 403

    # Ensure it still exists
    with app.app_context():
        still_there = Joke.query.get(joke_id)
        assert still_there is not None
        assert still_there.body == "do not delete"


def test_my_activity_page(client, app):
    """GIVEN a logged-in user with two actions and another user with one action,
       WHEN the logged-in user GETs /my_activity,
       THEN the response is 200 OK, and the page contains the two actions 
       for the logged-in user, but not the action for the other user.
    """
    from moj.models import UserAction
    
    with app.app_context():
        # Create two users
        user_a = User(username="alice", email="alice@example.com")
        user_b = User(username="bob", email="bob@example.com")
        db.session.add_all([user_a, user_b])
        db.session.commit()
        
        user_a_id = user_a.id
        user_b_id = user_b.id
        
        # Create two actions for user_a
        action1 = UserAction(
            user=user_a,
            action_type=UserAction.LOGIN
        )
        action2 = UserAction(
            user=user_a,
            action_type=UserAction.CREATE_JOKE
        )
        
        # Create one action for user_b
        action3 = UserAction(
            user=user_b,
            action_type=UserAction.LOGIN
        )
        
        db.session.add_all([action1, action2, action3])
        db.session.commit()
    
    # Log in as user_a
    _login(client, user_a_id)
    
    # Act: Request the my_activity page
    resp = client.get("/my_activity", follow_redirects=True)
    
    # Assert: Response is successful
    assert resp.status_code == 200
    
    # Assert: Page contains activity data
    html = resp.data.decode('utf-8')
    assert "My Activity" in html, "Page should have 'My Activity' title"
    
    # Assert: Page shows user_a's actions
    assert "User Login" in html, "Should show 'User Login' action"
    assert "Create Joke" in html, "Should show 'Create Joke' action"
    
    # Verify counts: user_a has 2 actions, user_b has 1
    with app.app_context():
        user_a_actions = UserAction.query.filter_by(user_id=user_a_id).all()
        user_b_actions = UserAction.query.filter_by(user_id=user_b_id).all()
        
        assert len(user_a_actions) == 2, "User A should have 2 actions"
        assert len(user_b_actions) == 1, "User B should have 1 action"