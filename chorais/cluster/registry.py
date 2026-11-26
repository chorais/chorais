from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, ClassVar, Mapping

from chorais.registry_errors import ClusterRegistryError
from chorais.registry.base_registry import BaseCategoryRegistry
from chorais.registry_constants import DEFAULT_WORKSPACE_NAMESPACE
from chorais.registry_entry_boundary_adapter import (
    BoundaryContext,
    RegistryEntry,
    attach_boundary_metadata,
    construct_registry_entry,
)
from chorais.runtime.orchestration.identity_governance import (
    BehavioralProfile,
    CompatibilityDeclaration,
    CompatibilityProfile,
    EthicalProfile,
    ForensicsProfile,
    GovernanceProfile,
    IdentityProfile,
    LifecycleGovernanceProfile,
    LifecycleProfile,
)


@dataclass(slots=True)
class ClusterCapabilities:
    """Capability metadata for one cluster runtime payload."""

    supports_runtime_resolution: bool = True
    supports_persona_routing: bool = True
    metadata: dict = field(default_factory=dict)


@dataclass(slots=True)
class ClusterPersonaMapping:
    """Persona routing metadata resolved for a cluster."""

    personas: list[str] = field(default_factory=list)
    metadata: dict = field(default_factory=dict)


@dataclass(slots=True)
class ClusterMetadataExtension:
    """Identity metadata extension stored alongside cluster payloads."""

    identity: IdentityProfile | None = None
    governance: GovernanceProfile | None = None
    behavioral: BehavioralProfile | None = None
    lifecycle: LifecycleProfile | None = None
    lifecycle_governance: LifecycleGovernanceProfile | None = None
    forensics: ForensicsProfile | None = None
    ethics: EthicalProfile | None = None
    compatibility_profile: CompatibilityProfile | None = None
    posture: str = "chorais@1.0.0"
    compatibility: CompatibilityDeclaration | None = None
    metadata: dict = field(default_factory=dict)


class ClusterNotFoundError(ClusterRegistryError, KeyError):
    def __init__(self, cluster: str) -> None:
        super().__init__(f"Cluster payload '{cluster}' is not registered")
        self.cluster = cluster


class ClusterCapabilityError(TypeError):
    """Raised when cluster capabilities are structurally invalid."""


class ClusterMetadataError(ValueError):
    """Raised when cluster metadata extensions are structurally invalid."""


