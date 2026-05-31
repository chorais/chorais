from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timedelta

from chorais.runtime.replay_contract import (
    CanonicalTimestamp,
    OperationalEvent,
    OperationalEventChain,
    ReplaySimulationPlan,
    StasisWindow,
)


@dataclass(slots=True)
class OperationalSimulator:
    """Deterministic operational simulator driven only by ReplaySimulationPlan."""

    plan: ReplaySimulationPlan
    _retry_index: int = field(default=0, init=False)
    _backoff_index: int = field(default=0, init=False)
    _stasis_index: int = field(default=0, init=False)
    _event_counter: int = field(default=0, init=False)
    _event_chain: OperationalEventChain = field(default_factory=OperationalEventChain, init=False)

    def next_retry_delay_ms(self) -> int | None:
        if self._retry_index >= self.plan.retry_schedule.attempts:
            return None
        if self._retry_index >= len(self.plan.retry_schedule.intervals_ms):
            return None
        value = int(self.plan.retry_schedule.intervals_ms[self._retry_index])
        self._retry_index += 1
        return value

    def next_backoff_delay_ms(self) -> int | None:
        if self._backoff_index >= len(self.plan.backoff_schedule.intervals_ms):
            return None
        value = int(self.plan.backoff_schedule.intervals_ms[self._backoff_index])
        self._backoff_index += 1
        return value

    def current_stasis_window(self) -> StasisWindow | None:
        if self._stasis_index >= len(self.plan.stasis_windows):
            return None
        return self.plan.stasis_windows[self._stasis_index]

    def record_operational_event(self, kind: str, details: str) -> OperationalEvent:
        event = OperationalEvent(
            at=self._event_timestamp_for(kind),
            kind=kind,
            details=details,
        )
        self._event_chain.events.append(event)
        if kind == "stasis_exit" and self._stasis_index < len(self.plan.stasis_windows):
            self._stasis_index += 1
        self._event_counter += 1
        return event

    def operational_chain(self) -> OperationalEventChain:
        return OperationalEventChain(events=list(self._event_chain.events))

    def _event_timestamp_for(self, kind: str) -> CanonicalTimestamp:
        current_window = self.current_stasis_window()
        if current_window is not None and kind == "stasis_enter":
            return current_window.from_ts
        if current_window is not None and kind == "stasis_exit":
            return current_window.to_ts

        base = datetime(2026, 1, 1, 0, 0, 0)
        return CanonicalTimestamp.from_datetime(base + timedelta(seconds=self._event_counter))
