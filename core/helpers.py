from typing import Any, Iterable, Tuple, Union


def is_absolute_url(relative_or_absolute_url: str) -> bool:
    url = relative_or_absolute_url.lower()
    return url.startswith("http:") or url.startswith("https:")


def flatten(collection: Iterable[Union[Iterable[Any], Any]]) -> Tuple:
    return tuple(
        item_or_inner
        for item in collection
        for item_or_inner in (
            item
            if (isinstance(item, Iterable) and not isinstance(item, str))
            else [item]
        )
    )
