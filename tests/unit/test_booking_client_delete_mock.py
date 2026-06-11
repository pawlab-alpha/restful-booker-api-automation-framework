from unittest.mock import Mock, patch

from clients.booking_client import BookingClient

def test_delete_booking_sends_correct_request():
    client = BookingClient("https://restful-booker.herokuapp.com")

    mock_response = Mock()

    with patch("clients.base_client.requests.delete", return_value=mock_response) as mock_delete:
        response = client.delete_booking(
            booking_id=1,
            token="fake-token-123"
        )

    assert response == mock_response

    mock_delete.assert_called_once_with(
        "https://restful-booker.herokuapp.com/booking/1",
        timeout=10,
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json",
            "Cookie": "token=fake-token-123",
        },
    )