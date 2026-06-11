from data.booking_data import BookingDataFactory

def test_patch_booking_without_auth(booking_client):
    create_payload = BookingDataFactory.valid_booking()

    create_response = booking_client.create_booking(create_payload)
    assert create_response.status_code == 200
    booking_id = create_response.json()["bookingid"]

    before_patch_get_response = booking_client.get_booking(booking_id)
    assert before_patch_get_response.status_code == 200

    patch_payload = {
        "firstname":"PatchName",
    }

    patch_response = booking_client.patch(
        f"/booking/{booking_id}",
        json=patch_payload,
        headers={
                "Content-Type":"application/json",
                "Accept":"application/json",
        },
    )
    assert patch_response.status_code == 403

    after_patch_get_response = booking_client.get_booking(booking_id)
    assert after_patch_get_response.status_code == 200
    after_patch_get_body = after_patch_get_response.json()
    assert after_patch_get_body["firstname"] == create_payload["firstname"]
    assert after_patch_get_body["bookingdates"]["checkin"] == create_payload["bookingdates"]["checkin"]
    assert after_patch_get_body["bookingdates"]["checkout"] == create_payload["bookingdates"]["checkout"]
    assert after_patch_get_body["additionalneeds"] == create_payload["additionalneeds"]
    assert after_patch_get_body["lastname"] == create_payload["lastname"]
    assert after_patch_get_body["totalprice"] == create_payload["totalprice"]
    assert after_patch_get_body["depositpaid"] == create_payload["depositpaid"]
    