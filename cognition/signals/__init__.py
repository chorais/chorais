"""
Signal Contracts & Dispatcher Skeleton

Authoritative contracts:
    - docs/design/chorais/cognition-engine-api.md
"""

from dataclasses import dataclass
from typing import Any, Mapping

from cognition.engine.exceptions import SignalDispatchError


@dataclass(frozen=True)
class Signal:
    """
    A signal emitted during cognition execution.
    """

    signal_type: str
    payload: Mapping[str, Any]


class SignalDispatcher:
    """
    Base dispatcher for emitting signals during cognition execution.

    MVP rules:
        - No logic is implemented.
        - All method bodies must raise NotImplementedError().
    """

    def dispatch(self, signal: Signal) -> None:
        """
        Emit a signal.

        Raises:
            SignalDispatchError (from engine.exceptions)
        """
        if not isinstance(signal, Signal):
            raise SignalDispatchError("signal must be a Signal instance")
        if not signal.signal_type:
            raise SignalDispatchError("signal_type is required")
        if not isinstance(signal.payload, Mapping):
            raise SignalDispatchError("signal payload must be a mapping")
        self._last_signal = signal

    def __init__(self) -> None:
        self._last_signal: Signal | None = None
