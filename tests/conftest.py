import pytest

from api.booking_api import BookingAPI


@pytest.fixture
def api():

    cliente = BookingAPI()

    yield cliente

    cliente.session.close()