from __future__ import annotations

from typing import Any, Protocol, TypeVar, runtime_checkable

AdapterT = TypeVar("AdapterT")
CapabilitiesT = TypeVar("CapabilitiesT")


@runtime_checkable
class RuntimeRegistry(Protocol[AdapterT, CapabilitiesT]):
    """Base protocol all runtime category registries must satisfy."""

    def get(self, name: str) -> AdapterT:
        ...

    def list(self) -> list[str]:
        ...

    def capabilities(self, name: str) -> CapabilitiesT:
        ...


@runtime_checkable
class RegistryProvider(Protocol):
    """Plugin interface for supplying a registry category to the runtime hub."""

    @property
    def category_name(self) -> str:
        ...

    def create_registry(self) -> RuntimeRegistry[Any, Any]:
        ...


class RegistryProtocolError(TypeError):
    """Raised when a value does not satisfy the RuntimeRegistry protocol."""

    def __init__(self, field_name: str, value: Any) -> None:
        super().__init__(
            f"Registry field '{field_name}' must satisfy RuntimeRegistry protocol; got {type(value).__name__}"
        )
        self.field_name = field_name
        self.value = value


def assert_runtime_registry(value: Any, field_name: str) -> None:
    """Validate a hub field conforms to RuntimeRegistry protocol."""
    if not isinstance(value, RuntimeRegistry):
        raise RegistryProtocolError(field_name, value)


__all__ = [
    "RegistryProvider",
    "RegistryProtocolError",
    "RuntimeRegistry",
    "assert_runtime_registry",
]
