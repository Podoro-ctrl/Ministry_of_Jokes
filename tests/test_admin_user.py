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


def test_login_creates_log_entry(client):
    """GIVEN a valid user in the database,
       WHEN the client POSTs to /login with correct credentials,
       THEN a new UserAction row is created with action_type=UserAction.LOGIN
       and linked to that user.
    """
    # Arrange: Create a test user
    user = _create_user("alice", "alice@example.com", "password123")

    # Verify no login actions exist yet
    initial_count = UserAction.query.filter_by(
        action_type=UserAction.LOGIN
    ).count()
    assert initial_count == 0, "Should start with no login actions"

    # Act: Log in as the user
    resp = client.post(
        "/login",
        data={
            "username": "alice",
            "password": "password123",
            "remember_me": "y"
        },
        follow_redirects=True,
    )

    # Assert: Response is successful
    assert resp.status_code == 200

    # Assert: A UserAction was created for the login
    login_action = UserAction.query.filter_by(
        action_type=UserAction.LOGIN
    ).first()

    assert login_action is not None, "UserAction should have been created"
    assert login_action.user_id == user.id, "Action should be linked to the correct user"
    assert login_action.action_type == UserAction.LOGIN, "Action type should be LOGIN"
    assert login_action.target_type is None, "Login actions don't have a target_type"
    assert login_action.target_id is None, "Login actions don't have a target_id"
    assert login_action.details is None, "Login actions don't have details"


def test_admin_can_edit_user_role(client):
    """GIVEN a regular user and a logged-in admin_user,
       WHEN the admin_user POSTs to /admin/edit_user/<user_id> with a new role (and justification),
       THEN response is 200 after redirect, the user's role changes in the DB,
       AND a UserAction is created with the correct details.
    """
    # Arrange
    admin_user = _create_user("admin", "admin@example.com", "pw", role="admin")
    target = _create_user("alice", "alice@example.com", "pw", role="user")

    # Log in as admin
    _login(client, "admin", "pw")

    # Act: admin promotes 'alice' to admin
    resp = client.post(
        f"/admin/edit_user/{target.id}",
        data={
            "role": "admin",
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
    ).first()
    assert updated.role == "admin"
    assert action.details == "Promoting for moderation duties"

    # NEW: Verify that a UserAction was created
    action = UserAction.query.filter_by(
        action_type=UserAction.ADMIN_EDIT_USER
    ).first()

    assert action is not None, "UserAction should have been created"
    assert action.user_id == admin_user.id, "Action should be attributed to the admin"
    assert action.target_type == "User", "Target type should be 'User'"
    assert action.target_id == target.id, "Target ID should match the edited user"
    assert action.details == "Promoting for moderation duties", "Details should match justification"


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

    # Verify no UserAction was created (since the request was forbidden)
    action_count = UserAction.query.filter_by(
        action_type=UserAction.ADMIN_EDIT_USER
    ).count()
    assert action_count == 0, "No UserAction should be created for forbidden requests"
