import os

import pytest
from dotenv import load_dotenv

from clients.auth_client import AuthClient
from clients.booking_client import BookingClient

load_dotenv()

@pytest.fixture(scope="session")
def base_url():
    return os.getenv("BASE_URL", "https://restful-booker.herokuapp.com")

@pytest.fixture(scope="session")
def booking_client(base_url):
    return BookingClient(base_url)

@pytest.fixture(scope="session")
def auth_client(base_url):
    return AuthClient(base_url)

@pytest.fixture(scope="session")
def auth_token(auth_client):
    username = os.getenv("AUTH_USERNAME", "admin")
    password = os.getenv("AUTH_PASSWORD", "password123")
    return auth_client.get_token(username, password)
