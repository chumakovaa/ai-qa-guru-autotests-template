from typing import List, Optional, Tuple, Union, Callable

from selenium.webdriver import Keys
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement

from core import by
from core.config import Config
from core.entities.entity import (
    ConfiguredEntity,
    LocatableEntity,
    WaitingEntity,
)
from core.typing_callable import Command, Condition, Locator


class Element(ConfiguredEntity, WaitingEntity["Element"], LocatableEntity[WebElement]):
    def __init__(self, config: Config, driver: WebDriver, locator: Locator):
        super().__init__(
            config=config,
            timeout=config.timeout,
            poll_frequency=config.poll_frequency,
            locator=locator,
        )

        self._driver = driver

    def with_(self, **config_as_kwargs) -> Element:
        return Element(
            self._config.with_(**config_as_kwargs),
            self._driver,
            self._locator,
        )

    def element(self, css_or_xpath_or_by: Union[str, Tuple[str, str]]) -> Element:
        locator = by.to_locator_from(css_or_xpath_or_by)

        return Element(
            self._config,
            self._driver,
            Locator(
                f"{self}.element({locator})",
                lambda: self.locate().find_element(*locator),
            ),
        )

    def all(self, css_or_xpath_or_by: Union[str, Tuple[str, str]]) -> Elements:
        locator = by.to_locator_from(css_or_xpath_or_by)

        return Elements(
            self._config,
            self._driver,
            Locator(
                f"{self}.all{locator}", lambda: self.locate().find_elements(*locator)
            ),
        )

    def execute_script(self, script_on_self: str, *arguments):
        """
        The script can use predefined parameters:
        - ``element`` and ``self`` are aliases to this element handle, i.e. ``self.locate()`` or ``self()``.
        - ``arguments`` are accessible from the script with same order and indexing as they are provided to the method

        Examples::

            browser.element('[id^=google_ads]').execute_script('element.remove()')
            # OR
            browser.element('[id^=google_ads]').execute_script('self.remove()')

            # are shortcuts to
            browser.execute_script('arguments[0].remove()', browser.element('[id^=google_ads]')())
        """
        webelement = self.locate()
        # TODO: should we wrap it in wait or not?
        return self._driver.execute_script(
            f"""
                let element = arguments[0]
                let self = arguments[0]
                return (function(...args) {{
                    {script_on_self}
                }})(...arguments[1])
            """,
            webelement,
            arguments,
        )

    def click(self) -> Element:
        def command(element: Element):
            element.locate().click()

        self.wait.for_(Command("click", command))

        return self

    def type(self, text: Union[str, int]) -> Element:
        def command(element: Element):
            element().send_keys(str(text))

        self.wait.for_(Command(f"type: {text}", command))

        return self

    def send_keys(self, *value: str) -> Element:
        def command(element: Element):
            element().send_keys(*value)

        self.wait.for_(Command("send keys", command))

        return self

    def press_enter(self) -> Element:
        return self.send_keys(Keys.ENTER)


