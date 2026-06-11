from clients.base_client import BaseClient

class AuthClient(BaseClient):
    def get_token(self, username:str, password: str):
        response = self.post(
            "/auth",
            json={"username": username, "password": password},
        )
        response.raise_for_status()
        return response.json()["token"]