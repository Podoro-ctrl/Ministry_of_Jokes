from moj.models import User
from moj import db


def test_admin_can_edit_user_role(client):
    """
    GIVEN: A regular user and a logged-in admin_user.
    WHEN: The admin_user POSTs to /admin/nedit_user/<user_id> with a new role and
    justification
    THEN: The response is a 200 after a successful redirect, the user.role in the
    database is changed.
    """
    # 1. Register a new user and an admin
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
        "/register",
        data={
            "username": "testadmin",
            "email": "admin@admin.com",
            "password": "testadminpassword",
            "password2": "testadminpassword",
        },
        follow_redirects=True,
    )

    admin = User.query.filter_by(username="testadmin").first()
    admin.role = "admin"
    db.session.commit()

    # 2. Log in with the admin account
    client.post(
        "/login",
        data={"username": "testadmin", "password": "testadminpassword"},
        follow_redirects=True,
    )

    # 3. Change the regular user to an admin
    target = User.query.filter_by(username="testuser").first()
    response = client.post(
        f"/admin/edit_user/{target.id}",
        data={
            "user": "testuser",
            "role": "admin",
            "justification": "testing feature",
        },
        follow_redirects=True,
    )

    user = User.query.filter_by(username="testuser").first()

    # Assert successful process
    assert response.status_code == 200
    assert user.role == "admin"


def test_user_cannot_edit_user_role(client):
    """
    GIVEN: A regular user_a and a logged-in user_b.
    WHEN: user_b attempts to POST to /admin/edit_user/<user_a_id>
    THEN: The response is 403 Forbidden and the user_A.role is not changed.
    """
    # 1. Register a new user and an admin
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
        "/register",
        data={
            "username": "testuser2",
            "email": "test2@example.com",
            "password": "password",
            "password2": "password",
        },
        follow_redirects=True,
    )

    # 2. Log in with the user_b account
    client.post(
        "/login",
        data={"username": "testuser2", "password": "password"},
        follow_redirects=True,
    )

    # 3. Try to change user_a to an admin
    target = User.query.filter_by(username="testuser").first()
    response = client.post(
        f"/admin/edit_user/{target.id}",
        data={
            "user": "testuser",
            "role": "admin",
            "justification": "testing feature",
        },
        follow_redirects=True,
    )

    user = User.query.filter_by(username="testuser").first()

    # Assert successful process
    assert response.status_code == 403
    assert user.role != "admin"