class ClusterRegistry(BaseCategoryRegistry[dict[str, Any], ClusterCapabilities]):
    """Runtime registry for cluster payloads and cluster->persona routing metadata."""

    category_name: ClassVar[str] = "clusters"
    _entry_category: ClassVar[str] = "cluster"
    _required_metadata_domains: ClassVar[tuple[str, ...]] = (
        "governance_contract",
        "security_contract",
    )

    def __init__(self) -> None:
        super().__init__()
        self._persona_mappings: dict[str, ClusterPersonaMapping] = {}
        self._cluster_metadata_extensions: dict[str, ClusterMetadataExtension] = {}

    @property
    def _payloads(self) -> dict[str, dict[str, Any]]:
        return self._adapters

    def register(
        self,
        name: str,
        payload: dict[str, Any],
        *,
        capabilities: ClusterCapabilities | None = None,
        boundary: str = "runtime_registry_registration",
        source: str = "runtime_registry",
        namespace: str = DEFAULT_WORKSPACE_NAMESPACE,
        metadata_extensions: dict[str, Any] | None = None,
        identity_version: str | None = None,
    ) -> None:
        super().register(
            name,
            dict(payload),
            capabilities=capabilities,
            metadata_extensions=metadata_extensions,
            boundary=boundary,
            source=source,
            namespace=namespace,
            identity_version=identity_version,
        )

    def _declared_identity_version(
        self,
        *,
        name: str,
        adapter: dict[str, Any],
        metadata_extensions: dict[str, Any],
    ) -> str | None:
        del name, metadata_extensions
        if isinstance(adapter, Mapping):
            text = str(adapter.get("version") or "").strip()
            if text:
                return text
        return None

    def get(self, name: str) -> dict[str, Any]:
        try:
            return dict(super().get(name))
        except KeyError as exc:
            # A+E remediation: normalize missing cluster lookups to typed
            # contract errors expected by runtime callers.
            raise ClusterNotFoundError(name) from exc

    def get_entry(self, name: str) -> RegistryEntry:
        try:
            return super().get_entry(name)
        except KeyError as exc:
            raise ClusterNotFoundError(name) from exc

    def list(self) -> list[str]:
        return sorted(self._adapters)

    def capabilities(self, name: str) -> ClusterCapabilities:
        cached = self._capabilities.get(name)
        if cached is not None:
            return cached

        entry = self._entries.get(name)
        if entry is not None:
            contract = entry.metadata_extensions.get("capabilities_contract")
            if isinstance(contract, ClusterCapabilities):
                self._set_capabilities(name, contract)
                return contract
        return ClusterCapabilities()

    def register_capabilities(self, name: str, capabilities: ClusterCapabilities) -> None:
        self._set_capabilities(name, capabilities)

    def register_persona_mapping(
        self,
        name: str,
        personas: list[str],
        *,
        metadata: dict[str, Any] | None = None,
    ) -> None:
        self._persona_mappings[name] = ClusterPersonaMapping(
            personas=list(personas),
            metadata=dict(metadata or {}),
        )

    def resolve_persona_mapping(self, name: str) -> ClusterPersonaMapping:
        if name in self._persona_mappings:
            return self._persona_mappings[name]

        payload = self.get(name)
        personas = payload.get("personas") if isinstance(payload.get("personas"), list) else []
        coerced_personas = [p for p in personas if isinstance(p, str)]
        metadata = payload.get("metadata") if isinstance(payload.get("metadata"), dict) else {}
        return ClusterPersonaMapping(personas=coerced_personas, metadata=dict(metadata))

    def register_metadata_extension(self, name: str, extension: ClusterMetadataExtension) -> None:
        self._cluster_metadata_extensions[name] = extension

    def get_metadata_extension(self, name: str) -> ClusterMetadataExtension | None:
        return self._cluster_metadata_extensions.get(name)

    def _build_entry(
        self,
        *,
        name: str,
        adapter: dict[str, Any],
        capabilities: ClusterCapabilities | None,
        boundary: str,
        source: str,
        namespace: str,
        metadata_extensions: dict[str, Any],
        identity_version: str,
    ) -> RegistryEntry:
        del capabilities
        entry = construct_registry_entry(
            {
                "name": name,
                "version": identity_version,
                "adapter": adapter,
            },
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

    def _validate_capabilities(self, capabilities: ClusterCapabilities | None) -> None:
        if capabilities is None:
            return
        if not isinstance(capabilities, ClusterCapabilities):
            raise ClusterCapabilityError("Cluster capabilities must be ClusterCapabilities")

    def _diagnostic_code(self, short_code: str) -> str:
        """Return category-scoped diagnostic code for clusters (X76xx)."""
        return "X76" + short_code

    def _validate_metadata_extensions(self, metadata_extensions: dict[str, Any]) -> None:
        if not isinstance(metadata_extensions, dict):
            raise ClusterMetadataError("Cluster metadata_extensions must be a dict")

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
                raise ClusterMetadataError("Cluster metadata keys must be strings")
            if key == "capabilities_contract":
                self._validate_capabilities(value)
                continue
            if not isinstance(value, Mapping) and not hasattr(value, "canonical_payload"):
                raise ClusterMetadataError(
                    f"Cluster metadata domain '{key}' must be a mapping or typed contract"
                )

    # Backward-compatible helpers while call sites migrate.
    def register_cluster_payload(self, name: str, version: str, payload: dict[str, Any]) -> None:
        key = f"{name}@{version}"
        self.register(key, payload)

    def get_cluster_payload(self, name: str, version: str) -> dict[str, Any]:
        key = f"{name}@{version}"
        return self.get(key)


__all__ = [
    "ClusterCapabilityError",
    "ClusterCapabilities",
    "ClusterMetadataError",
    "ClusterMetadataExtension",
    "ClusterNotFoundError",
    "ClusterPersonaMapping",
    "ClusterRegistry",
]
