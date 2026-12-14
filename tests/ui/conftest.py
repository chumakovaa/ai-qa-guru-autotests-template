import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions

from bookstore import App
from bookstore.api_client import BookShelfApi
from bookstore.factories import BookFactory
from core.entities.browser import Browser
from core.config import Config
from settings import settings
from core import browser


@pytest.fixture(scope="function", autouse=True)
def browser_management():
    options = ChromeOptions()
    # options.add_argument("--headless=new")
    user_agent = (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/122.0.0.0 Safari/537.36"
    )
    options.add_argument(f"user-agent={user_agent}")
    driver = webdriver.Chrome(options=options)
    driver.maximize_window()

    config = Config(
        base_url=settings.base_url,
        timeout=settings.timeout,
        poll_frequency=0.5,
    )

    browser.init(Browser(config, driver))  # noqa

    yield

    browser.close()


@pytest.fixture(scope="session")
def api():
    client = BookShelfApi()
    yield client
    client.close()


@pytest.fixture(scope="function")
def app():
    return App()


@pytest.fixture(scope="function")
def books(api):
    factory = BookFactory(api)
    yield factory
    factory.cleanup()
