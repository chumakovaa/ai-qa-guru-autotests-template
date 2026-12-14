from typing import Tuple, Union

from selenium.webdriver.remote.webdriver import WebDriver

from core import helpers
from core.config import Config
from core import by
from core.entities.element import Element, Elements
from core.entities.entity import ConfiguredEntity, WaitingEntity
from core.typing_callable import Locator


class Browser(ConfiguredEntity, WaitingEntity["Browser"]):
    def __init__(self, config: Config, driver: WebDriver):
        super().__init__(
            config=config,
            timeout=config.timeout,
            poll_frequency=config.poll_frequency,
        )

        self.driver = driver

    def with_(self, **config_as_kwargs) -> Browser:
        return Browser(self._config.with_(**config_as_kwargs), self.driver)

    def __str__(self):
        return "browser"

    def open(self, relative_or_absolute_url: str = "/") -> Browser:
        url = (
            relative_or_absolute_url
            if helpers.is_absolute_url(relative_or_absolute_url)
            else self._config.base_url + relative_or_absolute_url
        )
        self.driver.get(url)

        return self

    def close(self) -> None:
        self.driver.quit()

    def element(self, css_or_xpath_or_by: Union[str, Tuple[str, str]]) -> Element:
        locator = by.to_locator_from(css_or_xpath_or_by)

        return Element(
            self._config,
            self.driver,
            Locator(
                f"{self}.element{locator}", lambda: self.driver.find_element(*locator)
            ),
        )

    def all(self, css_or_xpath_or_by: Union[str, Tuple[str, str]]) -> Elements:
        locator = by.to_locator_from(css_or_xpath_or_by)

        return Elements(
            self._config,
            self.driver,
            Locator(
                f"{self}.all{locator}", lambda: self.driver.find_elements(*locator)
            ),
        )