class Elements(
    ConfiguredEntity, WaitingEntity["Elements"], LocatableEntity[List[WebElement]]
):
    def __init__(self, config: Config, driver: WebDriver, locator: Locator):
        super().__init__(
            config=config,
            timeout=config.timeout,
            poll_frequency=config.poll_frequency,
            locator=locator,
        )

        self._driver = driver

    def with_(self, **config_as_kwargs) -> Elements:
        return Elements(
            self._config.with_(**config_as_kwargs),
            self._driver,
            self._locator,
        )

    def should(
        self,
        condition: Union[Condition[Elements], Condition[Element]],
    ) -> Elements:
        """if condition is for element -> apply condition to each element"""
        applied_as_each = False
        condition_as_each = Condition.for_each(condition)

        def is_element_condition_applied_to_located_collection(
            error: Exception,
        ) -> bool:
            return "'list' object has no attribute" in str(error)

        class Match:
            def __call__(self, collection: Elements) -> None:
                nonlocal applied_as_each

                try:
                    condition(collection)  # type: ignore[arg-type]
                except (AttributeError, AssertionError) as error:
                    """if try to use element have on collection"""
                    if is_element_condition_applied_to_located_collection(error):
                        applied_as_each = True
                        """rerun condition on each element of collection"""
                        condition_as_each(collection)  # type: ignore[arg-type]
                        return

                    raise

            def __str__(self) -> str:
                return str(condition_as_each if applied_as_each else condition)

        self.wait.for_(Match())

        return self

    def element(self, index: int) -> Element:

        def find() -> WebElement:
            webelements = self.locate()
            length = len(webelements)

            if length <= index:
                raise AssertionError(
                    f"Cannot get element with index {index} "
                    + f"from webelements collection with length {length}"
                )

            return webelements[index]

        return Element(self._config, self._driver, Locator(f"{self}[{index}]", find))

    def by_slice(
        self,
        start: Optional[int] = None,
        stop: Optional[int] = None,
        step: int = 1,
    ) -> Elements:

        def find() -> List[WebElement]:
            webelements = self.locate()
            length = len(webelements)

            if start is not None and start != 0 and start >= length:
                raise AssertionError(
                    f"not enough elements to slice collection "
                    f"from START on index={start}, "
                    f"actual elements collection length is {length}"
                )

            if stop is not None and stop != -1 and length < stop:
                raise AssertionError(
                    "not enough elements to slice collection "
                    f"from {start or 'START'} to STOP at index={stop}, "
                    f"actual elements collection length is {length}"
                )

            return webelements[start:stop:step]

        return Elements(
            self._config,
            self._driver,
            Locator(
                f"{self}[{start or ''}:{stop or ''}{':' + str(step) if step else ''}]",
                find,
            ),
        )

    def __getitem__(
        self, index_or_slice: Union[int, slice]
    ) -> Union[Element, Elements]:
        if isinstance(index_or_slice, slice):
            return self.by_slice(
                index_or_slice.start, index_or_slice.stop, index_or_slice.step
            )

        return self.element(index_or_slice)

    @property
    def first(self) -> Element:
        return self[0]

    @property
    def even(self) -> Elements:
        return self[1::2]

    @property
    def odd(self) -> Elements:
        return self[::2]

    def from_(self, start: int) -> Elements:
        return self[start:]

    def to(self, stop: int) -> Elements:
        return self[:stop]

    def __iter__(self):
        i = 0
        cached = self.cached
        while i < len(cached.locate()):
            element = cached[i]
            yield element
            i += 1

    @property
    def cached(self) -> Elements:
        webelements = self.locate()
        return Elements(
            self._config, self._driver, Locator(f"{self}.cached", lambda: webelements)
        )

    def element_by(self, condition: Condition[Element]) -> Element:

        def find() -> WebElement:
            for element in self:
                if element.matching(condition):
                    return element.locate()

            raise AssertionError(
                f"\n\tCannot find element by condition «{condition}» \n\tAmong {self}"
            )

        return Element(
            self._config, self._driver, Locator(f"{self}.element_by({condition})", find)
        )

    def by(self, condition: Condition[Element]) -> Elements:

        return Elements(
            self._config,
            self._driver,
            Locator(
                f"{self}.filtered_by({condition})",
                lambda: [
                    element.locate() for element in self if element.matching(condition)
                ],
            ),
        )

    def by_their(
        self,
        selector: Union[str, Tuple[str, str], Callable[[Element], Element]],
        condition: Condition[Element],
    ) -> Elements:
        """Когда нужно отфильтровать родительские элементы на основе состояния их детей"""

        def find_in(parent: Element) -> Element:
            if callable(selector):
                return selector(parent)
            else:
                return parent.element(selector)

        return self.by(
            Condition[Element](
                condition.description, lambda parent: condition(find_in(parent))
            )
        )

    def element_by_its(
        self,
        selector: Union[str, Tuple[str, str], Callable[[Element], Element]],
        condition: Condition[Element],
    ) -> Element:
        """Когда нужно найти один родительский элемент по состоянию его дочерних элементов"""

        def find_in(parent: Element):
            if callable(selector):
                return selector(parent)
            else:
                return parent.element(selector)

        return self.element_by(
            Condition[Element](
                condition.description, lambda parent: condition(find_in(parent))
            )
        )
