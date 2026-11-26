"""
Memory registry for the Chorus runtime.

Owns memory backend adapter registration, lookup, and capability metadata.
No knowledge of providers, safety, or any other runtime category.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, ClassVar, Mapping, Union

from chorais.memory.adapter import MemoryAdapter, MemoryBackendNotFoundError
from chorais.memory.backend import MemoryBackend
from chorais.registry.base_registry import (
    BaseCategoryRegistry,
    configuration_requirement_missing,
    parse_configuration_requirements,
    undeclared_configuration_values,
)
from chorais.registry_constants import DEFAULT_WORKSPACE_NAMESPACE
from chorais.registry_entry_boundary_adapter import (
    BoundaryContext,
    RegistryEntry,
    _extract_adapter_config,
    attach_boundary_metadata,
    construct_registry_entry,
)

# INV-E13-7 alignment (ECOS-E:14): the registry accepts BOTH adapter
# families at runtime — the legacy context-style :class:`MemoryAdapter` ABC
# and backend-style :class:`MemoryBackend` protocol implementations. The
# registry's declared adapter type is widened to match that runtime reality;
# registration no longer diverges from its type-level acceptance.
MemoryAdapterLike = Union[MemoryAdapter, MemoryBackend]


@dataclass(slots=True)
class MemoryCapabilities:
    """Capability registry entry for one memory backend adapter."""

    supports_embedding: bool = False
    supports_persistence: bool = False
    supports_retrieval: bool = True
    metadata: dict = field(default_factory=dict)


class MemoryCapabilityError(TypeError):
    """Raised when memory capabilities are structurally invalid."""


class MemoryMetadataError(ValueError):
    """Raised when memory metadata extensions are structurally invalid."""


class MemoryRegistry(BaseCategoryRegistry[MemoryAdapterLike, MemoryCapabilities]):
    """Runtime registry for memory backend adapters and their capabilities."""

    category_name: ClassVar[str] = "memory"
    _entry_category: ClassVar[str] = "memory"
    _required_metadata_domains: ClassVar[tuple[str, ...]] = (
        "security_contract",
        "provenance_contract",
    )

    def __init__(self) -> None:
        super().__init__()

    def register(
        self,
        name: str,
        adapter: MemoryAdapterLike,
        *,
        capabilities: MemoryCapabilities | None = None,
        boundary: str = "runtime_registry_registration",
        source: str = "runtime_registry",
        namespace: str = DEFAULT_WORKSPACE_NAMESPACE,
        metadata_extensions: dict[str, Any] | None = None,
        identity_version: str | None = None,
    ) -> None:
        self._validate_capabilities(capabilities)
        super().register(
            name,
            adapter,
            capabilities=self._with_backend_kind(capabilities, None),
            metadata_extensions=metadata_extensions,
            boundary=boundary,
            source=source,
            namespace=namespace,
            identity_version=identity_version,
        )

    def register_ephemeral_backend(
        self,
        name: str,
        adapter: MemoryAdapterLike,
        *,
        capabilities: MemoryCapabilities | None = None,
        metadata_extensions: dict[str, Any] | None = None,
        boundary: str = "runtime_registry_registration",
        source: str = "runtime_registry",
        namespace: str = DEFAULT_WORKSPACE_NAMESPACE,
        identity_version: str | None = None,
    ) -> None:
        self.register(
            name,
            adapter,
            capabilities=self._with_backend_kind(capabilities, "ephemeral"),
            metadata_extensions=metadata_extensions,
            boundary=boundary,
            source=source,
            namespace=namespace,
            identity_version=identity_version,
        )

    def register_durable_backend(
        self,
        name: str,
        adapter: MemoryAdapterLike,
        *,
        capabilities: MemoryCapabilities | None = None,
        metadata_extensions: dict[str, Any] | None = None,
        boundary: str = "runtime_registry_registration",
        source: str = "runtime_registry",
        namespace: str = DEFAULT_WORKSPACE_NAMESPACE,
        identity_version: str | None = None,
    ) -> None:
        self.register(
            name,
            adapter,
            capabilities=self._with_backend_kind(capabilities, "durable"),
            metadata_extensions=metadata_extensions,
            boundary=boundary,
            source=source,
            namespace=namespace,
            identity_version=identity_version,
        )

    def register_vector_backend(
        self,
        name: str,
        adapter: MemoryAdapterLike,
        *,
        capabilities: MemoryCapabilities | None = None,
        metadata_extensions: dict[str, Any] | None = None,
        boundary: str = "runtime_registry_registration",
        source: str = "runtime_registry",
        namespace: str = DEFAULT_WORKSPACE_NAMESPACE,
        identity_version: str | None = None,
    ) -> None:
        self.register(
            name,
            adapter,
            capabilities=self._with_backend_kind(capabilities, "vector"),
            metadata_extensions=metadata_extensions,
            boundary=boundary,
            source=source,
            namespace=namespace,
            identity_version=identity_version,
        )

    def register_capabilities(self, name: str, capabilities: MemoryCapabilities) -> None:
        """Associate capability metadata with a named backend."""
        self._set_capabilities(name, capabilities)

    def get(self, name: str) -> MemoryAdapterLike:
        try:
            return super().get(name)
        except KeyError as exc:
            raise MemoryBackendNotFoundError(name) from exc

    def get_entry(self, name: str) -> RegistryEntry:
        try:
            return super().get_entry(name)
        except KeyError as exc:
            raise MemoryBackendNotFoundError(name) from exc

    def get_capabilities(self, name: str) -> MemoryCapabilities:
        """
        Return capability metadata for a named backend.

        Returns default MemoryCapabilities if none have been registered.
        """
        cached = self._capabilities.get(name)
        if cached is not None:
            return cached

        entry = self._entries.get(name)
        if entry is not None:
            contract = entry.metadata_extensions.get("capabilities_contract")
            if isinstance(contract, MemoryCapabilities):
                self._set_capabilities(name, contract)
                return contract
        return MemoryCapabilities()

    def capabilities(self, name: str) -> MemoryCapabilities:
        """Protocol alias for capability lookup."""
        return self.get_capabilities(name)

    def list(self) -> list[str]:
        """Protocol alias for listing registry keys."""
        return self.list_backends()

    def list_backends(self) -> list[str]:
        """Return a stable-sorted list of all registered backend names."""
        return sorted(self._adapters)

    def backend_kind(self, name: str) -> str | None:
        caps = self.get_capabilities(name)
        metadata = caps.metadata if isinstance(caps.metadata, dict) else {}
        kind = metadata.get("backend_kind")
        return str(kind) if isinstance(kind, str) and kind.strip() else None

    def list_backend_names(self, backend_kind: str | None = None) -> list[str]:
        names = self.list_backends()
        if backend_kind is None:
            return names
        wanted = str(backend_kind).strip().lower()
        return [name for name in names if (self.backend_kind(name) or "").lower() == wanted]

    def select_backend(self, name: str, backend_kind: str | None = None) -> MemoryAdapterLike:
        adapter = self.get(name)
        if backend_kind is None:
            return adapter
        actual_kind = (self.backend_kind(name) or "").lower()
        expected_kind = str(backend_kind).strip().lower()
        if actual_kind != expected_kind:
            raise MemoryCapabilityError(
                f"Memory backend '{name}' kind mismatch: expected '{expected_kind}', got '{actual_kind or 'unknown'}'"
            )
        return adapter

    @staticmethod
    def _with_backend_kind(capabilities: MemoryCapabilities | None, backend_kind: str | None) -> MemoryCapabilities | None:
        if capabilities is None and backend_kind is None:
            return None
        if capabilities is None:
            capabilities = MemoryCapabilities()
        if backend_kind is None:
            return capabilities
        metadata = dict(capabilities.metadata)
        if backend_kind is not None:
            metadata["backend_kind"] = str(backend_kind)
        return MemoryCapabilities(
            supports_embedding=bool(capabilities.supports_embedding),
            supports_persistence=bool(capabilities.supports_persistence),
            supports_retrieval=bool(capabilities.supports_retrieval),
            metadata=metadata,
        )

    def _build_entry(
        self,
        *,
        name: str,
        adapter: MemoryAdapterLike,
        capabilities: MemoryCapabilities | None,
        boundary: str,
        source: str,
        namespace: str,
        metadata_extensions: dict[str, Any],
        identity_version: str,
    ) -> RegistryEntry:
        del capabilities
        entry = construct_registry_entry(
            {"name": name, "version": identity_version, "adapter": adapter},
            BoundaryContext(
                boundary=boundary,
                category=self._entry_category,
                namespace=namespace,
                entry_id=name,
                source=source,
                metadata=metadata_extensions,
            ),
        )
        entry = attach_boundary_metadata(
            entry,
            BoundaryContext(
                boundary=boundary,
                category=self._entry_category,
                namespace=namespace,
                entry_id=name,
                source=source,
                metadata=metadata_extensions,
            ),
        )
        return entry

    def _validate_capabilities(self, capabilities: MemoryCapabilities | None) -> None:
        if capabilities is None:
            return
        if not isinstance(capabilities, MemoryCapabilities):
            raise MemoryCapabilityError("Memory capabilities must be MemoryCapabilities")

    def _diagnostic_code(self, short_code: str) -> str:
        """Return category-scoped diagnostic code for memory (X7Axx)."""
        return "X7A" + short_code

    def _validate_metadata_extensions(self, metadata_extensions: dict[str, Any]) -> None:
        if not isinstance(metadata_extensions, dict):
            raise MemoryMetadataError("Memory metadata_extensions must be a dict")

        for domain in self._required_metadata_domains:
            if domain not in metadata_extensions:
                self.attach_diagnostic(
                    {
                        "code": self._diagnostic_code("01"),
                        "severity": "warning",
                        "boundary": "runtime_registry_registration",
                        "category": self.category_name,
                        "entry_id": "*",
                        "message": f"Missing recommended metadata domain: {domain}",
                        "details": {"domain": domain},
                    }
                )

        for key, value in metadata_extensions.items():
            if not isinstance(key, str):
                raise MemoryMetadataError("Memory metadata keys must be strings")
            if key == "capabilities_contract":
                self._validate_capabilities(value)
                continue
            if not isinstance(value, Mapping) and not hasattr(value, "canonical_payload"):
                raise MemoryMetadataError(
                    f"Memory metadata domain '{key}' must be a mapping or typed contract"
                )

        security = metadata_extensions.get("security_contract")
        if isinstance(security, Mapping):
            if "trust_level" not in security:
                raise MemoryMetadataError("security_contract requires trust_level")
        elif security is not None and not hasattr(security, "trust_level"):
            raise MemoryMetadataError("security_contract must expose trust_level")

    def _validate_configuration_requirements(
        self,
        *,
        name: str,
        adapter: MemoryAdapterLike,
        metadata_extensions: dict[str, Any],
    ) -> None:
        """FC-003B G-1: admission validation of declared configuration.

        Mirrors the provider registry seam: memory providers may declare
        ``configuration_requirements``; required values absent from the
        adapter's own configuration snapshot reject registration; undeclared
        supplied values produce a warning diagnostic; the admission outcome is
        recorded as a redacted metadata domain (key names only, never values).
        """
        requirements = metadata_extensions.get("configuration_requirements")
        if requirements is None:
            return
        required, optional = parse_configuration_requirements(
            requirements, error_factory=MemoryMetadataError
        )
        adapter_config = _extract_adapter_config(adapter)
        missing = sorted(
            key for key in required if configuration_requirement_missing(adapter_config, key)
        )
        if missing:
            raise MemoryMetadataError(
                f"memory provider '{name}' configuration requirements unsatisfied: "
                "missing required values: " + ", ".join(missing)
            )
        undeclared = undeclared_configuration_values(adapter_config, required, optional)
        if undeclared:
            self.attach_diagnostic(
                {
                    "code": self._diagnostic_code("02"),
                    "severity": "warning",
                    "boundary": "runtime_registry_registration",
                    "category": self.category_name,
                    "entry_id": name,
                    "message": (
                        f"memory provider '{name}' supplied undeclared configuration values"
                    ),
                    "details": {"keys": undeclared},
                }
            )
        metadata_extensions["configuration_admission"] = {
            "status": "admitted_with_warnings" if undeclared else "admitted",
            "required_declared": list(required),
            "optional_declared": list(optional),
            "required_satisfied": list(required),
            "missing_required": [],
            "undeclared_values": undeclared,
            "redacted": True,
        }


__all__ = [
    "MemoryAdapterLike",
    "MemoryCapabilityError",
    "MemoryCapabilities",
    "MemoryMetadataError",
    "MemoryRegistry",
]
