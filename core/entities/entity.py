from abc import ABC, abstractmethod
from typing import Self

from core.config import Config
from core.typing_callable import Command, Condition, Locator, Query
from core.wait import Wait


class ConfiguredEntity(ABC):
    def __init__(self, config: Config, **kwargs):
        super().__init__(**kwargs)

        self._config = config

    @property
    def config(self) -> Config:
        return self._config

    @abstractmethod
    def with_(self, **config_as_kwargs) -> Self:
        pass


class WaitingEntity[E]:
    def __init__(self, *, timeout: float, poll_frequency: float, **kwargs):
        super().__init__(**kwargs)

        self.timeout = timeout
        self.poll_frequency = poll_frequency

    @property
    def wait(self) -> Wait[E]:
        return Wait(
            entity=self,
            timeout=self.timeout,
            poll_frequency=self.poll_frequency,
        )

    def get[R](self, query: Query[E, R]) -> R:
        return self.wait.for_(query)

    def should(self, condition: Condition[E]) -> E:
        self.wait.for_(condition)

        return self

    def wait_until(self, condition: Condition[E]) -> bool:
        # return False (not raise an error) if timeout is reached
        return self.wait.until(condition)

    def matching(self, condition: Condition[E]) -> bool:
        # check immediately, no waiting
        return condition.predicate(self)

    def perform(self, command: Command[E]) -> E:
        self.wait.for_(command)

        return self


class LocatableEntity[T]:
    def __init__(self, locator: Locator[T], **kwargs):
        super().__init__(**kwargs)

        self._locator = locator

    def locate(self) -> T:
        return self._locator()

    def __str__(self) -> str:
        return str(self._locator)

    def __call__(self) -> T:
        return self.locate()
