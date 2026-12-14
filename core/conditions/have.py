from typing import Iterable, Union

from core import query
from core.conditions import _have_no
from core.entities.element import Element, Elements
from core.entities.browser import Browser
from core.typing_callable import Condition
from core import helpers
from core.utils import predicate

no = _have_no


def title(expected: str) -> Condition[Browser]:

    return Condition.raise_if_not_actual(
        f"has title '{expected}'",
        query.title,
        predicate=predicate.equals(expected),
    )


def exact_text(value: str) -> Condition[Element]:
    return Condition.raise_if_not_actual(
        f"has exact text '{value}'", query.text, predicate.equals(value)
    )


def partial_text(value: str) -> Condition[Element]:
    return Condition.raise_if_not_actual(
        f"has partial text '{value}'", query.text, predicate.includes(value)
    )


def size(value: int) -> Condition[Elements]:
    return Condition.raise_if_not_actual(
        f"has size {value}", query.size, predicate.equals(value)
    )


def partial_texts(*partial_values: Union[str, Iterable[str]]) -> Condition[Elements]:
    expected_ = helpers.flatten(partial_values)

    return Condition.raise_if_not_actual(
        f"collection has partial texts {expected_}",
        query.texts,
        predicate.equals_to_collection(expected_),
    )


def exact_texts(*partial_values: Union[str, Iterable[str]]) -> Condition[Elements]:
    expected_ = helpers.flatten(partial_values)

    return Condition.raise_if_not_actual(
        f"collection has exact texts {expected_}",
        query.texts,
        predicate.equals_by_contains_to_collection(expected_),
    )


def css_class(expected: str) -> Condition[Element]:
    return Condition.raise_if_not_actual(
        f"has css class '{expected}'",
        query.class_attribute_value,
        predicate.includes_word(expected),
    )
