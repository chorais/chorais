from __future__ import annotations

import hashlib
from dataclasses import dataclass, field
from typing import Any

from chord.errors import ChordIRError
from chord.ir.types import ClusterEffectiveIR, ClusterIR

from .persona import PersonaRuntime
from .common import _freeze_mapping, _stable_hash, _to_jsonable


def _models():
    from .. import orchestration_surface_compatibility as models

    return models


@dataclass(frozen=True, slots=True)
class ClusterCanonical:
    cluster_id: str
    name: str
    version: str
    persona_members: tuple[str, ...] = ()
    metadata: Any = None
    fields: dict[str, Any] | None = None
    canonical_hash: str = ""

    def __post_init__(self) -> None:
        if not self.cluster_id:
            raise ValueError("cluster_id must be non-empty")
        if self.metadata is None:
            object.__setattr__(self, "metadata", _models().OrchestrationMetadata())
        object.__setattr__(self, "persona_members", tuple(sorted(set(self.persona_members))))
        object.__setattr__(self, "fields", _freeze_mapping(self.fields or {}))
        if not self.canonical_hash:
            payload = {
                "cluster_id": self.cluster_id,
                "fields": dict(self.fields),
                "metadata": self.metadata.to_dict(),
                "name": self.name,
                "persona_members": list(self.persona_members),
                "version": self.version,
            }
            object.__setattr__(self, "canonical_hash", _stable_hash(payload))

    def to_dict(self) -> dict[str, Any]:
        return {
            "canonical_hash": self.canonical_hash,
            "cluster_id": self.cluster_id,
            "fields": dict(self.fields),
            "metadata": self.metadata.to_dict(),
            "name": self.name,
            "persona_members": list(self.persona_members),
            "version": self.version,
        }


@dataclass(frozen=True, slots=True)
class ClusterCanonicalForm:
    canonical: ClusterCanonical
    metadata_canonical: Any
    form_hash: str = ""

    def __post_init__(self) -> None:
        if not self.form_hash:
            payload = {
                "canonical_hash": self.canonical.canonical_hash,
                "cluster_id": self.canonical.cluster_id,
                "metadata_hash": self.metadata_canonical.metadata_hash,
            }
            object.__setattr__(self, "form_hash", _stable_hash(payload))

    def to_dict(self) -> dict[str, Any]:
        return {
            "canonical": self.canonical.to_dict(),
            "cluster_id": self.canonical.cluster_id,
            "form_hash": self.form_hash,
            "metadata_canonical": self.metadata_canonical.to_dict(),
        }


@dataclass(frozen=True, slots=True)
class ClusterRuntime:
    id: str
    personas: tuple[PersonaRuntime, ...]
    persona_order: tuple[str, ...]
    governance: dict[str, Any] | None
    schedule: dict[str, Any] | None
    context: dict[str, Any] | None
    expansions: dict[str, Any] | None
    state: dict[str, Any] | None = None
    deterministic_seed: str = ""
    canonical_hash: str = ""

    def __post_init__(self) -> None:
        object.__setattr__(self, "personas", tuple(self.personas))
        object.__setattr__(self, "persona_order", tuple(self.persona_order))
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
            "persona_order": list(self.persona_order),
            "personas": [item.to_dict() for item in self.personas],
            "schedule": dict(self.schedule),
            "state": dict(self.state),
        }


def build_cluster_canonical(
    cluster: ClusterIR | ClusterEffectiveIR,
    *,
    registries: dict[str, dict[str, Any]] | None = None,
    filename: str | None = None,
) -> ClusterCanonical:
    models = _models()
    fields = models._cluster_fields(cluster)
    metadata = models._extract_metadata(fields)
    persona_members = models._extract_persona_members(fields)

    models._validate_cluster_registry_refs(
        persona_members=persona_members,
        metadata=metadata,
        registries=registries,
        filename=filename,
    )

    return ClusterCanonical(
        cluster_id=f"{cluster.name}@{cluster.version}",
        name=cluster.name,
        version=cluster.version,
        persona_members=persona_members,
        metadata=metadata,
        fields=fields,
    )


def _resolve_cluster_persona_order(
    canonical: ClusterCanonical,
    persona_runtimes: dict[str, PersonaRuntime],
) -> tuple[str, ...]:
    persona_ids = tuple(sorted(canonical.persona_members))
    if not persona_ids:
        return ()

    schedule_order = canonical.metadata.schedule.get("order")
    if not isinstance(schedule_order, (list, tuple)):
        return persona_ids

    explicit = [item for item in schedule_order if isinstance(item, str) and item in persona_runtimes]
    remainder = [item for item in persona_ids if item not in explicit]
    return tuple(explicit + remainder)


def build_cluster_runtime(
    canonical: ClusterCanonical,
    *,
    persona_runtimes: dict[str, PersonaRuntime] | None = None,
) -> ClusterRuntime:
    persona_runtimes = persona_runtimes or {}
    for persona_id in canonical.persona_members:
        if persona_id not in persona_runtimes:
            raise ChordIRError(f"Cluster member '{persona_id}' is missing PersonaRuntime")

    ordered_ids = _resolve_cluster_persona_order(canonical, persona_runtimes)
    ordered_personas = tuple(persona_runtimes[persona_id] for persona_id in ordered_ids)

    return ClusterRuntime(
        id=canonical.cluster_id,
        personas=ordered_personas,
        persona_order=ordered_ids,
        governance=dict(canonical.metadata.governance),
        schedule=dict(canonical.metadata.schedule),
        context=dict(canonical.metadata.context),
        expansions=dict(canonical.metadata.expansions),
        state={},
        deterministic_seed=hashlib.sha256(f"cluster-seed:{canonical.canonical_hash}".encode("utf-8")).hexdigest(),
        canonical_hash=canonical.canonical_hash,
    )


def lower_cluster_to_scena_structure(canonical: ClusterCanonical) -> dict[str, Any]:
    ordered_members = list(canonical.persona_members)
    stages = [
        {
            "id": f"cluster_persona_{member.replace('@', '_').replace('.', '_')}",
            "name": member,
            "type": "prompt",
            "config": {
                "cluster_id": canonical.cluster_id,
                "governance": dict(canonical.metadata.governance),
                "schedule": dict(canonical.metadata.schedule),
            },
        }
        for member in ordered_members
    ]

    transitions: list[dict[str, str]] = []
    for index in range(len(stages) - 1):
        transitions.append({"from": stages[index]["id"], "to": stages[index + 1]["id"]})

    return {
        "cluster_id": canonical.cluster_id,
        "stages": stages,
        "transitions": transitions,
    }
