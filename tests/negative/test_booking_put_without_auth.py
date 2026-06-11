from data.booking_data import BookingDataFactory

def test_put_booking_without_auth(booking_client):
    create_payload = BookingDataFactory.valid_booking()
    create_response = booking_client.create_booking(create_payload)
    assert create_response.status_code == 200

    booking_id = create_response.json()["bookingid"]

    before_put_get_response = booking_client.get_booking(booking_id)
    assert before_put_get_response.status_code == 200

    put_payload = BookingDataFactory.valid_booking(
        firstname="Updated",
    )

    put_response = booking_client.put(
        f"/booking/{booking_id}",
        json=put_payload,
        headers={
                "Content-Type":"application/json",
                "Accept":"application/json",
        },
    )
    assert put_response.status_code == 403

    after_put_get_response = booking_client.get_booking(booking_id)
    assert after_put_get_response.status_code == 200
    after_put_get_body = after_put_get_response.json()
    assert after_put_get_body["firstname"] == create_payload["firstname"]
    assert after_put_get_body["bookingdates"]["checkin"] == create_payload["bookingdates"]["checkin"]
    assert after_put_get_body["bookingdates"]["checkout"] == create_payload["bookingdates"]["checkout"]
    assert after_put_get_body["additionalneeds"] == create_payload["additionalneeds"]
    assert after_put_get_body["lastname"] == create_payload["lastname"]
    assert after_put_get_body["totalprice"] == create_payload["totalprice"]
    assert after_put_get_body["depositpaid"] == create_payload["depositpaid"]
    