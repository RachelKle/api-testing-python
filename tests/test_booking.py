import pytest
from api.booking_api import BookingAPI


def test_obtener_reservas(api):

    

    response = api.obtener_reservas()

    assert response.status_code == 200

    assert isinstance(response.json(), list)
    
def test_obtener_reserva_existente(api):

    # Crear una reserva
    nueva_reserva = {
        "firstname": "Raquel",
        "lastname": "Klepache",
        "totalprice": 150,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2027-01-10",
            "checkout": "2027-01-15"
        },
        "additionalneeds": "Breakfast"
    }

    reserva = api.crear_reserva(nueva_reserva)

    assert reserva.status_code == 200

    # Obtener el ID generado por la API
    booking_id = reserva.json()["bookingid"]

    # Consultar la reserva creada
    response = api.obtener_reserva(booking_id)

    assert response.status_code == 200

    datos = response.json()

    assert datos["firstname"] == "Raquel"
    assert datos["lastname"] == "Klepache"
def test_crear_reserva(api):

    

    nueva_reserva = {
        "firstname": "Raquel",
        "lastname": "Klepache",
        "totalprice": 150,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2027-01-10",
            "checkout": "2027-01-15"
        },
        "additionalneeds": "Breakfast"
    }

    response = api.crear_reserva(nueva_reserva)

    assert response.status_code == 200

    datos = response.json()

    assert "bookingid" in datos
    assert datos["booking"]["firstname"] == "Raquel"
    assert datos["booking"]["lastname"] == "Klepache"
    
def test_actualizar_reserva(api):

    

    # Crear una reserva
    nueva_reserva = {
        "firstname": "Raquel",
        "lastname": "Klepache",
        "totalprice": 150,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2027-01-10",
            "checkout": "2027-01-15"
        },
        "additionalneeds": "Breakfast"
    }

    reserva = api.crear_reserva(nueva_reserva)

    assert reserva.status_code == 200

    booking_id = reserva.json()["bookingid"]

    # Obtener token de autenticación
    token_response = api.crear_token()

    assert token_response.status_code == 200

    token = token_response.json()["token"]

    # Actualizar reserva
    datos_actualizados = {
        "firstname": "Raquel",
        "lastname": "Maria",
        "totalprice": 200,
        "depositpaid": False,
        "bookingdates": {
            "checkin": "2027-02-10",
            "checkout": "2027-02-15"
        },
        "additionalneeds": "Lunch"
    }

    response = api.actualizar_reserva(
        booking_id,
        datos_actualizados,
        token
    )

    assert response.status_code == 200

    datos = response.json()

    assert datos["lastname"] == "Maria"
    assert datos["totalprice"] == 200 
def test_actualizar_parcialmente(api):

    

    # Crear reserva
    nueva_reserva = {
        "firstname": "Raquel",
        "lastname": "Klepache",
        "totalprice": 150,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2027-01-10",
            "checkout": "2027-01-15"
        },
        "additionalneeds": "Breakfast"
    }

    reserva = api.crear_reserva(nueva_reserva)

    assert reserva.status_code == 200

    booking_id = reserva.json()["bookingid"]

    # Obtener token
    token_response = api.crear_token()

    assert token_response.status_code == 200

    token = token_response.json()["token"]

    # Modificar solamente el apellido
    response = api.actualizar_parcialmente(
        booking_id,
        {"lastname": "Maria"},
        token
    )

    assert response.status_code == 200

    datos = response.json()

    assert datos["lastname"] == "Maria"
    assert datos["firstname"] == "Raquel"
    assert datos["totalprice"] == 150  
def test_eliminar_reserva(api):

   

    # Crear reserva
    nueva_reserva = {
        "firstname": "Raquel",
        "lastname": "Klepache",
        "totalprice": 150,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2027-01-10",
            "checkout": "2027-01-15"
        },
        "additionalneeds": "Breakfast"
    }

    reserva = api.crear_reserva(nueva_reserva)

    assert reserva.status_code == 200

    booking_id = reserva.json()["bookingid"]

    # Obtener token
    token_response = api.crear_token()

    assert token_response.status_code == 200

    token = token_response.json()["token"]

    # Eliminar reserva
    response = api.eliminar_reserva(booking_id, token)

    assert response.status_code == 201
def test_obtener_reserva_inexistente(api):

    

    response = api.obtener_reserva(999999999)

    assert response.status_code == 404
def test_crear_reserva_datos_incompletos(api):

    

    datos_incompletos = {
        "firstname": "Raquel"
    }

    response = api.crear_reserva(datos_incompletos)

    assert response.status_code == 500
    
@pytest.mark.parametrize(
    "booking_id",
    [999999999, 888888888, 777777777]
)
def test_obtener_reservas_inexistentes(api, booking_id):

    response = api.obtener_reserva(booking_id)

    assert response.status_code == 404