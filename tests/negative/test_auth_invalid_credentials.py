def test_auth_with_invalid_credentials(auth_client):

    response = auth_client.post(
        "/auth",
        json={"username": "wrong", "password": "wrong"},
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json",
        },
    )
    assert response.status_code == 200
    assert response.json()["reason"] == "Bad credentials"