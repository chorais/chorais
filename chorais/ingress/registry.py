"""
IngressRegistry — runtime registry for ingress backends (X.4.5.1).

Owns ingress backend registration, lookup, and capability metadata.
No knowledge of providers, memory, safety, or any other runtime category.
Conforms to the unified RuntimeRegistry protocol: get, list, capabilities.
"""

from __future__ import annotations

from typing import Any

from chorais.execution.registry_errors import IngressRegistryError
from chorais.ingress.models import IngressBackendCapabilities
from chorais.registry.base_registry import BaseCategoryRegistry
from chorais.registry_constants import DEFAULT_WORKSPACE_NAMESPACE


class IngressBackendNotFoundError(IngressRegistryError):
    """Raised when an ingress backend is not found in the registry."""

    def __init__(self, name: str) -> None:
        self.name = name
        super().__init__(f"Ingress backend {name!r} not found in registry")


class IngressRegistry(BaseCategoryRegistry):
    """
    Runtime registry for ingress backends and their capability metadata.

    Conforms to the unified registry contract:
    - get(name: str) -> backend
    - list() -> list[str]
    - capabilities(name: str) -> IngressBackendCapabilities

    Dormant-subclass conformance: this registry keeps its own typed backend
    store and typed error surface; the BaseCategoryRegistry registration
    machinery is never invoked. Inherited Base accessors are neutralised at
    class level so hub lookups retain their existing semantics.
    """

    category_name = "ingress"

    # Structurally-required neutralisation of inherited Base accessors: the
    # dormant registry exposes no Base entry-substrate surface. Leaving these
    # inherited would let RuntimeRegistryHub.get_entry / list_entries read the
    # empty Base ``_entries`` substrate and change lookup semantics.
    get_entry = None
    iter_entries = None
    get_metadata_extensions = None
    get_capabilities = None
    attach_diagnostic = None

    def __init__(self) -> None:
        super().__init__()
        self._backends: dict[str, object] = {}
        self._capabilities: dict[str, IngressBackendCapabilities] = {}

    # ------------------------------------------------------------------
    # Structurally-required inert overrides (dormant-subclass conformance).
    # These abstract hooks are never invoked in the dormant path; the
    # register/register_backend/register_capabilities bodies below do not
    # call Base registration machinery.
    # ------------------------------------------------------------------

    def _build_entry(
        self,
        *,
        name: str,
        adapter: Any,
        capabilities: Any = None,
        metadata_extensions: dict[str, Any] | None = None,
        boundary: str = "",
        source: str = "",
        namespace: str = DEFAULT_WORKSPACE_NAMESPACE,
    ) -> Any:
        """Structurally-required inert override for dormant-subclass conformance; never invoked in the dormant path."""
        raise NotImplementedError(
            "IngressRegistry is a dormant BaseCategoryRegistry subclass; "
            "Base entry construction is not used"
        )

    def _validate_capabilities(self, capabilities: Any) -> None:
        """Structurally-required inert override for dormant-subclass conformance; never invoked in the dormant path."""
        raise NotImplementedError(
            "IngressRegistry is a dormant BaseCategoryRegistry subclass; "
            "Base capability validation is not used"
        )

    def _validate_metadata_extensions(self, metadata_extensions: dict[str, Any]) -> None:
        """Structurally-required inert override for dormant-subclass conformance; never invoked in the dormant path."""
        raise NotImplementedError(
            "IngressRegistry is a dormant BaseCategoryRegistry subclass; "
            "Base metadata validation is not used"
        )

    def _diagnostic_code(self, short_code: str) -> str:
        """Structurally-required inert override for dormant-subclass conformance; never invoked in the dormant path."""
        raise NotImplementedError(
            "IngressRegistry is a dormant BaseCategoryRegistry subclass; "
            "Base diagnostic codes are not used"
        )

    def register(
        self, name: str, backend: object, *, identity_version: str | None = None
    ) -> None:
        """Register an ingress backend under a given name."""
        del identity_version  # dormant registry: no identity entry constructed
        self._backends[name] = backend

    def register_backend(
        self, name: str, backend: object, *, identity_version: str | None = None
    ) -> None:
        """Alias for register() to support backend-oriented runtime paths."""
        del identity_version  # dormant registry: no identity entry constructed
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
