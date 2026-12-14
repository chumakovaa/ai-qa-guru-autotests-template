from typing import Container, Collection
import re


def equals(expected):
    return lambda actual: expected == actual


def includes(expected):
    def fn(actual: Container):
        try:
            return expected in actual
        except TypeError:
            return False

    return fn


def equals_by_contains_to_collection(expected: Collection):
    def fn(actual: Collection[Container]):

        if len(expected) != len(actual):
            return False

        for expected_value, actual_value in zip(expected, actual):
            if not includes(expected_value)(actual_value):
                return False

        return True

    return fn


def equals_to_collection(expected: Collection):
    def fn(actual: Collection):

        if len(expected) != len(actual):
            return False

        for expected_value, actual_value in zip(expected, actual):
            if not equals(expected_value)(actual_value):
                return False

        return True

    return fn


def str_includes_ignoring_case(expected):
    return lambda actual: str(expected).lower() in str(actual).lower()


def includes_word(expected, ignore_case=False):
    return lambda actual: (
        expected in re.split(r"\s+", actual)
        if not ignore_case
        else str_includes_ignoring_case(expected)
    )
