from data.booking_data import BookingDataFactory

def test_patch_booking_success(booking_client, auth_token):
    create_payload = BookingDataFactory.valid_booking()

    create_response = booking_client.create_booking(create_payload)
    assert create_response.status_code == 200
    booking_id = create_response.json()["bookingid"]

    before_patch_get_response = booking_client.get_booking(booking_id)
    assert before_patch_get_response.status_code == 200
    before_patch_get_body = before_patch_get_response.json()
    assert before_patch_get_body["firstname"]  == create_payload["firstname"]
    assert before_patch_get_body["bookingdates"]["checkout"] == create_payload["bookingdates"]["checkout"]

    patch_payload = {
        "firstname":"PatchName",
        "bookingdates":{
            "checkin":"2026-06-01",
            "checkout": "2026-06-23",
        },
    }

    patch_response = booking_client.patch_booking(
        booking_id=booking_id,
        payload=patch_payload,
        token=auth_token
    )
    assert patch_response.status_code == 200

    patch_body = patch_response.json()
    assert patch_body["firstname"] == patch_payload["firstname"]
    assert patch_body["bookingdates"]["checkin"] == patch_payload["bookingdates"]["checkin"]
    assert patch_body["bookingdates"]["checkout"] == patch_payload["bookingdates"]["checkout"]
    assert patch_body["additionalneeds"] == create_payload["additionalneeds"]
    assert patch_body["lastname"] == create_payload["lastname"]
    assert patch_body["totalprice"] == create_payload["totalprice"]
    assert patch_body["depositpaid"] == create_payload["depositpaid"]

    after_patch_get_response = booking_client.get_booking(booking_id)
    assert after_patch_get_response.status_code == 200
    after_patch_get_body = after_patch_get_response.json()
    assert after_patch_get_body["firstname"] == patch_payload["firstname"]
    assert after_patch_get_body["bookingdates"]["checkin"] == patch_payload["bookingdates"]["checkin"]
    assert after_patch_get_body["bookingdates"]["checkout"] == patch_payload["bookingdates"]["checkout"]
    assert after_patch_get_body["additionalneeds"] == create_payload["additionalneeds"]
    assert after_patch_get_body["lastname"] == create_payload["lastname"]
    assert after_patch_get_body["totalprice"] == create_payload["totalprice"]
    assert after_patch_get_body["depositpaid"] == create_payload["depositpaid"]