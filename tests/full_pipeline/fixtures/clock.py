"""Deterministic clock fixtures for X.4.9 full-pipeline tests."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta, timezone


@dataclass(frozen=True)
class FixedClock:
    """Always returns the same timestamp."""

    fixed_time: datetime

    def now(self) -> datetime:
        return self.fixed_time


class IncrementingClock:
    """Returns timestamps incremented by one step on each call."""

    def __init__(self, start_time: datetime, step_seconds: int = 1) -> None:
        if step_seconds <= 0:
            raise ValueError("step_seconds must be positive")
        self._current = start_time
        self._step = timedelta(seconds=step_seconds)

    def now(self) -> datetime:
        value = self._current
        self._current = value + self._step
        return value


DEFAULT_FIXED_TIME = datetime(2026, 1, 1, 12, 0, tzinfo=timezone.utc)
