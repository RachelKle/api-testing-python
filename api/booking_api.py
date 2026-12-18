import requests


class BookingAPI:

    BASE_URL = "https://restful-booker.herokuapp.com"

    def __init__(self):
        self.session = requests.Session()

    def obtener_reservas(self):

        url = f"{self.BASE_URL}/booking"

        response = self.session.get(
            url,
            timeout=10
        )

        return response

    def obtener_reserva(self, booking_id):

        url = f"{self.BASE_URL}/booking/{booking_id}"

        response = self.session.get(
            url,
            timeout=10
        )

        return response
    def crear_reserva(self, datos):

        url = f"{self.BASE_URL}/booking"

        response = self.session.post(
            url,
            json=datos,
            timeout=10
        )

        return response
    def actualizar_reserva(self, booking_id, datos, token):

        url = f"{self.BASE_URL}/booking/{booking_id}"

        headers = {
            "Cookie": f"token={token}"
        }

        response = self.session.put(
            url,
            json=datos,
            headers=headers,
            timeout=10
        )

        return response
    def crear_token(self):

        url = f"{self.BASE_URL}/auth"

        credenciales = {
            "username": "admin",
            "password": "password123"
        }

        response = self.session.post(
            url,
            json=credenciales,
            timeout=10
        )

        return response
    def actualizar_parcialmente(self, booking_id, datos, token):

        url = f"{self.BASE_URL}/booking/{booking_id}"

        headers = {
            "Cookie": f"token={token}"
        }

        response = self.session.patch(
            url,
            json=datos,
            headers=headers,
            timeout=10
        )

        return response
    def eliminar_reserva(self, booking_id, token):

        url = f"{self.BASE_URL}/booking/{booking_id}"

        headers = {
            "Cookie": f"token={token}"
        }

        response = self.session.delete(
            url,
            headers=headers,
            timeout=10
        )

        return response