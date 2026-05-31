"""Governor registry for token/concurrency/rate governance backends (X.4.7.1)."""

from __future__ import annotations

from chorais.execution.registry_errors import GovernorRegistryError
from chorais.governor.backend.interface import (
    GovernorBackend,
    assert_governor_backend_conformance,
)
from chorais.governor.models import GovernorBackendCapabilities


class GovernorBackendNotFoundError(GovernorRegistryError):
    """Raised when a governor backend is not found in the registry."""

    def __init__(self, name: str) -> None:
        self.name = name
        super().__init__(f"Governor backend {name!r} not found in registry")


class GovernorRegistry:
    """
    Runtime registry for governor backends and their capabilities.

    Conforms to unified registry contract:
    - get(name: str) -> backend
    - list() -> list[str]
    - capabilities(name: str) -> GovernorBackendCapabilities
    """

    def __init__(self) -> None:
        self._backends: dict[str, GovernorBackend] = {}
        self._capabilities: dict[str, GovernorBackendCapabilities] = {}

    def register(self, name: str, backend: GovernorBackend) -> None:
        """Backward-compatible alias for register_backend()."""
        self.register_backend(name, backend)

    def register_backend(self, name: str, backend: GovernorBackend) -> None:
        """Register a governor backend under a given name."""
        assert_governor_backend_conformance(backend)
        self._backends[name] = backend

    def register_capabilities(
        self, name: str, capabilities: GovernorBackendCapabilities
    ) -> None:
        """Register explicit capability metadata for a backend."""
        self._capabilities[name] = capabilities

    def get(self, name: str) -> GovernorBackend:
        """Retrieve a registered governor backend by name."""
        backend = self._backends.get(name)
        if backend is None:
            raise GovernorBackendNotFoundError(name)
        return backend

    def list(self) -> list[str]:
        """Return sorted list of registered backend names."""
        return sorted(self._backends.keys())

    def capabilities(self, name: str) -> GovernorBackendCapabilities:
        """Return backend capabilities, preferring explicit registry metadata."""
        if name not in self._backends:
            raise GovernorBackendNotFoundError(name)
        if name in self._capabilities:
            return self._capabilities[name]

        backend = self._backends[name]
        caps = backend.capabilities()
        if isinstance(caps, GovernorBackendCapabilities):
            return caps
        return GovernorBackendCapabilities()


__all__ = [
    "GovernorBackendNotFoundError",
    "GovernorRegistry",
]
