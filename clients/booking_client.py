from clients.base_client import BaseClient

class BookingClient(BaseClient):
    def ping(self):
        return self.get("/ping")
    
    def create_booking(self, payload:dict):
        return self.post("/booking", json=payload)
    
    def get_booking(self, booking_id: int):
        return self.get(f"/booking/{booking_id}")
    
    def put_booking(self, booking_id: int, payload: dict, token: str):
        return self.put(
            f"/booking/{booking_id}",
            json=payload,
            headers={
                "Content-Type":"application/json",
                "Accept":"application/json",
                "Cookie":f"token={token}",
            },
        )
    
    def patch_booking(self, booking_id: int, payload: dict, token: str):
        return self.patch(
            f"/booking/{booking_id}",
            json=payload,
            headers={
                "Content-Type":"application/json",
                "Accept":"application/json",
                "Cookie":f"token={token}",
            }
        )
    
    def delete_booking(self, booking_id: int, token: str):
        return self.delete(
            f"/booking/{booking_id}",
            headers={
                "Content-Type":"application/json",
                "Accept":"application/json",
                "Cookie":f"token={token}",
            }
        )