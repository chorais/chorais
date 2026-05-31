from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable, Protocol, runtime_checkable


@runtime_checkable
class LifecycleComponent(Protocol):
    def load(self) -> Any: ...

    def validate(self) -> None: ...


@runtime_checkable
class SafetyComponent(Protocol):
    def enforce(self, payload: Any) -> None: ...


@runtime_checkable
class VerificationComponent(Protocol):
    def verify(self, payload: Any) -> None: ...


@runtime_checkable
class SerializerComponent(Protocol):
    def serialize(self, payload: Any) -> bytes: ...

    def deserialize(self, payload: bytes) -> Any: ...


@runtime_checkable
class TransportComponent(Protocol):
    def send(self, envelope: Any) -> Any: ...

    def receive(self) -> Any: ...


SafetyHook = Callable[[Any], None]
VerificationHook = Callable[[Any], None]


@dataclass(slots=True)
class HookBundle:
    pre: list[VerificationHook]
    post: list[VerificationHook]
    safety: list[SafetyHook]


__all__ = [
    "HookBundle",
    "LifecycleComponent",
    "SafetyComponent",
    "SerializerComponent",
    "TransportComponent",
    "VerificationComponent",
]
