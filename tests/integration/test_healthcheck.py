def test_ping_returns_created(booking_client):

    response = booking_client.ping()

    assert response.status_code == 201
    assert response.text == "Created" 