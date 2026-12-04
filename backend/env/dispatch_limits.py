"""Transport constraints inherited by worker threads from the active run."""

from contextlib import contextmanager
from contextvars import ContextVar
from dataclasses import dataclass
from threading import Event
import time
from typing import Callable


@dataclass(frozen=True)
class DispatchLimits:
    deadline: float | None = None
    require_measurement: bool = False
    owns_cost: bool = False
    observer: Callable | None = None

    def remaining(self) -> float | None:
        if self.deadline is None:
            return None
        left = self.deadline - time.monotonic()
        if left <= 0:
            raise TimeoutError("run_deadline_exhausted")
        return left

    def timeout(self, requested: float) -> float:
        left = self.remaining()
        return min(requested, left) if left is not None else requested


run_limits = ContextVar("model_dispatch_limits", default=DispatchLimits())


class DispatchStopped(Exception):
    """A live owner terminated the operation. Never treat it as a counting failure."""

# A summary uses an independent Chat history but remains subject to the live
# material grants of the owning role. Worker threads inherit this context.
_material_checks: ContextVar[tuple[Callable[[], None], ...]] = ContextVar("model_material_checks", default=())


@contextmanager
def guard_materials(check: Callable[[], None] | None):
    if check is None:
        yield
        return
    # Resetting a ContextVar in the owner cannot recall a copy inherited by a
    # worker that is still waiting for a tokenizer response.
    closed = Event()

    def active():
        if closed.is_set():
            raise DispatchStopped("material_scope_closed")
        check()
        if closed.is_set():
            raise DispatchStopped("material_scope_closed")

    token = _material_checks.set((*_material_checks.get(), active))
    try:
        yield
    finally:
        closed.set()
        _material_checks.reset(token)


def check_materials() -> None:
    for check in _material_checks.get():
        check()
