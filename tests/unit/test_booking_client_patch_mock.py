from unittest.mock import Mock, patch

from clients.booking_client import BookingClient
from data.booking_data import BookingDataFactory

def test_patch_booking_sends_correct_request():
    client = BookingClient("https://restful-booker.herokuapp.com")
    payload = BookingDataFactory.valid_booking(firstname="Patch")

    mock_response = Mock()
    mock_response.json.return_value = payload

    with patch("clients.base_client.requests.patch", return_value=mock_response) as mock_patch:
        response = client.patch_booking(
            booking_id=1,
            payload=payload,
            token="fake-token-123"
        )

    assert response == mock_response

    mock_patch.assert_called_once_with(
        "https://restful-booker.herokuapp.com/booking/1",
        timeout=10,
        headers={
            "Content-Type":"application/json",
            "Accept":"application/json",
            "Cookie": "token=fake-token-123",
        },
        json=payload,
    )