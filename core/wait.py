import time
from typing import Any, Callable


class TimeoutException(AssertionError):
    def __init__(self, msg=None):
        self.msg = msg

    def __str__(self):
        exception_msg = f"Message: {self.msg}\n"
        return exception_msg


class Wait[E]:
    def __init__(self, entity: E, timeout: float, poll_frequency: float):
        self._entity = entity
        self._timeout = timeout
        self._poll_frequency = poll_frequency

    def for_[R](self, fn: Callable[[E], R]) -> R:
        finish_time = time.time() + self._timeout

        while True:
            try:
                return fn(self._entity)  # returns None or raise
            except Exception as reason:
                if time.time() > finish_time:
                    reason_name = reason.__class__.__name__
                    reason_string = "{name}: {message}".format(
                        name=reason_name,
                        message=getattr(reason, "msg", str(reason)),
                    )
                    fn_name = getattr(
                        fn,
                        "__qualname__",
                        getattr(fn, "__str__", lambda: str(fn))(),
                    )

                    raise TimeoutException(
                        f"\n"
                        f"\nTimed out after {self._timeout}s, while waiting for:"
                        f"\n{self._entity}.{fn_name}"
                        f"\n"
                        f"\nReason: {reason_string}"
                    )

                time.sleep(self._poll_frequency)

    def until(self, fn: Callable[[E], Any]) -> bool:
        try:
            Wait(self._entity, self._timeout, self._poll_frequency).for_(fn)
            return True
        except TimeoutException:
            return False
