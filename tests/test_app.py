def test_intentional_failure():
    """
    This test is *meant* to fail to test our CI/CR loop.
    """
    assert "The Ministry" == "A silly, funny, little place"
