import allure
import pytest
from allure_commons.types import AttachmentType

from bookstore import allure_helpers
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


@pytest.fixture(autouse=True)
def requirement_tags(request):
    """Номера правил из маркера req попадают в Allure как теги."""
    marker = request.node.get_closest_marker("req")
    if marker:
        allure.dynamic.tag(*marker.args)


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
   outcome = yield
   report = outcome.get_result()

   if report.when == "call" and report.failed:
       if hasattr(item, "fixturenames") and "browser_management" in item.fixturenames:
           allure_helpers.attach_screenshot()
