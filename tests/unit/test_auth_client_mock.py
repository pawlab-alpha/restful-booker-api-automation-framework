from unittest.mock import Mock, patch
from clients.auth_client import AuthClient

def test_get_token_sends_correct_auth_request():
    client = AuthClient("https://restful-booker.herokuapp.com")

    mock_response = Mock()
    mock_response.json.return_value = {"token":"fake-token-123"}
    mock_response.raise_for_status.return_value = None

    with patch("clients.base_client.requests.post", return_value=mock_response) as mock_post:
        token = client.get_token("admin", "password123")

    assert token == "fake-token-123"

    mock_post.assert_called_once_with(
        "https://restful-booker.herokuapp.com/auth",
        timeout=10,
        headers= {"Content-Type": "application/json"},
        json={"username": "admin", "password": "password123"}
    )