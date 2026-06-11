from data.booking_data import BookingDataFactory

def test_delete_booking_then_get_it(booking_client, auth_token):
    create_payload = BookingDataFactory.valid_booking()
    create_response = booking_client.create_booking(create_payload)
    assert create_response.status_code == 200

    booking_id = create_response.json()["bookingid"]

    before_delete_get_response = booking_client.get_booking(booking_id)
    assert before_delete_get_response.status_code == 200

    delete_response = booking_client.delete_booking(
        booking_id=booking_id,
        token=auth_token,
    )
    assert delete_response.status_code == 201

    after_delete_get_response = booking_client.get_booking(
        booking_id=booking_id,
    )

    assert after_delete_get_response.status_code == 404

