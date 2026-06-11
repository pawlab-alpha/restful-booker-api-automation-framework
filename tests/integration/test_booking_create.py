from data.booking_data import BookingDataFactory

def test_create_booking_then_get_it(booking_client):
    payload = BookingDataFactory.valid_booking()

    create_response = booking_client.create_booking(payload)
    assert create_response.status_code == 200

    created_body = create_response.json()
    booking_id = created_body["bookingid"]
    # print(created_body)
    assert created_body["booking"]["firstname"] == payload["firstname"]
    assert created_body["booking"]["lastname"] == payload["lastname"]
    assert created_body["booking"]["totalprice"] == payload["totalprice"]
    assert created_body["booking"]["depositpaid"] == payload["depositpaid"]
    assert created_body["booking"]["bookingdates"]["checkin"] == payload["bookingdates"]["checkin"]
    assert created_body["booking"]["bookingdates"]["checkout"] == payload["bookingdates"]["checkout"] 
    assert created_body["booking"]["additionalneeds"] == payload["additionalneeds"]

    get_response = booking_client.get_booking(booking_id)
    assert get_response.status_code == 200

    booking_body = get_response.json()   
    assert booking_body["firstname"] == payload["firstname"]
    assert booking_body["lastname"] == payload["lastname"]
    assert booking_body["totalprice"] == payload["totalprice"]
    assert booking_body["depositpaid"] == payload["depositpaid"]
    assert booking_body["bookingdates"]["checkin"] == payload["bookingdates"]["checkin"]
    assert booking_body["bookingdates"]["checkout"] == payload["bookingdates"]["checkout"] 
    assert booking_body["additionalneeds"] == payload["additionalneeds"]