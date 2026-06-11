def test_get_invalid_booking_id_returns_404(booking_client):
    get_response = booking_client.get_booking("errorid")
    
    assert get_response.status_code == 404