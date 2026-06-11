import requests

class BaseClient:
    def __init__(self, base_url:str, timeout: int = 10):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.default_headers = {"Content-Type": "application/json"}
    
    def get(self, endpoint:str, **kwargs):
        return requests.get(
            f"{self.base_url}{endpoint}",
            timeout=self.timeout,
            headers=kwargs.pop("headers",self.default_headers),
            **kwargs,
        )
    
    def post(self, endpoint:str, **kwargs):
        return requests.post(
            f"{self.base_url}{endpoint}",
            timeout=self.timeout,
            headers=kwargs.pop("headers", self.default_headers),
            **kwargs,
        )
    
    def put(self, endpoint:str, **kwargs):
        return requests.put(
            f"{self.base_url}{endpoint}",
            timeout=self.timeout,
            headers=kwargs.pop("headers", self.default_headers),
            **kwargs,
        )
    
    def patch(self, endpoint: str, **kwargs):
        return requests.patch(
            f"{self.base_url}{endpoint}",
            timeout=self.timeout,
            headers=kwargs.pop("headers", self.default_headers),
            **kwargs,
        )
    
    def delete(self, endpoint: str, **kwargs):
        return requests.delete(
            f"{self.base_url}{endpoint}",
            timeout=self.timeout,
            headers=kwargs.pop("headers", self.default_headers),
            **kwargs
        )