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
    GIVEN a test client
    WHEN the '/edit_joke' route is requested (GET)
    THEN check that the joke gets edited upon post
    """
    # Create a user and log them in.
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

    # Create a joke.
    original_joke = (
        "There are 2 types of people in the world: "
        "those who understand binary, and those who don't."
    )

    client.post(
        "/submit_joke",
        data={"body": original_joke},
        follow_redirects=True,
    )

    with app.app_context():
        from moj.models import User, Joke

        user = User.query.filter_by(username="testuser").first()
        joke = (
            Joke.query.filter_by(author=user)
            .order_by(Joke.timestamp.desc()).
            first()
        )

        assert joke is not None
        joke_id = joke.id

    # Post new data to the /edit_joke/<joke_id> route.
    updated_joke = (
        "There are 10 types of people in the world: "
        "those who understand binary, and those who don't."
    )

    resp = client.post(
        f"/edit_joke/{joke_id}",
        data={"body": updated_joke},
        follow_redirects=True,
    )

    assert resp.status_code == 200

    # Check that the joke's body has been changed in the database.
    with app.app_context():
        from moj.models import Joke, db
        reloaded = db.session.get(Joke, joke_id)
        assert reloaded is not None
        assert reloaded.body == updated_joke


def test_cannot_edit_others_jokes(client, app):
    # Create two new users.
    client.post(
        "/register",
        data={
            "username": "user_a",
            "email": "usera@example.com",
            "password": "useraisthebest",
            "password2": "useraisthebest",
        },
        follow_redirects=True,
    )

    client.post(
        "/register",
        data={
            "username": "user_b",
            "email": "userb@example.com",
            "password": "userbisthebest",
            "password2": "userbisthebest",
        },
        follow_redirects=True,
    )

    with client:
        client.post(
            "/login",
            data={"username": "user_a", "password": "useraisthebest"},
            follow_redirects=True,
        )

        # Create a joke by user_a.
        original_joke = (
            "A programmer's wife tells him: "
            "'If you're at the store, buy some milk.' He never comes back."
        )

        client.post(
            "/submit_joke",
            data={"body": original_joke},
            follow_redirects=True,
        )

        with app.app_context():
            from moj.models import User, Joke
            user_a = User.query.filter_by(username="user_a").first()
            assert user_a is not None
            joke = (
                Joke.query.filter_by(author=user_a)
                .order_by(Joke.timestamp.desc())
                .first()
            )
            assert joke is not None
            joke_id = joke.id
            user_a_id = user_a.id

        client.post(
            "/logout",
            follow_redirects=True,
        )

        # Log in as user_b.
        login_resp = client.post(
            "/login",
            data={"username": "user_b", "password": "userbisthebest"},
            follow_redirects=False,
        )

        if login_resp.status_code == 302:
            client.get(login_resp.headers["Location"], follow_redirects=True)

        with client.session_transaction() as sess:
            assert "_user_id" in sess and sess["_user_id"], "user_b not logged in"
            assert str(sess["_user_id"]) != str(user_a_id), "still logged in as user_b"

        # Try to post to the edit_joke route for user_a's joke as user_b.
        updated_joke = (
            "A programmer's wife tells him: "
            "'While you're at the store, buy some milk.' He never comes back."
        )

        resp = client.post(
            f"/edit_joke/{joke_id}",
            data={"body": updated_joke},
            follow_redirects=False,
        )

        # Check that the response status code is 403 (Forbidden)
        # and that the joke's body was not changed.

        assert resp.status_code == 403
        
        with app.app_context():
            from moj.models import Joke, db
            reloaded = db.session.get(Joke, joke_id)
            assert reloaded is not None
            assert reloaded.body == original_joke
