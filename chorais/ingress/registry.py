"""
IngressRegistry — runtime registry for ingress backends (X.4.5.1).

Owns ingress backend registration, lookup, and capability metadata.
No knowledge of providers, memory, safety, or any other runtime category.
Conforms to the unified RuntimeRegistry protocol: get, list, capabilities.
"""

from __future__ import annotations

from chorais.execution.registry_errors import IngressRegistryError
from chorais.ingress.models import IngressBackendCapabilities


class IngressBackendNotFoundError(IngressRegistryError):
    """Raised when an ingress backend is not found in the registry."""

    def __init__(self, name: str) -> None:
        self.name = name
        super().__init__(f"Ingress backend {name!r} not found in registry")


class IngressRegistry:
    """
    Runtime registry for ingress backends and their capability metadata.

    Conforms to the unified registry contract:
    - get(name: str) -> backend
    - list() -> list[str]
    - capabilities(name: str) -> IngressBackendCapabilities
    """

    def __init__(self) -> None:
        self._backends: dict[str, object] = {}
        self._capabilities: dict[str, IngressBackendCapabilities] = {}

    def register(self, name: str, backend: object) -> None:
        """Register an ingress backend under a given name."""
        self._backends[name] = backend

    def register_backend(self, name: str, backend: object) -> None:
        """Alias for register() to support backend-oriented runtime paths."""
        self._backends[name] = backend

    def register_capabilities(
        self, name: str, capabilities: IngressBackendCapabilities
    ) -> None:
        """Register capability metadata for a backend."""
        self._capabilities[name] = capabilities

    def get(self, name: str) -> object:
        """
        Retrieve a registered ingress backend by name.

        Raises:
            IngressBackendNotFoundError: If no backend is registered under name.
        """
        if name not in self._backends:
            raise IngressBackendNotFoundError(name)
        return self._backends[name]

    def list(self) -> list[str]:
        """Return sorted list of registered backend names."""
        return sorted(self._backends.keys())

    def capabilities(self, name: str) -> IngressBackendCapabilities:
        """
        Return capability metadata for a backend.

        If not explicitly registered, returns default capabilities.

        Raises:
            IngressBackendNotFoundError: If no backend is registered under name.
        """
        if name not in self._backends:
            raise IngressBackendNotFoundError(name)
        if name in self._capabilities:
            return self._capabilities[name]
        # Derive from backend if it implements capabilities()
        backend = self._backends[name]
        if hasattr(backend, "capabilities") and callable(backend.capabilities):
            caps = backend.capabilities()
            if isinstance(caps, IngressBackendCapabilities):
                return caps
        return IngressBackendCapabilities()
