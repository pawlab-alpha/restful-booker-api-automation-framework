from copy import deepcopy

VALID_BOOKING = {
    "firstname" : "Fiona",
    "lastname" : "Brown",
    "totalprice" : 1200,
    "depositpaid" : True,
    "bookingdates" : {
        "checkin" : "2026-06-01",
        "checkout" : "2026-06-02"
    },
    "additionalneeds" : "Soda"
}

class BookingDataFactory:
    @staticmethod
    def valid_booking(**overrides) -> dict:
        payload = deepcopy(VALID_BOOKING)
        payload.update(overrides)
        # print(payload)
        return payload