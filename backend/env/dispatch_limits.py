"""Transport constraints inherited by worker threads from the active run."""

from contextvars import ContextVar
from dataclasses import dataclass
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
