from typing import List

from core.entities.element import Element, Elements
from core.entities.browser import Browser
from core.typing_callable import Query

title: Query[Browser, str] = Query("title", lambda browser: browser.driver.title)


text: Query[Element, str] = Query("text", lambda element: element().text)

class_attribute_value: Query[Element, str] = Query(
    "class_attribute_value", lambda element: element().get_attribute("class")
)


size: Query[Elements, int] = Query("size", lambda collection: len(collection()))

texts: Query[Elements, List[str]] = Query(
    "texts", lambda collection: [webelement.text for webelement in collection()]
)
