"""Structural scena-IR surface consumed by the persona engines.

RET-1 (AR-4 / Q3) rebind target: replaces the ``chord.pipeline_v2.types``
dependency with a lossless structural surface carrying exactly the
attributes the persona capability-resolution and semantic-enforcement
engines consume (``capability``, ``stages``, ``metadata.extra``,
``distributed``). Production callers pass ``None``; the surface is
constructed by persona test fixtures.
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True, slots=True)
class PersonaCapabilitySurface:
    capability_id: str
    provider_candidates: tuple[str, ...] = ()


@dataclass(frozen=True, slots=True)
class PersonaInvocationSurface:
    kind: str
    target: str
    source_order: int = 0


@dataclass(frozen=True, slots=True)
class PersonaStageSurface:
    id: str
    name: str
    source_order: int = 0
    invocations: tuple[PersonaInvocationSurface, ...] = ()


@dataclass(frozen=True, slots=True)
class PersonaDistributedSurface:
    partition_key: str
    lease_key: str
    commit_key: str
    reconcile_key: str
    replay_collector: str


@dataclass(frozen=True, slots=True)
class PersonaMetadataSurface:
    schema_version: str = "persona-ir-surface/1.0"
    extra: dict[str, object] = field(default_factory=dict)


@dataclass(frozen=True, slots=True)
class PersonaScenaIRSurface:
    """Structural view of a scena IR (base or effective projection)."""

    name: str
    version: str
    entry_stage_id: str | None = None
    run_target: str = ""
    stages: tuple[PersonaStageSurface, ...] = ()
    metadata: PersonaMetadataSurface = field(default_factory=PersonaMetadataSurface)
    capability: PersonaCapabilitySurface = field(default_factory=PersonaCapabilitySurface)
    distributed: PersonaDistributedSurface = field(default_factory=PersonaDistributedSurface)


__all__ = [
    "PersonaCapabilitySurface",
    "PersonaDistributedSurface",
    "PersonaInvocationSurface",
    "PersonaMetadataSurface",
    "PersonaScenaIRSurface",
    "PersonaStageSurface",
]