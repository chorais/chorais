from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from chord.errors import ChordIRError
from chord.ir.types import PersonaEffectiveIR, PersonaIR

from .common import _freeze_mapping, _registry_map, _stable_hash, _to_jsonable


def _models():
    from .. import orchestration_surface_compatibility as models

    return models


@dataclass(frozen=True, slots=True)
class PersonaCanonical:
    persona_id: str
    name: str
    version: str
    provider_ref: str
    tool_refs: tuple[str, ...] = ()
    memory_refs: tuple[str, ...] = ()
    metadata: Any = None
    fields: dict[str, Any] | None = None
    canonical_hash: str = ""

    def __post_init__(self) -> None:
        if not self.name:
            raise ValueError("name must be non-empty")
        if not self.version:
            raise ValueError("version must be non-empty")
        if not self.persona_id:
            raise ValueError("persona_id must be non-empty")
        if self.metadata is None:
            object.__setattr__(self, "metadata", _models().OrchestrationMetadata())
        object.__setattr__(self, "tool_refs", tuple(sorted(set(self.tool_refs))))
        object.__setattr__(self, "memory_refs", tuple(sorted(set(self.memory_refs))))
        object.__setattr__(self, "fields", _freeze_mapping(self.fields or {}))
        if not self.canonical_hash:
            payload = {
                "fields": dict(self.fields),
                "memory_refs": list(self.memory_refs),
                "metadata": self.metadata.to_dict(),
                "name": self.name,
                "persona_id": self.persona_id,
                "provider_ref": self.provider_ref,
                "tool_refs": list(self.tool_refs),
                "version": self.version,
            }
            object.__setattr__(self, "canonical_hash", _stable_hash(payload))

    def to_dict(self) -> dict[str, Any]:
        return {
            "canonical_hash": self.canonical_hash,
            "fields": dict(self.fields),
            "memory_refs": list(self.memory_refs),
            "metadata": self.metadata.to_dict(),
            "name": self.name,
            "persona_id": self.persona_id,
            "provider_ref": self.provider_ref,
            "tool_refs": list(self.tool_refs),
            "version": self.version,
        }


@dataclass(frozen=True, slots=True)
class PersonaCanonicalForm:
    canonical: PersonaCanonical
    metadata_canonical: Any
    form_hash: str = ""

    def __post_init__(self) -> None:
        if not self.form_hash:
            payload = {
                "canonical_hash": self.canonical.canonical_hash,
                "metadata_hash": self.metadata_canonical.metadata_hash,
                "persona_id": self.canonical.persona_id,
            }
            object.__setattr__(self, "form_hash", _stable_hash(payload))

    def to_dict(self) -> dict[str, Any]:
        return {
            "canonical": self.canonical.to_dict(),
            "form_hash": self.form_hash,
            "metadata_canonical": self.metadata_canonical.to_dict(),
        }


@dataclass(frozen=True, slots=True)
class PersonaRuntime:
    id: str
    provider_adapter: dict[str, Any] | None
    tool_adapters: tuple[dict[str, Any], ...]
    memory_adapters: tuple[dict[str, Any], ...]
    governance: dict[str, Any] | None
    schedule: dict[str, Any] | None
    context: dict[str, Any] | None
    expansions: dict[str, Any] | None
    state: dict[str, Any] | None = None
    deterministic_seed: str = ""
    canonical_hash: str = ""

    def __post_init__(self) -> None:
        object.__setattr__(self, "provider_adapter", _freeze_mapping(self.provider_adapter or {}))
        object.__setattr__(self, "tool_adapters", tuple(_freeze_mapping(adapter) for adapter in self.tool_adapters))
        object.__setattr__(self, "memory_adapters", tuple(_freeze_mapping(adapter) for adapter in self.memory_adapters))
        object.__setattr__(self, "governance", _freeze_mapping(self.governance or {}))
        object.__setattr__(self, "schedule", _freeze_mapping(self.schedule or {}))
        object.__setattr__(self, "context", _freeze_mapping(self.context or {}))
        object.__setattr__(self, "expansions", _freeze_mapping(self.expansions or {}))
        object.__setattr__(self, "state", _freeze_mapping(self.state or {}))

    def to_dict(self) -> dict[str, Any]:
        return {
            "canonical_hash": self.canonical_hash,
            "context": dict(self.context),
            "deterministic_seed": self.deterministic_seed,
            "expansions": dict(self.expansions),
            "governance": dict(self.governance),
            "id": self.id,
            "memory_adapters": [dict(item) for item in self.memory_adapters],
            "provider_adapter": dict(self.provider_adapter),
            "schedule": dict(self.schedule),
            "state": dict(self.state),
            "tool_adapters": [dict(item) for item in self.tool_adapters],
        }


