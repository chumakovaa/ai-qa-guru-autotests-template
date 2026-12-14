from typing import Callable, Iterable, List, Tuple

"""
T = TypeVar('T') # Any
R = TypeVar('R') # the return type of a callable
E = TypeVar('E') # Entity, domain object, an object of type `Browser | Collection | Element`
"""


class Action[E, R]:
    def __init__(self, description: str, fn: Callable[[E], R]):
        self.description = description
        self._fn = fn

    def __call__(self, entity: E) -> R:
        return self._fn(entity)

    def __str__(self) -> str:
        # needed to customize commands representation in logs
        return self.description


class Command[E](Action[E, None]):
    """
    A Command is a specialized Query that:
    Takes an entities of type E
    Returns None (performs an action/effect rather than returning data.txt)

    Command-Query Separation (CQS) pattern
        Queries: Return data.txt, don't modify state
        Commands: Modify state, return nothing
    """


class Query[E, R](Action[E, R]):
    """
    Query[Browser, None] → fills E with Browser, R with None

     def title(browser) -> str:
        return browser.driver.title

    title: Query[Browser, str] = Query('title', lambda browser: browser.driver.title)

    Get and return some information about the entities
    """


class Condition[E](Action[E, None]):
    """
    are callable objects or functions that once called on some entities –
    test if the entities matches the corresponding criteria of a condition
    and then, if matched, simply pass, or raise an error otherwise

    the condition should raise an Error to signal "not matched" state

    `Callable[[E], None | <RAISED ERROR>]`

    This class is a generic container that works with two different types,
    which I'll call E and R. The actual types will be specified when
    someone creates an instance.

    a template or a blueprint with blanks

     Wherever you see E or R in the class body,
     they're placeholders that get replaced with the actual types
     when you create an instance
    """

    @classmethod
    def for_each[T](cls, condition: Condition[T]) -> Condition[Iterable[T]]:
        """
        Class-level E is not accessible in classmethods because classmethods are called on the class,
        not on instances with concrete types
        """

        def fn(entity: Iterable[T]) -> None:
            items_with_error: List[Tuple[str, str]] = []
            index = None
            for index, item in enumerate(entity):
                try:
                    condition(item)
                except Exception as error:
                    items_with_error.append((str(item), str(error)))
            if items_with_error:
                raise AssertionError(
                    f"Not matched elements among all with indexes from 0 to {index}:\n"
                    + "\n".join(
                        [f"{item}: {error}" for item, error in items_with_error]
                    )
                )

        return cls[Iterable[T]](f" each {condition}", fn)

    @property
    def predicate(self) -> Callable[[E], bool]:
        def fn(entity: E) -> bool:
            try:
                self.__call__(entity)
                return True
            except Exception:
                return False

        return fn

    @classmethod
    def raise_if_not[T](
        cls, description: str, predicate: Callable[[T], bool]
    ) -> Condition[T]:
        def fn(entity: T) -> None:
            if not predicate(entity):
                raise AssertionError("condition not matched")

        return cls[T](description, fn)

    @classmethod
    def raise_if[T](
        cls, description: str, predicate: Callable[[T], bool]
    ) -> Condition[T]:
        def fn(entity: T) -> None:
            if predicate(entity):
                raise AssertionError("condition not matched")

        return cls[T](description, fn)

    @classmethod
    def raise_if_not_actual[T, R](
        cls, description: str, query: Query[T, R], predicate: Callable[[R], bool]
    ) -> Condition[T]:
        """
        query takes an argument of type E and returns a value of type R
        predicate takes a value of type R and returns a bool
        Returns a Condition object parameterized with type E

        query Extracts some value from it using query(entities)
        Checks if that value satisfies predicate(actual) → returns bool
        If not, raises an AssertionError showing what the actual value was
        """

        def fn(entity: T) -> None:
            actual = query(entity)  # returns actual title
            if not predicate(actual):  # assert actual == expected
                raise AssertionError(f"actual {query}: {actual}")

        return cls[T](description, fn)

    @classmethod
    def raise_if_actual[T, R](
        cls, description: str, query: Query[T, R], predicate: Callable[[R], bool]
    ) -> Condition[T]:
        def fn(entity: T) -> None:
            actual = query(entity)  # returns actual title
            if predicate(actual):  # assert actual == expected
                raise AssertionError(f"actual {query}: {actual}")

        return cls[T](description, fn)


class Locator[R]:
    def __init__(self, description: str, locate: Callable[[], R]):
        self._description = description
        self._locate = locate

    def __call__(self) -> R:
        return self._locate()

    def __str__(self):
        return self._description
