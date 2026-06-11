def test_auth_with_empty_credentials(auth_client):

    response = auth_client.post(
        "/auth",
        json={"username": "", "password": ""},
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json",
        },
    )
    assert response.status_code == 200
    assert response.json()["reason"] == "Bad credentials"