from core import query
from core.entities.element import Element, Elements
from core.entities.browser import Browser
from core.typing_callable import Condition
from core.utils import predicate


def title(expected: str) -> Condition[Browser]:
    return Condition.raise_if_actual(
        f"has no title '{expected}'",
        query.title,
        predicate=predicate.equals(expected),
    )


def size(value: int) -> Condition[Elements]:
    return Condition.raise_if_actual(
        f"has no size {value}", query.size, predicate.equals(value)
    )


def exact_text(value) -> Condition[Element]:
    return Condition.raise_if_actual(
        f"has not exact text '{value}'", query.text, predicate.equals(value)
    )


def partial_text(value) -> Condition[Element]:
    return Condition.raise_if_actual(
        f"has not partial text '{value}'", query.text, predicate.includes(value)
    )
