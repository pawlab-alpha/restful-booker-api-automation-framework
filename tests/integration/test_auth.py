def test_auth_return_token(auth_token):

    assert auth_token
    assert isinstance(auth_token, str)
