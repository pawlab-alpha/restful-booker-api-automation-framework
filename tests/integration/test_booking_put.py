from data.booking_data import BookingDataFactory

def test_put_booking_success(booking_client, auth_token):
    create_payload = BookingDataFactory.valid_booking()
    create_response = booking_client.create_booking(create_payload)
    assert create_response.status_code == 200

    booking_id = create_response.json()["bookingid"]

    before_put_get_response = booking_client.get_booking(booking_id)
    assert before_put_get_response.status_code == 200

    put_payload = BookingDataFactory.valid_booking(
        firstname="Updated",
        lastname="PutUser",
        totalprice=4321,
        bookingdates={
            "checkin": "2026-06-10",
            "checkout": "2026-06-12",
        }
    )

    put_response = booking_client.put_booking(
        booking_id=booking_id,
        payload=put_payload,
        token=auth_token
    )
    assert put_response.status_code == 200

    put_body = put_response.json()
    assert put_body["firstname"] == put_payload["firstname"]
    assert put_body["lastname"] == put_payload["lastname"]
    assert put_body["totalprice"] == put_payload["totalprice"]
    assert put_body["bookingdates"]["checkin"] == put_payload["bookingdates"]["checkin"]
    assert put_body["bookingdates"]["checkout"] == put_payload["bookingdates"]["checkout"]
    assert put_body["depositpaid"] == create_payload["depositpaid"]
    assert put_body["additionalneeds"] == create_payload["additionalneeds"]

    after_put_get_response = booking_client.get_booking(booking_id)
    assert after_put_get_response.status_code == 200
    after_put_get_body = after_put_get_response.json()
    assert after_put_get_body["firstname"] == put_payload["firstname"]
    assert after_put_get_body["lastname"] == put_payload["lastname"]
    assert after_put_get_body["totalprice"] == put_payload["totalprice"]
    assert after_put_get_body["bookingdates"]["checkin"] == put_payload["bookingdates"]["checkin"]
    assert after_put_get_body["bookingdates"]["checkout"] == put_payload["bookingdates"]["checkout"]
    assert after_put_get_body["depositpaid"] == create_payload["depositpaid"]
    assert after_put_get_body["additionalneeds"] == create_payload["additionalneeds"]