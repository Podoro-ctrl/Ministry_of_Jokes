# In tests/test_routes.py

def test_hello_world(client):
    """
    GIVEN a configured test client (from conftest.py)
    WHEN the '/' route is requested (GET)
    THEN check that the response is valid
    """
    # 1. Make the request
    response = client.get('/')

    # 2. Check the response status code
    assert response.status_code == 200
    
    # 3. Check the response data
    #    The 'b' means 'bytes', which is how HTTP responses are sent.
    assert b"Hello World!" in response.data
