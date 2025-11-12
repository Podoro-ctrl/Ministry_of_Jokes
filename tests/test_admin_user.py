import pytest
from moj import db
from moj.models import User


@pytest.fixture
def admin_user(client):
    """Create and log in an admin user."""
    admin = User(username="admin_user", email="admin@example.com", role="admin")
    admin.set_password("adminpass")
    db.session.add(admin)
    db.session.commit()
    client.post("/login", data={"username": "admin_user", "password": "adminpass"})
    return admin


@pytest.fixture
def regular_user():
    """Create a regular user."""
    user = User(username="regular_user", email="user@example.com", role="user")
    user.set_password("userpass")
    db.session.add(user)
    db.session.commit()
    return user


def test_admin_can_edit_user_role(client, admin_user, regular_user):
    """
    GIVEN: a regular user and a logged-in admin_user.
    WHEN: the admin_user POSTs to /admin/edit_user/<user_id> with a new role.
    THEN: the response redirects (302), and the user's role in the database changes.
    """
    response = client.post(
        f"/admin/edit_user/{regular_user.id}",
        data={"role": "moderator", "submit": True},
        follow_redirects=True,
    )

    assert response.status_code == 200  # successful redirect
    db.session.refresh(regular_user)
    assert regular_user.role == "moderator"


def test_user_cannot_edit_user_role(client):
    """
    GIVEN: user_A and a logged-in user_B (non-admin).
    WHEN: user_B attempts to POST to /admin/edit_user/<user_A_id>.
    THEN: response is 403 Forbidden, and user_A.role is unchanged.
    """
    user_a = User(username="user_a", email="a@example.com", role="user")
    user_a.set_password("passa")

    user_b = User(username="user_b", email="b@example.com", role="user")
    user_b.set_password("passb")

    db.session.add_all([user_a, user_b])
    db.session.commit()

    # Log in as non-admin user_b
    client.post("/login", data={"username": "user_b", "password": "passb"})

    # Attempt to edit user_a’s role
    response = client.post(
        f"/admin/edit_user/{user_a.id}",
        data={"role": "admin", "submit": True},
        follow_redirects=True,
    )

    assert response.status_code == 403
    db.session.refresh(user_a)
    assert user_a.role == "user"
