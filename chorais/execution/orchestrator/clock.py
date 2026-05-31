"""Clock abstractions for deterministic orchestrator timestamps (X.4.8.B)."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Protocol


class Clock(Protocol):
    """Protocol for orchestrator time providers."""

    def now(self) -> datetime:
        """Return current time as timezone-aware datetime."""


@dataclass(frozen=True)
class SystemClock:
    """Default wall-clock implementation used in production runtime flows."""

    def now(self) -> datetime:
        return datetime.now(timezone.utc)


@dataclass
class FixedClock:
    """Deterministic fixed clock for tests and replay assertions."""

    fixed_time: datetime

    def now(self) -> datetime:
        return self.fixed_time


__all__ = ["Clock", "FixedClock", "SystemClock"]
