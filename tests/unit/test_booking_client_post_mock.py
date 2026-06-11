from unittest.mock import Mock, patch

from clients.booking_client import BookingClient
from data.booking_data import BookingDataFactory

def test_create_booking_sends_correct_request():
    client = BookingClient("https://restful-booker.herokuapp.com")
    payload = BookingDataFactory.valid_booking()

    mock_response = Mock()
    mock_response.json.return_value = {
        "bookingid": 1,
        "booking": payload,
    }

    with patch("clients.base_client.requests.post", return_value=mock_response) as mock_post:
        response = client.create_booking(payload)
    
    assert response == mock_response

    mock_post.assert_called_once_with(
        "https://restful-booker.herokuapp.com/booking",
        timeout=10,
        headers={"Content-Type": "application/json"},
        json=payload,
    )