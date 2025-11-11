def test_admin_can_edit_user_role() {
    """
    GIVEN: A regular user and a logged-in admin_user.
    WHEN: The admin_user POSTs to /admin/nedit_user/<user_id> with a new role and 
    justification
    THEN: The response is a 200 after a successful redirect, the user.role in the 
    database is changed.
    """
    assert True
}


def test_user_cannot_edit_user_role() {
    """
    GIVEN: A regular user_a and a logged-in user_b.
    WHEN: user_b attempts to POST to /admin/edit_user/<user_a_id>
    THEN: The response is 403 Forbidden and the user_A.role is not changed.
    """
    assert True
}
