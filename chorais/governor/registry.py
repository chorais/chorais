"""Governor registry for token/concurrency/rate governance backends (X.4.7.1)."""

from __future__ import annotations

from typing import Any

from chorais.execution.registry_errors import GovernorRegistryError
from chorais.governor.backend.interface import (
    GovernorBackend,
    assert_governor_backend_conformance,
)
from chorais.governor.models import GovernorBackendCapabilities
from chorais.registry.base_registry import BaseCategoryRegistry
from chorais.registry_constants import DEFAULT_WORKSPACE_NAMESPACE


class GovernorBackendNotFoundError(GovernorRegistryError):
    """Raised when a governor backend is not found in the registry."""

    def __init__(self, name: str) -> None:
        self.name = name
        super().__init__(f"Governor backend {name!r} not found in registry")


class GovernorRegistry(BaseCategoryRegistry):
    """
    Runtime registry for governor backends and their capabilities.

    Conforms to unified registry contract:
    - get(name: str) -> backend
    - list() -> list[str]
    - capabilities(name: str) -> GovernorBackendCapabilities

    Dormant-subclass conformance: this registry keeps its own typed backend
    store and typed error surface; the BaseCategoryRegistry registration
    machinery is never invoked. Inherited Base accessors are neutralised at
    class level so hub lookups retain their existing semantics.
    """

    category_name = "governors"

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
        self._backends: dict[str, GovernorBackend] = {}
        self._capabilities: dict[str, GovernorBackendCapabilities] = {}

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
            "GovernorRegistry is a dormant BaseCategoryRegistry subclass; "
            "Base entry construction is not used"
        )

    def _validate_capabilities(self, capabilities: Any) -> None:
        """Structurally-required inert override for dormant-subclass conformance; never invoked in the dormant path."""
        raise NotImplementedError(
            "GovernorRegistry is a dormant BaseCategoryRegistry subclass; "
            "Base capability validation is not used"
        )

    def _validate_metadata_extensions(self, metadata_extensions: dict[str, Any]) -> None:
        """Structurally-required inert override for dormant-subclass conformance; never invoked in the dormant path."""
        raise NotImplementedError(
            "GovernorRegistry is a dormant BaseCategoryRegistry subclass; "
            "Base metadata validation is not used"
        )

    def _diagnostic_code(self, short_code: str) -> str:
        """Structurally-required inert override for dormant-subclass conformance; never invoked in the dormant path."""
        raise NotImplementedError(
            "GovernorRegistry is a dormant BaseCategoryRegistry subclass; "
            "Base diagnostic codes are not used"
        )

    def register(
        self, name: str, backend: GovernorBackend, *, identity_version: str | None = None
    ) -> None:
        """Backward-compatible alias for register_backend()."""
        self.register_backend(name, backend, identity_version=identity_version)

    def register_backend(
        self, name: str, backend: GovernorBackend, *, identity_version: str | None = None
    ) -> None:
        """Register a governor backend under a given name.

        Dormant-subclass conformance: governor backends are keyed by name
        only and no registry identity entry is constructed, so the declared
        ``identity_version`` is accepted for interface conformance (ADR-0151
        call-site uniformity) and carries no identity semantics here.
        """
        del identity_version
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
