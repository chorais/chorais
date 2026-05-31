from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Mapping

_SCHEMA_VERSION = "x10.persona.v1"


class PersonaBundleValidationError(ValueError):
    """Raised when persona bundle metadata is invalid."""


@dataclass(frozen=True)
class PersonaCapabilityDeclaration:
    decision_styles: tuple[str, ...] = field(default_factory=tuple)
    tool_affinities: tuple[str, ...] = field(default_factory=tuple)
    interaction_modes: tuple[str, ...] = field(default_factory=tuple)
    metadata: Mapping[str, Any] = field(default_factory=dict)

    @staticmethod
    def from_dict(payload: Mapping[str, Any]) -> "PersonaCapabilityDeclaration":
        if not isinstance(payload, Mapping):
            raise PersonaBundleValidationError("capabilities must be a mapping")

        def _tuple_field(name: str) -> tuple[str, ...]:
            raw = payload.get(name)
            if not isinstance(raw, (list, tuple)) or not raw:
                raise PersonaBundleValidationError(f"capabilities.{name} must be a non-empty list")
            normalized = []
            for item in raw:
                if not isinstance(item, str) or not item.strip():
                    raise PersonaBundleValidationError(
                        f"capabilities.{name} must contain non-empty strings"
                    )
                normalized.append(item.strip())
            return tuple(sorted(set(normalized)))

        metadata = payload.get("metadata", {})
        if not isinstance(metadata, Mapping):
            raise PersonaBundleValidationError("capabilities.metadata must be a mapping")

        return PersonaCapabilityDeclaration(
            decision_styles=_tuple_field("decision_styles"),
            tool_affinities=_tuple_field("tool_affinities"),
            interaction_modes=_tuple_field("interaction_modes"),
            metadata=dict(sorted((str(k), v) for k, v in metadata.items())),
        )


@dataclass(frozen=True)
class GovernanceCompatibility:
    supported_envelopes: tuple[str, ...]

    @staticmethod
    def from_dict(payload: Mapping[str, Any]) -> "GovernanceCompatibility":
        if not isinstance(payload, Mapping):
            raise PersonaBundleValidationError("governance_compatibility must be a mapping")
        envelopes = payload.get("supported_envelopes")
        if not isinstance(envelopes, (list, tuple)) or not envelopes:
            raise PersonaBundleValidationError(
                "governance_compatibility.supported_envelopes must be a non-empty list"
            )
        normalized = []
        for item in envelopes:
            if not isinstance(item, str) or not item.strip():
                raise PersonaBundleValidationError(
                    "governance_compatibility.supported_envelopes must contain non-empty strings"
                )
            normalized.append(item.strip())
        return GovernanceCompatibility(supported_envelopes=tuple(sorted(set(normalized))))


@dataclass(frozen=True)
class ProviderCompatibility:
    supported_providers: tuple[str, ...]

    @staticmethod
    def from_dict(payload: Mapping[str, Any]) -> "ProviderCompatibility":
        if not isinstance(payload, Mapping):
            raise PersonaBundleValidationError("provider_compatibility must be a mapping")
        providers = payload.get("supported_providers")
        if not isinstance(providers, (list, tuple)) or not providers:
            raise PersonaBundleValidationError(
                "provider_compatibility.supported_providers must be a non-empty list"
            )
        normalized = []
        for item in providers:
            if not isinstance(item, str) or not item.strip():
                raise PersonaBundleValidationError(
                    "provider_compatibility.supported_providers must contain non-empty strings"
                )
            normalized.append(item.strip())
        return ProviderCompatibility(supported_providers=tuple(sorted(set(normalized))))


@dataclass(frozen=True)
class AdapterReference:
    entrypoint: str
    metadata: Mapping[str, Any] = field(default_factory=dict)

    @staticmethod
    def from_dict(payload: Mapping[str, Any] | None) -> "AdapterReference | None":
        if payload is None:
            return None
        if not isinstance(payload, Mapping):
            raise PersonaBundleValidationError("adapter must be a mapping when provided")
        entrypoint = payload.get("entrypoint")
        if not isinstance(entrypoint, str) or ":" not in entrypoint:
            raise PersonaBundleValidationError("adapter.entrypoint must be a 'module:attribute' string")
        metadata = payload.get("metadata", {})
        if not isinstance(metadata, Mapping):
            raise PersonaBundleValidationError("adapter.metadata must be a mapping")
        return AdapterReference(
            entrypoint=entrypoint.strip(),
            metadata=dict(sorted((str(k), v) for k, v in metadata.items())),
        )


@dataclass(frozen=True)
class PersonaMetadata:
    schema_version: str
    persona_id: str
    description: str
    version: str
    metadata: Mapping[str, Any]
    capabilities: PersonaCapabilityDeclaration
    governance_compatibility: GovernanceCompatibility
    provider_compatibility: ProviderCompatibility
    adapter: AdapterReference | None = None

    @staticmethod
    def from_dict(payload: Mapping[str, Any]) -> "PersonaMetadata":
        if not isinstance(payload, Mapping):
            raise PersonaBundleValidationError("persona metadata must be a mapping")

        schema_version = payload.get("schema_version")
        if schema_version != _SCHEMA_VERSION:
            raise PersonaBundleValidationError(
                f"schema_version must be '{_SCHEMA_VERSION}'"
            )

        persona_id = payload.get("persona_id")
        if not isinstance(persona_id, str) or not persona_id.strip():
            raise PersonaBundleValidationError("persona_id must be a non-empty string")

        description = payload.get("description")
        if not isinstance(description, str) or not description.strip():
            raise PersonaBundleValidationError("description must be a non-empty string")

        version = payload.get("version")
        if not isinstance(version, str) or not version.strip():
            raise PersonaBundleValidationError("version must be a non-empty string")

        metadata = payload.get("metadata", {})
        if not isinstance(metadata, Mapping):
            raise PersonaBundleValidationError("metadata must be a mapping")

        capabilities = PersonaCapabilityDeclaration.from_dict(payload.get("capabilities", {}))
        governance_compatibility = GovernanceCompatibility.from_dict(
            payload.get("governance_compatibility", {})
        )
        provider_compatibility = ProviderCompatibility.from_dict(
            payload.get("provider_compatibility", {})
        )
        adapter = AdapterReference.from_dict(payload.get("adapter"))

        return PersonaMetadata(
            schema_version=schema_version,
            persona_id=persona_id.strip(),
            description=description.strip(),
            version=version.strip(),
            metadata=dict(sorted((str(k), v) for k, v in metadata.items())),
            capabilities=capabilities,
            governance_compatibility=governance_compatibility,
            provider_compatibility=provider_compatibility,
            adapter=adapter,
        )


__all__ = [
    "AdapterReference",
    "GovernanceCompatibility",
    "PersonaBundleValidationError",
    "PersonaCapabilityDeclaration",
    "PersonaMetadata",
    "ProviderCompatibility",
]
