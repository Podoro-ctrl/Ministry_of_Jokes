import pytest

from moj import app, db
from moj.models import User, UserAction


@pytest.fixture
def test_app():
    # Isolate config for tests
    app.config.update(
        TESTING=True,
        WTF_CSRF_ENABLED=False,            # allow posting forms without CSRF token
        SQLALCHEMY_DATABASE_URI="sqlite:///:memory:",
        SERVER_NAME="localhost",           # helps url_for in tests if needed
    )
    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()


@pytest.fixture
def client(test_app):
    return test_app.test_client()


def _create_user(username, email, password, role="user"):
    u = User(username=username, email=email, role=role)
    u.set_password(password)
    db.session.add(u)
    db.session.commit()
    return u


def _login(client, username, password):
    return client.post(
        "/login",
        data={"username": username, "password": password, "remember_me": "y"},
        follow_redirects=True,
    )


def test_admin_can_edit_user_role(client):
    """GIVEN a regular user and a logged-in admin_user,
       WHEN the admin_user POSTs to /admin/edit_user/<user_id> with a new role (and justification),
       THEN response is 200 after redirect and the user's role changes in the DB.
    """
    # Arrange
    _create_user("admin", "admin@example.com", "pw", role="admin")
    target = _create_user("alice", "alice@example.com", "pw", role="user")

    # Log in as admin
    _login(client, "admin", "pw")

    # Act: admin promotes 'alice' to admin
    resp = client.post(
        f"/admin/edit_user/{target.id}",
        data={
            "role": "admin",
            # Extra fields are ignored by WTForms if not present in the form
            "justification": "Promoting for moderation duties",
            "submit": "Save",
        },
        follow_redirects=True,
    )

    # Assert: redirect landed on admin panel (200) and role updated
    assert resp.status_code == 200

    # Re-load from DB to verify change
    updated = User.query.get(target.id)
    action = UserAction.query.filter_by(
        action_type=UserAction.ADMIN_EDIT_USER,
        target_user_id=target.id
    ).first()
    assert updated.role == "admin"
    assert action.details == "Promoting for moderation duties"


def test_user_cannot_edit_user_role(client):
    """GIVEN a regular user_A and a logged-in user_B,
       WHEN user_B attempts to POST to /admin/edit_user/<user_A_id>,
       THEN response is 403 and user_A's role does not change.
    """
    # Arrange: two non-admin users
    user_a = _create_user("alice", "alice@example.com", "pw", role="user")
    _create_user("bob", "bob@example.com", "pw", role="user")

    # Log in as user_b (not an admin)
    _login(client, "bob", "pw")

    # Act: user_b attempts to change alice's role
    resp = client.post(
        f"/admin/edit_user/{user_a.id}",
        data={"role": "admin", "submit": "Save"},
        follow_redirects=False,   # We expect a direct 403
    )

    # Assert: forbidden and no change
    assert resp.status_code == 403
    unchanged = User.query.get(user_a.id)
    assert unchanged.role == "user"
