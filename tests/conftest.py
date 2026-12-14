import pytest

from bookstore.api_client import BookShelfApi
from bookstore.factories import BookFactory


@pytest.fixture(scope="session")
def api():
    client = BookShelfApi()
    yield client
    client.close()


@pytest.fixture(scope="function")
def books(api):
    factory = BookFactory(api)
    yield factory
    factory.cleanup()
