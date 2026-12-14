from typing import Tuple, Union

from selenium.webdriver.common.by import By


def to_locator_from(selector_or_by: Union[str, Tuple[str, str]]) -> Tuple[str, str]:
    if isinstance(selector_or_by, tuple):
        return selector_or_by

    if isinstance(selector_or_by, str):
        return (
            (By.XPATH, selector_or_by)
            if (
                selector_or_by.startswith("/")
                or selector_or_by.startswith("./")
                or selector_or_by.startswith("..")
                or selector_or_by.startswith("(")
            )
            else (By.CSS_SELECTOR, selector_or_by)
        )

    raise TypeError(
        "selector_or_by should be str with CSS selector or XPATH selector or Tuple[by:str, value:str]"
    )


def css(selector):
    return By.CSS_SELECTOR, selector


def xpath(selector):
    return By.XPATH, selector


def id(attribute_value):
    return By.ID, attribute_value


def class_name(value):
    return By.CLASS_NAME, value


def name(attribute_value):
    return By.NAME, attribute_value


def link_text(value):
    return By.LINK_TEXT, value


def partial_link_text(value):
    return By.PARTIAL_LINK_TEXT, value


def _escape_text_quotes_for_xpath(value):
    return 'concat("", "%s")' % (str('", \'"\', "'.join(value.split('"'))))


def text(value):
    return xpath(
        ".//*[text()[normalize-space(.) = "
        + _escape_text_quotes_for_xpath(value)
        + "]]"
    )


def partial_text(value):
    return xpath(
        ".//*[text()[contains(normalize-space(.), "
        + _escape_text_quotes_for_xpath(value)
        + ")]]"
    )
