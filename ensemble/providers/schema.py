from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Mapping

_SCHEMA_VERSION = "x10.provider.v1"


class ProviderBundleValidationError(ValueError):
    """Raised when provider bundle metadata is invalid."""


@dataclass(frozen=True)
class CapabilityDeclaration:
    supports_streaming: bool
    supports_batch: bool
    supports_tools: bool
    supports_vision: bool
    supported_models: tuple[str, ...] = field(default_factory=tuple)
    metadata: Mapping[str, Any] = field(default_factory=dict)

    @staticmethod
    def from_dict(payload: Mapping[str, Any]) -> "CapabilityDeclaration":
        if not isinstance(payload, Mapping):
            raise ProviderBundleValidationError("capabilities must be a mapping")

        models = payload.get("supported_models", ())
        if not isinstance(models, (list, tuple)):
            raise ProviderBundleValidationError("capabilities.supported_models must be a list")

        normalized_models = []
        for item in models:
            if not isinstance(item, str) or not item.strip():
                raise ProviderBundleValidationError(
                    "capabilities.supported_models must contain non-empty strings"
                )
            normalized_models.append(item.strip())

        metadata = payload.get("metadata", {})
        if not isinstance(metadata, Mapping):
            raise ProviderBundleValidationError("capabilities.metadata must be a mapping")

        return CapabilityDeclaration(
            supports_streaming=bool(payload.get("supports_streaming", False)),
            supports_batch=bool(payload.get("supports_batch", False)),
            supports_tools=bool(payload.get("supports_tools", False)),
            supports_vision=bool(payload.get("supports_vision", False)),
            supported_models=tuple(sorted(set(normalized_models))),
            metadata=dict(sorted((str(k), v) for k, v in metadata.items())),
        )


@dataclass(frozen=True)
class PersonaCompatibility:
    allowed_personas: tuple[str, ...]

    @staticmethod
    def from_dict(payload: Mapping[str, Any]) -> "PersonaCompatibility":
        if not isinstance(payload, Mapping):
            raise ProviderBundleValidationError("persona_compatibility must be a mapping")
        personas = payload.get("allowed_personas")
        if not isinstance(personas, (list, tuple)) or not personas:
            raise ProviderBundleValidationError(
                "persona_compatibility.allowed_personas must be a non-empty list"
            )
        normalized = []
        for item in personas:
            if not isinstance(item, str) or not item.strip():
                raise ProviderBundleValidationError(
                    "persona_compatibility.allowed_personas must contain non-empty strings"
                )
            normalized.append(item.strip())
        return PersonaCompatibility(allowed_personas=tuple(sorted(set(normalized))))


@dataclass(frozen=True)
class GovernanceCompatibility:
    supported_envelopes: tuple[str, ...]

    @staticmethod
    def from_dict(payload: Mapping[str, Any]) -> "GovernanceCompatibility":
        if not isinstance(payload, Mapping):
            raise ProviderBundleValidationError("governance_compatibility must be a mapping")
        envelopes = payload.get("supported_envelopes")
        if not isinstance(envelopes, (list, tuple)) or not envelopes:
            raise ProviderBundleValidationError(
                "governance_compatibility.supported_envelopes must be a non-empty list"
            )
        normalized = []
        for item in envelopes:
            if not isinstance(item, str) or not item.strip():
                raise ProviderBundleValidationError(
                    "governance_compatibility.supported_envelopes must contain non-empty strings"
                )
            normalized.append(item.strip())
        return GovernanceCompatibility(supported_envelopes=tuple(sorted(set(normalized))))


@dataclass(frozen=True)
class AdapterReference:
    entrypoint: str
    metadata: Mapping[str, Any] = field(default_factory=dict)

    @staticmethod
    def from_dict(payload: Mapping[str, Any]) -> "AdapterReference":
        if not isinstance(payload, Mapping):
            raise ProviderBundleValidationError("adapter must be a mapping")
        entrypoint = payload.get("entrypoint")
        if not isinstance(entrypoint, str) or ":" not in entrypoint:
            raise ProviderBundleValidationError("adapter.entrypoint must be a 'module:attribute' string")
        metadata = payload.get("metadata", {})
        if not isinstance(metadata, Mapping):
            raise ProviderBundleValidationError("adapter.metadata must be a mapping")
        return AdapterReference(
            entrypoint=entrypoint.strip(),
            metadata=dict(sorted((str(k), v) for k, v in metadata.items())),
        )


@dataclass(frozen=True)
class ProviderMetadata:
    schema_version: str
    provider_id: str
    display_name: str
    version: str
    capabilities: CapabilityDeclaration
    metadata: Mapping[str, Any]
    persona_compatibility: PersonaCompatibility
    governance_compatibility: GovernanceCompatibility
    adapter: AdapterReference

    @staticmethod
    def from_dict(payload: Mapping[str, Any]) -> "ProviderMetadata":
        if not isinstance(payload, Mapping):
            raise ProviderBundleValidationError("provider metadata must be a mapping")

        schema_version = payload.get("schema_version")
        if schema_version != _SCHEMA_VERSION:
            raise ProviderBundleValidationError(
                f"schema_version must be '{_SCHEMA_VERSION}'"
            )

        provider_id = payload.get("provider_id")
        if not isinstance(provider_id, str) or not provider_id.strip():
            raise ProviderBundleValidationError("provider_id must be a non-empty string")
        normalized_provider_id = provider_id.strip()

        display_name = payload.get("display_name")
        if not isinstance(display_name, str) or not display_name.strip():
            raise ProviderBundleValidationError("display_name must be a non-empty string")

        version = payload.get("version")
        if not isinstance(version, str) or not version.strip():
            raise ProviderBundleValidationError("version must be a non-empty string")

        metadata = payload.get("metadata", {})
        if not isinstance(metadata, Mapping):
            raise ProviderBundleValidationError("metadata must be a mapping")

        capabilities = CapabilityDeclaration.from_dict(payload.get("capabilities", {}))
        if not capabilities.supported_models:
            raise ProviderBundleValidationError(
                "capabilities.supported_models must declare at least one model"
            )

        persona_compatibility = PersonaCompatibility.from_dict(
            payload.get("persona_compatibility", {})
        )
        governance_compatibility = GovernanceCompatibility.from_dict(
            payload.get("governance_compatibility", {})
        )
        adapter = AdapterReference.from_dict(payload.get("adapter", {}))

        return ProviderMetadata(
            schema_version=schema_version,
            provider_id=normalized_provider_id,
            display_name=display_name.strip(),
            version=version.strip(),
            capabilities=capabilities,
            metadata=dict(sorted((str(k), v) for k, v in metadata.items())),
            persona_compatibility=persona_compatibility,
            governance_compatibility=governance_compatibility,
            adapter=adapter,
        )


__all__ = [
    "AdapterReference",
    "CapabilityDeclaration",
    "GovernanceCompatibility",
    "PersonaCompatibility",
    "ProviderBundleValidationError",
    "ProviderMetadata",
]
