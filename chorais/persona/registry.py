from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, ClassVar, Mapping

from chorais.execution.registry_errors import PersonaRegistryError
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
class PersonaCapabilities:
    """Capability metadata for one persona runtime payload."""

    supports_runtime_resolution: bool = True
    supports_provider_mapping: bool = True
    metadata: dict = field(default_factory=dict)


@dataclass(slots=True)
class PersonaProviderMapping:
    """Provider/model mapping metadata resolved for a persona."""

    provider: str | None = None
    model: str | None = None
    metadata: dict = field(default_factory=dict)


@dataclass(slots=True)
class PersonaMetadataExtension:
    """Identity metadata extension stored alongside persona payloads."""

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


class PersonaNotFoundError(PersonaRegistryError, KeyError):
    def __init__(self, persona: str) -> None:
        super().__init__(f"Persona payload '{persona}' is not registered")
        self.persona = persona


class PersonaCapabilityError(TypeError):
    """Raised when persona capabilities are structurally invalid."""


class PersonaMetadataError(ValueError):
    """Raised when persona metadata extensions are structurally invalid."""


class PersonaRegistry(BaseCategoryRegistry[dict[str, Any], PersonaCapabilities]):
    """Runtime registry for persona payloads and persona->provider mapping metadata."""

    category_name: ClassVar[str] = "personas"
    _entry_category: ClassVar[str] = "persona"
    _required_metadata_domains: ClassVar[tuple[str, ...]] = (
        "governance_contract",
        "security_contract",
    )

    def __init__(self) -> None:
        super().__init__()
        self._provider_mappings: dict[str, PersonaProviderMapping] = {}
        self._persona_metadata_extensions: dict[str, PersonaMetadataExtension] = {}

    @property
    def _payloads(self) -> dict[str, dict[str, Any]]:
        return self._adapters

    def register(
        self,
        name: str,
        payload: dict[str, Any],
        *,
        capabilities: PersonaCapabilities | None = None,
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
            # A+E remediation: normalize missing persona lookups to typed
            # contract errors expected by runtime callers.
            raise PersonaNotFoundError(name) from exc

    def get_entry(self, name: str) -> RegistryEntry:
        try:
            return super().get_entry(name)
        except KeyError as exc:
            raise PersonaNotFoundError(name) from exc

    def list(self) -> list[str]:
        return sorted(self._adapters)

    def capabilities(self, name: str) -> PersonaCapabilities:
        cached = self._capabilities.get(name)
        if cached is not None:
            return cached

        entry = self._entries.get(name)
        if entry is not None:
            contract = entry.metadata_extensions.get("capabilities_contract")
            if isinstance(contract, PersonaCapabilities):
                self._set_capabilities(name, contract)
                return contract
        return PersonaCapabilities()

    def register_capabilities(self, name: str, capabilities: PersonaCapabilities) -> None:
        self._set_capabilities(name, capabilities)

    def register_provider_mapping(
        self,
        name: str,
        *,
        provider: str | None,
        model: str | None,
        metadata: dict[str, Any] | None = None,
    ) -> None:
        self._provider_mappings[name] = PersonaProviderMapping(
            provider=provider,
            model=model,
            metadata=dict(metadata or {}),
        )

    def resolve_provider_mapping(self, name: str) -> PersonaProviderMapping:
        if name in self._provider_mappings:
            return self._provider_mappings[name]

        payload = self.get(name)
        provider = payload.get("provider") if isinstance(payload.get("provider"), str) else None
        model = payload.get("model") if isinstance(payload.get("model"), str) else None
        metadata = payload.get("metadata") if isinstance(payload.get("metadata"), dict) else {}
        return PersonaProviderMapping(provider=provider, model=model, metadata=dict(metadata))

    def register_metadata_extension(self, name: str, extension: PersonaMetadataExtension) -> None:
        self._persona_metadata_extensions[name] = extension

    def get_metadata_extension(self, name: str) -> PersonaMetadataExtension | None:
        return self._persona_metadata_extensions.get(name)

    def _build_entry(
        self,
        *,
        name: str,
        adapter: dict[str, Any],
        capabilities: PersonaCapabilities | None,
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

    def _validate_capabilities(self, capabilities: PersonaCapabilities | None) -> None:
        if capabilities is None:
            return
        if not isinstance(capabilities, PersonaCapabilities):
            raise PersonaCapabilityError("Persona capabilities must be PersonaCapabilities")

    def _diagnostic_code(self, short_code: str) -> str:
        """Return category-scoped diagnostic code for personas (X75xx)."""
        return "X75" + short_code

    def _validate_metadata_extensions(self, metadata_extensions: dict[str, Any]) -> None:
        if not isinstance(metadata_extensions, dict):
            raise PersonaMetadataError("Persona metadata_extensions must be a dict")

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
                raise PersonaMetadataError("Persona metadata keys must be strings")
            if key == "capabilities_contract":
                self._validate_capabilities(value)
                continue
            if not isinstance(value, Mapping) and not hasattr(value, "canonical_payload"):
                raise PersonaMetadataError(
                    f"Persona metadata domain '{key}' must be a mapping or typed contract"
                )

    # Backward-compatible helpers while call sites migrate.
    def register_persona_payload(self, name: str, version: str, payload: dict[str, Any]) -> None:
        key = f"{name}@{version}"
        self.register(key, payload)

    def get_persona_payload(self, name: str, version: str) -> dict[str, Any]:
        key = f"{name}@{version}"
        return self.get(key)


__all__ = [
    "PersonaCapabilityError",
    "PersonaCapabilities",
    "PersonaMetadataError",
    "PersonaMetadataExtension",
    "PersonaNotFoundError",
    "PersonaProviderMapping",
    "PersonaRegistry",
]