@dataclass(frozen=True, slots=True)
class PersonaSemantics:
    canonical_form: PersonaCanonicalForm
    runtime: PersonaRuntime
    scena_stage: dict[str, Any] | None
    semantics_hash: str = ""

    def __post_init__(self) -> None:
        object.__setattr__(self, "scena_stage", _freeze_mapping(self.scena_stage or {}))
        if not self.semantics_hash:
            payload = {
                "form_hash": self.canonical_form.form_hash,
                "persona_id": self.canonical_form.canonical.persona_id,
            }
            object.__setattr__(self, "semantics_hash", _stable_hash(payload))

    def to_dict(self) -> dict[str, Any]:
        return {
            "canonical_form": self.canonical_form.to_dict(),
            "runtime": self.runtime.to_dict(),
            "scena_stage": _to_jsonable(self.scena_stage),
            "semantics_hash": self.semantics_hash,
        }


def build_persona_canonical(
    persona: PersonaIR | PersonaEffectiveIR,
    *,
    registries: dict[str, dict[str, Any]] | None = None,
    filename: str | None = None,
) -> PersonaCanonical:
    models = _models()
    fields = models._persona_fields(persona)
    metadata = models._extract_metadata(fields)
    provider_ref = models._extract_provider_ref(fields)
    if not provider_ref:
        raise ChordIRError("Persona provider binding is required", filename=filename)

    tool_refs = models._extract_tools(fields)
    memory_refs = models._extract_memory_scopes(fields)

    models._validate_registry_refs(
        provider_ref=provider_ref,
        tools=tool_refs,
        memory_scopes=memory_refs,
        metadata=metadata,
        registries=registries,
        filename=filename,
    )

    return PersonaCanonical(
        persona_id=f"{persona.name}@{persona.version}",
        name=persona.name,
        version=persona.version,
        provider_ref=provider_ref,
        tool_refs=tool_refs,
        memory_refs=memory_refs,
        metadata=metadata,
        fields=fields,
    )


def build_persona_runtime(
    canonical: PersonaCanonical,
    *,
    registries: dict[str, dict[str, Any]] | None = None,
) -> PersonaRuntime:
    provider_registry = _registry_map(registries, "provider")
    tool_registry = _registry_map(registries, "tool")
    memory_registry = _registry_map(registries, "memory")

    provider_adapter = provider_registry.get(canonical.provider_ref, {"ref": canonical.provider_ref})
    if isinstance(provider_adapter, dict):
        provider_adapter_mapping = {str(k): v for k, v in provider_adapter.items()}
    else:
        provider_adapter_mapping = {"ref": canonical.provider_ref, "adapter": provider_adapter}

    tool_adapters: list[dict[str, Any]] = []
    for tool_ref in canonical.tool_refs:
        adapter = tool_registry.get(tool_ref, {"ref": tool_ref})
        if isinstance(adapter, dict):
            tool_adapters.append({str(k): v for k, v in adapter.items()})
        else:
            tool_adapters.append({"ref": tool_ref, "adapter": adapter})

    memory_adapters: list[dict[str, Any]] = []
    for scope_ref in canonical.memory_refs:
        adapter = memory_registry.get(scope_ref, {"ref": scope_ref})
        if isinstance(adapter, dict):
            memory_adapters.append({str(k): v for k, v in adapter.items()})
        else:
            memory_adapters.append({"ref": scope_ref, "adapter": adapter})

    return PersonaRuntime(
        id=canonical.persona_id,
        provider_adapter=provider_adapter_mapping,
        tool_adapters=tuple(tool_adapters),
        memory_adapters=tuple(memory_adapters),
        governance=dict(canonical.metadata.governance),
        schedule=dict(canonical.metadata.schedule),
        context=dict(canonical.metadata.context),
        expansions=dict(canonical.metadata.expansions),
        state={},
        deterministic_seed=_models()._stable_seed(canonical.canonical_hash),
        canonical_hash=canonical.canonical_hash,
    )


def lower_persona_to_scena_stage(canonical: PersonaCanonical) -> dict[str, Any]:
    return {
        "config": {
            "context": dict(canonical.metadata.context),
            "expansions": dict(canonical.metadata.expansions),
            "governance": dict(canonical.metadata.governance),
            "memory": list(canonical.memory_refs),
            "provider": canonical.provider_ref,
            "tools": list(canonical.tool_refs),
        },
        "id": f"persona_{canonical.name}",
        "name": canonical.name,
        "type": "prompt",
    }
