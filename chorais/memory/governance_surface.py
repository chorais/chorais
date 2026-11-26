"""
Governance surface realisation for Provider Memory (ECOS-E:12).

This module implements the **machine-readable metadata surfaces** through
which memory providers expose structured facts to *future* Host-owned
governance systems (ADR-0093).  It implements **no governance**:

* no trust assignment,
* no verification assignment,
* no maturity assignment,
* no compliance, certification or admission decisions,
* no condition adjudication.

Everything produced here is a **fact surface**: observations projected from
provider declarations for evaluation by a future GOV programme.  The module
is aligned with the normative stack:

* ADR-0093 — the Host owns authority; registry ownership is unchanged here.
* ADR-0110 — the Memory Boundary remains the ownership surface; this module
  never mutates providers, the boundary, or the registry.
* ADR-0114 — the capability model: ``capabilities()`` is the single source
  of truth for capability advertisement; registry projections are
  *derivative* and never an independent declaration source; derived
  properties (e.g. ``replay-survivable``) are never provider-advertised,
  and any such declaration is surfaced as a loud diagnostic rather than
  honoured; capability vocabulary is source-versioned; failure is loud.

Schemas (machine-readable, serialisable, recoverable)
-----------------------------------------------------

* :class:`CapabilityCondition` — an *expression-only* condition statement
  (E12-2).  Conditions carry no evaluation logic by design.
* :class:`CapabilityDescriptor` / :class:`CapabilityProjection` — the
  runtime projection of a provider's ``capabilities()`` mapping, classified
  against the ADR-0114 four-class taxonomy (E12-1).
* :class:`ContinuityDescriptor` / :class:`DurabilityDescriptor` — structured
  continuity and durability facts (E12-3, ADR-0114 Determination 6).
* :class:`ProviderDescriptor` — provider identity, kind, version,
  capabilities, conditions, configuration requirements and provenance
  (E12-4).
* :class:`GovernanceMetadata` — governance-facing facts about a provider
  and, optionally, boundary records (E12-5).  Facts, not verdicts.
* :class:`GovernanceSurface` — the inspection API over one provider
  descriptor plus optional governance metadata.
* :class:`GovernanceCatalogue` — a derivative snapshot catalogue supporting
  capability discovery, inspection and catalogue views (E12-6).
* :class:`MemoryRegistryProjection` — a **read-only** projection surface
  over :class:`~chorais.memory.registry.MemoryRegistry`.  It reads registry
  state and backend ``capabilities()`` and produces catalogue views only.
  It never writes, never registers, and is *not* a second registry
  authority (ADR-0093 registry ownership preserved).
"""

from __future__ import annotations

import enum
from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass, field, replace
from datetime import datetime, timezone
from typing import Any

from chorais.execution.registry_errors import MemoryRegistryError
from chorais.memory.boundary import (
    CanonicalMemoryRecord,
    MemoryBoundary,
    MemoryContinuityClass,
)
from chorais.memory.registry import MemoryCapabilities, MemoryRegistry

# ── Errors ───────────────────────────────────────────────────────────────────


class GovernanceSurfaceError(MemoryRegistryError):
    """
    Raised for governance-surface projection and inspection failures.

    Inherits from :class:`~chorais.execution.registry_errors.MemoryRegistryError`
    so the whole memory surface remains catchable with a single except clause.
    """


class CapabilityProjectionError(GovernanceSurfaceError):
    """Raised when a capability projection cannot be produced from a backend."""


# ── Capability conditions (E12-2) ────────────────────────────────────────────


class CapabilityConditionKind(str, enum.Enum):
    """
    The recognised condition kinds (ECOS-E:12 E12-2).

    Conditions are *expression-only*: they state circumstances under which a
    capability claim holds.  This module implements condition **expression**
    and explicitly does **not** implement condition **adjudication** — there
    is deliberately no evaluation, satisfaction or enforcement logic here.
    """

    CONFIGURATION = "configuration"
    DEPLOYMENT = "deployment"
    REACHABILITY = "reachability"
    DURABILITY = "durability"
    CONTINUITY = "continuity"


@dataclass(frozen=True)
class CapabilityCondition:
    """
    An expression-only capability condition (E12-2).

    A condition records *what the provider (or caller) declares* about the
    circumstances under which a capability holds.  The ``expression`` is an
    opaque string: it is carried, serialised and surfaced verbatim, and is
    never interpreted, evaluated or adjudicated by this module.

    Parameters
    ----------
    kind:
        The :class:`CapabilityConditionKind` of this condition.
    expression:
        The declared condition expression (opaque, non-empty).
    description:
        Optional human-readable context for the condition.
    """

    kind: CapabilityConditionKind
    expression: str
    description: str = ""

    def __post_init__(self) -> None:
        if not isinstance(self.kind, CapabilityConditionKind):
            raise CapabilityProjectionError(
                "CapabilityCondition.kind must be a CapabilityConditionKind"
            )
        if not str(self.expression).strip():
            raise CapabilityProjectionError(
                "CapabilityCondition.expression must be a non-empty expression string"
            )

    def to_dict(self) -> dict[str, Any]:
        """Serialise to a JSON-safe mapping."""
        return {
            "kind": self.kind.value,
            "expression": self.expression,
            "description": self.description,
        }

    @classmethod
    def from_dict(cls, payload: Mapping[str, Any]) -> CapabilityCondition:
        """Reconstruct from a mapping produced by :meth:`to_dict`."""
        return cls(
            kind=CapabilityConditionKind(str(payload["kind"])),
            expression=str(payload["expression"]),
            description=str(payload.get("description", "")),
        )


# ── Capability classes (E12-1; ADR-0114 taxonomy) ────────────────────────────


class CapabilityClass(str, enum.Enum):
    """
    The ADR-0114 four-class capability taxonomy plus an explicit
    ``UNCLASSIFIED`` state.

    * ``CONTRACT_CORE`` (Class A) — the mandatory protocol floor.
    * ``BEHAVIOURAL`` (Class B) — optional behavioural capabilities.
    * ``DECLARATIVE`` (Class C) — provider-declared facts.
    * ``DERIVED`` (Class D) — computed properties; **never** valid as
      provider-advertised capability keys (ADR-0114 Determination 6).
    * ``UNCLASSIFIED`` — a declared key outside the controlled vocabulary.
      Unclassified keys are surfaced loudly, never silently dropped
      (ECOS-E:9 INV-9-5 discipline).
    """

    CONTRACT_CORE = "contract-core"
    BEHAVIOURAL = "behavioural"
    DECLARATIVE = "declarative"
    DERIVED = "derived"
    UNCLASSIFIED = "unclassified"

    @property
    def letter(self) -> str | None:
        """The ADR-0114 class letter, or ``None`` for ``UNCLASSIFIED``."""
        return {
            CapabilityClass.CONTRACT_CORE: "A",
            CapabilityClass.BEHAVIOURAL: "B",
            CapabilityClass.DECLARATIVE: "C",
            CapabilityClass.DERIVED: "D",
            CapabilityClass.UNCLASSIFIED: None,
        }[self]


# Controlled vocabulary: capabilities() key → capability class.
#
# Class B — optional behavioural capabilities (ADR-0114 Determination 1).
_CLASS_B_KEYS: frozenset[str] = frozenset(
    {
        "supports_write",
        "supports_delete",
        "supports_archive",
        "supports_ttl",
        "supports_json_crud",
        "supports_filters",
        "supports_vector_search",
        "supports_embedding",
    }
)

# Class C — provider-declared facts (ADR-0114 Determination 1; E12-3).
_CLASS_C_KEYS: frozenset[str] = frozenset(
    {
        "continuity_class",
        "durability_conditions",
        "storage",
        "model_name",
        "max_top_k",
    }
)

# Class D keys — derived properties.  A provider declaring any of these is
# misadvertising per ADR-0114 Determination 6: derived properties are
# computed (identity carriage + boundary selection + provider durability),
# never provider-advertised.  The projection records the declaration and
# emits a loud violation diagnostic; it never honours the claim.
_DERIVED_DECLARATION_KEYS: frozenset[str] = frozenset(
    {
        "replay_survivable",
        "supports_replay_survivable",
    }
)

# The MemoryBackend protocol floor (Class A) method names.
_PROTOCOL_FLOOR_METHODS: tuple[str, ...] = (
    "embed",
    "retrieve",
    "score",
    "write",
    "capabilities",
)

_CAPABILITIES_SOURCE = "capabilities() projection"
_REGISTRY_METADATA_SOURCE = "registry metadata projection"
_PROJECTION_VERSION = "1"


def _utc_now() -> datetime:
    return datetime.now(timezone.utc)


# ── Capability descriptor + projection (E12-1) ───────────────────────────────


@dataclass(frozen=True)
class CapabilityDescriptor:
    """
    One projected capability declaration.

    Parameters
    ----------
    name:
        The capability key exactly as declared by the provider.
    capability_class:
        The :class:`CapabilityClass` assigned from the controlled vocabulary.
    version:
        Source-version stamp of the declaration vocabulary (ADR-0114
        Determination 7 — source-versioned capabilities).
    declared_value:
        The declared value verbatim; never interpreted or normalised.
    conditions:
        Condition expressions attached to this declaration (may be empty).
    source:
        Projection provenance — ``"capabilities() projection"`` when
        projected from the provider's own declaration, or
        ``"registry metadata projection"`` when derived from registry
        metadata (derivative only).
    """

    name: str
    capability_class: CapabilityClass
    version: str = _PROJECTION_VERSION
    declared_value: Any = None
    conditions: tuple[CapabilityCondition, ...] = ()
    source: str = _CAPABILITIES_SOURCE

    def __post_init__(self) -> None:
        if not isinstance(self.capability_class, CapabilityClass):
            raise CapabilityProjectionError(
                "CapabilityDescriptor.capability_class must be a CapabilityClass"
            )
        if not str(self.name).strip():
            raise CapabilityProjectionError("CapabilityDescriptor.name must be non-empty")

    def to_dict(self) -> dict[str, Any]:
        """Serialise to a JSON-safe mapping."""
        return {
            "name": self.name,
            "capability_class": self.capability_class.value,
            "class_letter": self.capability_class.letter,
            "version": self.version,
            "declared_value": self.declared_value,
            "conditions": [c.to_dict() for c in self.conditions],
            "source": self.source,
        }

    @classmethod
    def from_dict(cls, payload: Mapping[str, Any]) -> CapabilityDescriptor:
        """Reconstruct from a mapping produced by :meth:`to_dict`."""
        return cls(
            name=str(payload["name"]),
            capability_class=CapabilityClass(str(payload["capability_class"])),
            version=str(payload.get("version", _PROJECTION_VERSION)),
            declared_value=payload.get("declared_value"),
            conditions=tuple(
                CapabilityCondition.from_dict(c) for c in payload.get("conditions", ())
            ),
            source=str(payload.get("source", _CAPABILITIES_SOURCE)),
        )


@dataclass(frozen=True)
class CapabilityProjection:
    """
    The structured projection of one provider's capability declarations.

    Produced exclusively from ``backend.capabilities()`` — the single source
    of truth (ADR-0114 Determination 2).  This object is a *derivative
    structured view*; it is never an independent declaration source.

    Attributes
    ----------
    provider_id:
        The provider identifier this projection belongs to.
    descriptors:
        One :class:`CapabilityDescriptor` per declared key, in sorted key
        order.
    unclassified_keys:
        Declared keys outside the controlled vocabulary.  Surfaced loudly;
        never dropped.
    diagnostics:
        Loud projection diagnostics (derived-property declarations,
        unclassified keys).  Diagnostics are facts about the projection,
        not governance verdicts.
    projected_at:
        UTC timestamp of the projection.
    protocol_floor:
        Class A facts — which of the five ``MemoryBackend`` protocol methods
        are present on the backend, computed structurally via ``hasattr``.
    """

    provider_id: str
    descriptors: tuple[CapabilityDescriptor, ...] = ()
    unclassified_keys: tuple[str, ...] = ()
    diagnostics: tuple[dict[str, Any], ...] = ()
    projected_at: datetime = field(default_factory=_utc_now)
    protocol_floor: Mapping[str, bool] = field(default_factory=dict)

    def __post_init__(self) -> None:
        object.__setattr__(self, "protocol_floor", dict(self.protocol_floor))

    def to_dict(self) -> dict[str, Any]:
        """Serialise to a JSON-safe mapping."""
        return {
            "provider_id": self.provider_id,
            "descriptors": [d.to_dict() for d in self.descriptors],
            "unclassified_keys": list(self.unclassified_keys),
            "diagnostics": [dict(d) for d in self.diagnostics],
            "projected_at": self.projected_at.isoformat(),
            "protocol_floor": dict(self.protocol_floor),
            "source_of_truth": "capabilities()",
            "derivative": True,
        }

    @classmethod
    def from_dict(cls, payload: Mapping[str, Any]) -> CapabilityProjection:
        """Reconstruct from a mapping produced by :meth:`to_dict`."""
        return cls(
            provider_id=str(payload["provider_id"]),
            descriptors=tuple(
                CapabilityDescriptor.from_dict(d) for d in payload.get("descriptors", ())
            ),
            unclassified_keys=tuple(payload.get("unclassified_keys", ())),
            diagnostics=tuple(dict(d) for d in payload.get("diagnostics", ())),
            projected_at=datetime.fromisoformat(str(payload["projected_at"])),
            protocol_floor=dict(payload.get("protocol_floor", {})),
        )


def _classify_key(name: str) -> CapabilityClass:
    if name in _DERIVED_DECLARATION_KEYS:
        return CapabilityClass.DERIVED
    if name in _CLASS_B_KEYS:
        return CapabilityClass.BEHAVIOURAL
    if name in _CLASS_C_KEYS:
        return CapabilityClass.DECLARATIVE
    return CapabilityClass.UNCLASSIFIED


def project_capabilities(
    backend: Any,
    *,
    provider_id: str,
    projected_at: datetime | None = None,
) -> CapabilityProjection:
    """
    Project the capability declarations of *backend* into structured metadata.

    Reads **only** ``backend.capabilities()`` — the single source of truth
    for capability advertisement (ADR-0114 Determination 2).  The backend is
    never mutated.  Unknown keys are surfaced as ``UNCLASSIFIED`` rather than
    dropped (loud visibility, ECOS-E:9 INV-9-5).  Declared derived-property
    keys (``replay_survivable`` / ``supports_replay_survivable``) are
    recorded and flagged as loud violations of ADR-0114 Determination 6 —
    they are never honoured as capability claims.

    Parameters
    ----------
    backend:
        Any object exposing a context-free ``capabilities()`` mapping
        (e.g. a :class:`~chorais.memory.backend.MemoryBackend`).
    provider_id:
        Identifier stamped onto the projection.
    projected_at:
        Optional UTC timestamp; defaults to the current UTC time.

    Returns
    -------
    CapabilityProjection

    Raises
    ------
    CapabilityProjectionError
        If the backend does not expose ``capabilities()`` or it does not
        return a mapping.
    """
    if not hasattr(backend, "capabilities"):
        raise CapabilityProjectionError(
            f"{type(backend).__name__!r} does not expose capabilities(); "
            "cannot project capability declarations"
        )
    declared = backend.capabilities()
    if not isinstance(declared, Mapping):
        raise CapabilityProjectionError(
            f"{type(backend).__name__}.capabilities() must return a mapping; "
            f"got {type(declared).__name__!r}"
        )

    descriptors: list[CapabilityDescriptor] = []
    unclassified: list[str] = []
    diagnostics: list[dict[str, Any]] = []

    for key in sorted(declared):
        value = declared[key]
        capability_class = _classify_key(key)
        if capability_class is CapabilityClass.DERIVED:
            diagnostics.append(
                {
                    "code": "E12-CP-001",
                    "severity": "violation",
                    "message": (
                        f"provider '{provider_id}' declares derived property "
                        f"'{key}'; derived properties are never provider-advertised "
                        "(ADR-0114 Determination 6)"
                    ),
                    "details": {"key": key, "declared_value": value},
                }
            )
        elif capability_class is CapabilityClass.UNCLASSIFIED:
            unclassified.append(key)
            diagnostics.append(
                {
                    "code": "E12-CP-002",
                    "severity": "warning",
                    "message": (
                        f"provider '{provider_id}' declares unclassified "
                        f"capability key '{key}'; surfaced for controlled-vocabulary "
                        "review (loud, not dropped)"
                    ),
                    "details": {"key": key, "declared_value": value},
                }
            )
        descriptors.append(
            CapabilityDescriptor(
                name=key,
                capability_class=capability_class,
                declared_value=value,
            )
        )

    protocol_floor = {
        method: hasattr(backend, method) for method in _PROTOCOL_FLOOR_METHODS
    }

    return CapabilityProjection(
        provider_id=provider_id,
        descriptors=tuple(descriptors),
        unclassified_keys=tuple(unclassified),
        diagnostics=tuple(diagnostics),
        projected_at=projected_at if projected_at is not None else _utc_now(),
        protocol_floor=protocol_floor,
    )


# ── Continuity + durability descriptors (E12-3; ADR-0114 Determination 6) ────


@dataclass(frozen=True)
class ContinuityDescriptor:
    """
    Structured continuity facts for a provider (E12-3).

    Built from the provider's declared ``continuity_class`` (Class C fact).
    Replay-survivability is a **derived** property (identity carriage +
    boundary selection + provider durability) and is never a declared
    continuity class — a provider declaring ``replay-survivable`` produces a
    loud diagnostic, not an accepted claim.

    Attributes
    ----------
    continuity_class:
        The parsed :class:`MemoryContinuityClass`, or ``None`` when the
        declared value is outside the ADR-0113 continuity vocabulary.
    declared_value:
        The raw declared value verbatim.
    replay_related:
        ``True`` — continuity facts bear on replay-survivability
        derivations as *inputs*; they are never the derivation itself.
    notes:
        Provider-declared continuation notes (e.g. ``continuity_evidence``).
    diagnostics:
        Loud diagnostics for declarations outside the controlled vocabulary.
    """

    continuity_class: MemoryContinuityClass | None
    declared_value: Any
    replay_related: bool = True
    notes: str = ""
    diagnostics: tuple[dict[str, Any], ...] = ()

    def to_dict(self) -> dict[str, Any]:
        """Serialise to a JSON-safe mapping."""
        return {
            "continuity_class": (
                self.continuity_class.value if self.continuity_class is not None else None
            ),
            "declared_value": self.declared_value,
            "replay_related": self.replay_related,
            "notes": self.notes,
            "diagnostics": [dict(d) for d in self.diagnostics],
        }

    @classmethod
    def from_dict(cls, payload: Mapping[str, Any]) -> ContinuityDescriptor:
        """Reconstruct from a mapping produced by :meth:`to_dict`."""
        raw_class = payload.get("continuity_class")
        return cls(
            continuity_class=(
                MemoryContinuityClass(str(raw_class)) if raw_class is not None else None
            ),
            declared_value=payload.get("declared_value"),
            replay_related=bool(payload.get("replay_related", True)),
            notes=str(payload.get("notes", "")),
            diagnostics=tuple(dict(d) for d in payload.get("diagnostics", ())),
        )


@dataclass(frozen=True)
class DurabilityDescriptor:
    """
    Structured durability facts for a provider (E12-3).

    Built from the provider's declared ``durability_conditions`` (Class C
    fact).  Conditions are carried verbatim as expression strings; they are
    never evaluated or adjudicated here.

    Attributes
    ----------
    conditions:
        The declared durability condition expressions.
    scope:
        The declaration scope — provider-declared facts.
    """

    conditions: tuple[str, ...] = ()
    scope: str = "provider-declared"

    def to_dict(self) -> dict[str, Any]:
        """Serialise to a JSON-safe mapping."""
        return {"conditions": list(self.conditions), "scope": self.scope}

    @classmethod
    def from_dict(cls, payload: Mapping[str, Any]) -> DurabilityDescriptor:
        """Reconstruct from a mapping produced by :meth:`to_dict`."""
        return cls(
            conditions=tuple(str(c) for c in payload.get("conditions", ())),
            scope=str(payload.get("scope", "provider-declared")),
        )


def _as_condition_strings(value: Any) -> tuple[str, ...]:
    if isinstance(value, str):
        return (value,) if value.strip() else ()
    if isinstance(value, Sequence):
        return tuple(str(item) for item in value if str(item).strip())
    return (str(value),) if str(value).strip() else ()


def _build_continuity_descriptor(
    declared: Mapping[str, Any],
    *,
    provider_id: str,
) -> ContinuityDescriptor | None:
    if "continuity_class" not in declared:
        return None
    raw = declared["continuity_class"]
    diagnostics: list[dict[str, Any]] = []
    parsed: MemoryContinuityClass | None
    try:
        parsed = MemoryContinuityClass(str(raw))
    except ValueError:
        parsed = None
        if str(raw).strip().lower() == "replay-survivable":
            diagnostics.append(
                {
                    "code": "E12-CT-002",
                    "severity": "violation",
                    "message": (
                        f"provider '{provider_id}' declares continuity class "
                        f"'{raw}'; replay-survivability is a derived property and "
                        "never a declared continuity class (ADR-0114 Determination 6)"
                    ),
                    "details": {"declared_value": raw},
                }
            )
        else:
            diagnostics.append(
                {
                    "code": "E12-CT-001",
                    "severity": "warning",
                    "message": (
                        f"provider '{provider_id}' declares continuity class "
                        f"'{raw}' outside the ADR-0113 continuity vocabulary; "
                        "surfaced for review (loud, not dropped)"
                    ),
                    "details": {"declared_value": raw},
                }
            )
    notes = str(declared.get("continuity_evidence", ""))
    return ContinuityDescriptor(
        continuity_class=parsed,
        declared_value=raw,
        replay_related=True,
        notes=notes,
        diagnostics=tuple(diagnostics),
    )


def _build_durability_descriptor(
    declared: Mapping[str, Any],
) -> DurabilityDescriptor | None:
    if "durability_conditions" not in declared:
        return None
    return DurabilityDescriptor(
        conditions=_as_condition_strings(declared["durability_conditions"]),
        scope="provider-declared",
    )


# ── Provider descriptor (E12-4) ──────────────────────────────────────────────


@dataclass(frozen=True)
class ProviderProvenance:
    """
    Provenance facts for a provider descriptor (E12-4).

    Attributes
    ----------
    origin:
        Where the descriptor was produced (e.g. ``"runtime projection"``).
    declared_at:
        Optional UTC timestamp of the underlying declaration.
    projection_version:
        Version stamp of the projection schema itself.
    """

    origin: str = "runtime projection"
    declared_at: datetime | None = None
    projection_version: str = _PROJECTION_VERSION

    def to_dict(self) -> dict[str, Any]:
        """Serialise to a JSON-safe mapping."""
        return {
            "origin": self.origin,
            "declared_at": (
                self.declared_at.isoformat() if self.declared_at is not None else None
            ),
            "projection_version": self.projection_version,
        }

    @classmethod
    def from_dict(cls, payload: Mapping[str, Any]) -> ProviderProvenance:
        """Reconstruct from a mapping produced by :meth:`to_dict`."""
        raw_declared = payload.get("declared_at")
        return cls(
            origin=str(payload.get("origin", "runtime projection")),
            declared_at=(
                datetime.fromisoformat(str(raw_declared)) if raw_declared is not None else None
            ),
            projection_version=str(payload.get("projection_version", _PROJECTION_VERSION)),
        )


@dataclass(frozen=True)
class ProviderDescriptor:
    """
    Machine-readable metadata describing one memory provider (E12-4).

    Attributes
    ----------
    provider_id:
        Provider identity (registry name or explicit projection id).
    provider_kind:
        Provider kind (e.g. ``"durable"``, ``"ephemeral"``, ``"vector"``).
    provider_version:
        Provider version stamp.
    capabilities:
        The :class:`CapabilityProjection` for this provider.
    continuity:
        Optional :class:`ContinuityDescriptor` built from declared facts.
    durability:
        Optional :class:`DurabilityDescriptor` built from declared facts.
    configuration_requirements:
        Declared configuration requirement names (keys only, never values).
    conditions:
        Condition expressions attached to this provider (E12-2).
    provenance:
        :class:`ProviderProvenance` facts.
    """

    provider_id: str
    provider_kind: str
    provider_version: str
    capabilities: CapabilityProjection
    continuity: ContinuityDescriptor | None = None
    durability: DurabilityDescriptor | None = None
    configuration_requirements: tuple[str, ...] = ()
    conditions: tuple[CapabilityCondition, ...] = ()
    provenance: ProviderProvenance = field(default_factory=ProviderProvenance)

    def to_dict(self) -> dict[str, Any]:
        """Serialise to a JSON-safe mapping."""
        return {
            "provider_id": self.provider_id,
            "provider_kind": self.provider_kind,
            "provider_version": self.provider_version,
            "capabilities": self.capabilities.to_dict(),
            "continuity": (
                self.continuity.to_dict() if self.continuity is not None else None
            ),
            "durability": (
                self.durability.to_dict() if self.durability is not None else None
            ),
            "configuration_requirements": list(self.configuration_requirements),
            "conditions": [c.to_dict() for c in self.conditions],
            "provenance": self.provenance.to_dict(),
        }

    @classmethod
    def from_dict(cls, payload: Mapping[str, Any]) -> ProviderDescriptor:
        """Reconstruct from a mapping produced by :meth:`to_dict`."""
        continuity_raw = payload.get("continuity")
        durability_raw = payload.get("durability")
        return cls(
            provider_id=str(payload["provider_id"]),
            provider_kind=str(payload["provider_kind"]),
            provider_version=str(payload["provider_version"]),
            capabilities=CapabilityProjection.from_dict(payload["capabilities"]),
            continuity=(
                ContinuityDescriptor.from_dict(continuity_raw)
                if continuity_raw is not None
                else None
            ),
            durability=(
                DurabilityDescriptor.from_dict(durability_raw)
                if durability_raw is not None
                else None
            ),
            configuration_requirements=tuple(
                str(k) for k in payload.get("configuration_requirements", ())
            ),
            conditions=tuple(
                CapabilityCondition.from_dict(c) for c in payload.get("conditions", ())
            ),
            provenance=ProviderProvenance.from_dict(payload.get("provenance", {})),
        )


def describe_provider(
    backend: Any,
    *,
    provider_id: str,
    provider_kind: str,
    provider_version: str,
    configuration_requirements: Sequence[str] = (),
    conditions: Sequence[CapabilityCondition] = (),
    provenance: ProviderProvenance | None = None,
    projected_at: datetime | None = None,
) -> ProviderDescriptor:
    """
    Produce a full :class:`ProviderDescriptor` for *backend* (E12-4).

    Reads only the backend's context-free ``capabilities()`` mapping; the
    backend is never mutated.  Continuity and durability descriptors are
    built from declared Class C facts; durability condition expressions are
    additionally surfaced as :class:`CapabilityCondition` instances with
    kind ``DURABILITY`` (expression-only — no adjudication).

    Parameters
    ----------
    backend:
        Object exposing ``capabilities()`` (e.g. a ``MemoryBackend``).
    provider_id:
        Provider identity.
    provider_kind:
        Provider kind label (registry kind or caller-supplied).
    provider_version:
        Provider version stamp.
    configuration_requirements:
        Declared configuration requirement *names* (keys only).
    conditions:
        Additional caller-declared conditions to surface.
    provenance:
        Optional provenance facts; defaults to a runtime-projection stamp.
    projected_at:
        Optional UTC timestamp for the capability projection.

    Returns
    -------
    ProviderDescriptor
    """
    projection = project_capabilities(
        backend, provider_id=provider_id, projected_at=projected_at
    )
    continuity = _build_continuity_descriptor(
        {d.name: d.declared_value for d in projection.descriptors},
        provider_id=provider_id,
    )
    durability = _build_durability_descriptor(
        {d.name: d.declared_value for d in projection.descriptors}
    )
    durability_conditions = tuple(
        CapabilityCondition(
            kind=CapabilityConditionKind.DURABILITY,
            expression=expression,
            description="provider-declared durability condition",
        )
        for expression in (durability.conditions if durability is not None else ())
    )
    return ProviderDescriptor(
        provider_id=provider_id,
        provider_kind=provider_kind,
        provider_version=provider_version,
        capabilities=projection,
        continuity=continuity,
        durability=durability,
        configuration_requirements=tuple(str(k) for k in configuration_requirements),
        conditions=tuple(conditions) + durability_conditions,
        provenance=provenance if provenance is not None else ProviderProvenance(),
    )


# ── Governance metadata (E12-5) ──────────────────────────────────────────────


@dataclass(frozen=True)
class GovernanceMetadata:
    """
    Governance-facing facts about a provider — facts, not verdicts (E12-5).

    Combines provider capability facts, condition facts, continuity facts
    and (optionally) boundary record facts into one structured, serialisable
    metadata object suitable for consumption by a future Host-owned GOV
    programme.  This surface performs **no** trust, verification, maturity,
    compliance, certification or admission determination.
    """

    subject_provider_id: str
    capability_facts: tuple[dict[str, Any], ...] = ()
    condition_facts: tuple[dict[str, Any], ...] = ()
    continuity_facts: dict[str, Any] | None = None
    record_facts: dict[str, Any] | None = None
    produced_at: datetime = field(default_factory=_utc_now)
    note: str = (
        "Governance-facing facts only: observations for future governance "
        "evaluation. This surface performs no adjudication of any kind."
    )

    def to_dict(self) -> dict[str, Any]:
        """Serialise to a JSON-safe mapping."""
        return {
            "subject_provider_id": self.subject_provider_id,
            "capability_facts": [dict(f) for f in self.capability_facts],
            "condition_facts": [dict(f) for f in self.condition_facts],
            "continuity_facts": (
                dict(self.continuity_facts) if self.continuity_facts is not None else None
            ),
            "record_facts": (
                dict(self.record_facts) if self.record_facts is not None else None
            ),
            "produced_at": self.produced_at.isoformat(),
            "note": self.note,
            "fact_class": "facts-not-verdicts",
        }

    @classmethod
    def from_dict(cls, payload: Mapping[str, Any]) -> GovernanceMetadata:
        """Reconstruct from a mapping produced by :meth:`to_dict`."""
        return cls(
            subject_provider_id=str(payload["subject_provider_id"]),
            capability_facts=tuple(dict(f) for f in payload.get("capability_facts", ())),
            condition_facts=tuple(dict(f) for f in payload.get("condition_facts", ())),
            continuity_facts=(
                dict(payload["continuity_facts"])
                if payload.get("continuity_facts") is not None
                else None
            ),
            record_facts=(
                dict(payload["record_facts"])
                if payload.get("record_facts") is not None
                else None
            ),
            produced_at=datetime.fromisoformat(str(payload["produced_at"])),
            note=str(
                payload.get(
                    "note",
                    (
                        "Governance-facing facts only: observations for future "
                        "governance evaluation. This surface performs no "
                        "adjudication of any kind."
                    ),
                )
            ),
        )


def build_governance_metadata(
    descriptor: ProviderDescriptor,
    *,
    boundary: MemoryBoundary | None = None,
    records: Iterable[CanonicalMemoryRecord] | None = None,
    produced_at: datetime | None = None,
) -> GovernanceMetadata:
    """
    Build :class:`GovernanceMetadata` from a provider descriptor (E12-5).

    Capability and condition facts are projected from *descriptor*.
    When *boundary* and *records* are supplied, boundary record facts are
    included via
    :meth:`MemoryBoundary.governance_facts`
    (identity, lifecycle, replay-input and persistence observations).

    Parameters
    ----------
    descriptor:
        The provider descriptor to summarise.
    boundary:
        Optional :class:`~chorais.memory.boundary.MemoryBoundary` used to
        produce record facts.
    records:
        Optional canonical records for record facts (requires *boundary*).
    produced_at:
        Optional UTC timestamp; defaults to the current UTC time.

    Returns
    -------
    GovernanceMetadata
    """
    if records is not None and boundary is None:
        raise GovernanceSurfaceError(
            "record facts require a MemoryBoundary; supply boundary= with records="
        )
    record_facts: dict[str, Any] | None = None
    if boundary is not None and records is not None:
        record_facts = boundary.governance_facts(list(records))
    continuity_facts: dict[str, Any] | None = (
        descriptor.continuity.to_dict() if descriptor.continuity is not None else None
    )
    return GovernanceMetadata(
        subject_provider_id=descriptor.provider_id,
        capability_facts=tuple(d.to_dict() for d in descriptor.capabilities.descriptors),
        condition_facts=tuple(c.to_dict() for c in descriptor.conditions),
        continuity_facts=continuity_facts,
        record_facts=record_facts,
        produced_at=produced_at if produced_at is not None else _utc_now(),
    )


# ── Governance surface + catalogue (E12-5 / E12-6) ───────────────────────────


@dataclass(frozen=True)
class GovernanceSurface:
    """
    The inspection API over one provider's governance-facing surface.

    Combines a :class:`ProviderDescriptor` with optional
    :class:`GovernanceMetadata`.  :meth:`inspect` produces a deterministic
    machine-readable inspection view (E12-5 inspection API).
    """

    descriptor: ProviderDescriptor
    metadata: GovernanceMetadata | None = None

    def inspect(self) -> dict[str, Any]:
        """Return a deterministic inspection view of this surface."""
        descriptor = self.descriptor
        class_counts: dict[str, int] = {}
        for item in descriptor.capabilities.descriptors:
            key = item.capability_class.value
            class_counts[key] = class_counts.get(key, 0) + 1
        return {
            "provider_id": descriptor.provider_id,
            "provider_kind": descriptor.provider_kind,
            "provider_version": descriptor.provider_version,
            "capability_classes": dict(sorted(class_counts.items())),
            "unclassified_keys": list(descriptor.capabilities.unclassified_keys),
            "diagnostics": [dict(d) for d in descriptor.capabilities.diagnostics],
            "protocol_floor": dict(sorted(descriptor.capabilities.protocol_floor.items())),
            "continuity_declared": descriptor.continuity is not None,
            "durability_declared": descriptor.durability is not None,
            "configuration_requirements": list(descriptor.configuration_requirements),
            "condition_count": len(descriptor.conditions),
            "provenance": descriptor.provenance.to_dict(),
            "governance_metadata_present": self.metadata is not None,
            "surface_kind": "governance-facing facts surface",
        }

    def to_dict(self) -> dict[str, Any]:
        """Serialise to a JSON-safe mapping."""
        return {
            "descriptor": self.descriptor.to_dict(),
            "metadata": self.metadata.to_dict() if self.metadata is not None else None,
        }

    @classmethod
    def from_dict(cls, payload: Mapping[str, Any]) -> GovernanceSurface:
        """Reconstruct from a mapping produced by :meth:`to_dict`."""
        metadata_raw = payload.get("metadata")
        return cls(
            descriptor=ProviderDescriptor.from_dict(payload["descriptor"]),
            metadata=(
                GovernanceMetadata.from_dict(metadata_raw) if metadata_raw is not None else None
            ),
        )


@dataclass(frozen=True)
class GovernanceCatalogue:
    """
    A derivative snapshot catalogue of provider descriptors (E12-6).

    Supports capability discovery, inspection and catalogue views over a
    **snapshot** of :class:`ProviderDescriptor` objects.  The catalogue is a
    derivative structured view only: it stores no independent declarations
    and is not a second registry authority (ADR-0093).
    """

    descriptors: tuple[ProviderDescriptor, ...] = ()
    projected_at: datetime = field(default_factory=_utc_now)

    def catalogue(self) -> tuple[dict[str, Any], ...]:
        """Return deterministic catalogue views, sorted by provider id."""
        views: list[dict[str, Any]] = []
        for descriptor in sorted(self.descriptors, key=lambda d: d.provider_id):
            class_counts: dict[str, int] = {}
            for item in descriptor.capabilities.descriptors:
                key = item.capability_class.value
                class_counts[key] = class_counts.get(key, 0) + 1
            views.append(
                {
                    "provider_id": descriptor.provider_id,
                    "provider_kind": descriptor.provider_kind,
                    "provider_version": descriptor.provider_version,
                    "capability_classes": dict(sorted(class_counts.items())),
                    "continuity_declared": descriptor.continuity is not None,
                    "durability_declared": descriptor.durability is not None,
                }
            )
        return tuple(views)

    def find_by_capability(self, name: str) -> tuple[str, ...]:
        """
        Return provider ids whose projected declarations include *name*.

        Discovery is over the snapshot's projected declarations only.
        """
        wanted = str(name).strip()
        return tuple(
            descriptor.provider_id
            for descriptor in sorted(self.descriptors, key=lambda d: d.provider_id)
            if any(item.name == wanted for item in descriptor.capabilities.descriptors)
        )

    def inspect(self, provider_id: str) -> GovernanceSurface:
        """
        Return the :class:`GovernanceSurface` for *provider_id*.

        Raises
        ------
        GovernanceSurfaceError
            If no descriptor with *provider_id* exists in the snapshot.
        """
        for descriptor in self.descriptors:
            if descriptor.provider_id == provider_id:
                return GovernanceSurface(descriptor=descriptor)
        raise GovernanceSurfaceError(
            f"provider '{provider_id}' is not present in this governance catalogue snapshot"
        )

    def to_dict(self) -> dict[str, Any]:
        """Serialise to a JSON-safe mapping."""
        return {
            "descriptors": [d.to_dict() for d in self.descriptors],
            "projected_at": self.projected_at.isoformat(),
            "derivative": True,
        }

    @classmethod
    def from_dict(cls, payload: Mapping[str, Any]) -> GovernanceCatalogue:
        """Reconstruct from a mapping produced by :meth:`to_dict`."""
        return cls(
            descriptors=tuple(
                ProviderDescriptor.from_dict(d) for d in payload.get("descriptors", ())
            ),
            projected_at=datetime.fromisoformat(str(payload["projected_at"])),
        )


# ── Registry projection (E12-6; ADR-0093 compliant) ──────────────────────────


def _descriptor_from_registry_metadata(
    *,
    provider_id: str,
    provider_kind: str,
    provider_version: str,
    capabilities: MemoryCapabilities,
) -> ProviderDescriptor:
    """
    Build a descriptor purely from registry capability metadata.

    Used when a registered adapter does not expose ``capabilities()``.  The
    resulting descriptors carry source ``"registry metadata projection"`` —
    they are derivative views of registry state, never independent
    declarations.
    """
    metadata = dict(capabilities.metadata) if isinstance(capabilities.metadata, dict) else {}
    descriptors: list[CapabilityDescriptor] = []
    for flag_name, flag_value in (
        ("supports_embedding", capabilities.supports_embedding),
        ("supports_persistence", capabilities.supports_persistence),
        ("supports_retrieval", capabilities.supports_retrieval),
    ):
        descriptors.append(
            CapabilityDescriptor(
                name=flag_name,
                capability_class=CapabilityClass.BEHAVIOURAL,
                declared_value=bool(flag_value),
                source=_REGISTRY_METADATA_SOURCE,
            )
        )
    backend_kind = metadata.get("backend_kind")
    if isinstance(backend_kind, str) and backend_kind.strip():
        descriptors.append(
            CapabilityDescriptor(
                name="backend_kind",
                capability_class=CapabilityClass.DECLARATIVE,
                declared_value=backend_kind,
                source=_REGISTRY_METADATA_SOURCE,
            )
        )
    descriptors.sort(key=lambda d: d.name)
    projection = CapabilityProjection(
        provider_id=provider_id,
        descriptors=tuple(descriptors),
        projected_at=_utc_now(),
        protocol_floor={},
    )
    return ProviderDescriptor(
        provider_id=provider_id,
        provider_kind=provider_kind,
        provider_version=provider_version,
        capabilities=projection,
    )


class MemoryRegistryProjection:
    """
    Read-only projection surface over :class:`~chorais.memory.registry.MemoryRegistry`.

    Produces governance-facing catalogue views of the registered memory
    providers (E12-6).  The projection is **read-only and derivative**:

    * it reads ``list_backends()``, ``get_capabilities()`` and
      ``backend_kind()`` from the registry;
    * where a registered adapter exposes a context-free ``capabilities()``
      mapping, the full descriptor is projected via
      :func:`project_capabilities` (single source of truth, ADR-0114);
    * otherwise a derivative descriptor is built from registry capability
      metadata alone;
    * it never registers, mutates, or replaces the registry, and it creates
      no second registry authority (ADR-0093 registry ownership preserved).
    """

    def __init__(self, registry: MemoryRegistry) -> None:
        self._registry = registry

    def provider_ids(self) -> list[str]:
        """Return the stable-sorted registered provider ids (read-only)."""
        return self._registry.list_backends()

    def provider_kind(self, provider_id: str) -> str | None:
        """Return the registry-recorded kind for *provider_id*, if any."""
        return self._registry.backend_kind(provider_id)

    def project(self) -> GovernanceCatalogue:
        """Project the current registry state into a :class:`GovernanceCatalogue`."""
        descriptors: list[ProviderDescriptor] = []
        for name in self._registry.list_backends():
            kind = self._registry.backend_kind(name) or "unknown"
            # PC-2 fail-closed versioning (ADR-0151): the declared version is
            # used when the entry exists; otherwise the descriptor carries a
            # labelled "unknown" — no fabricated version string.
            version = "unknown"
            try:
                entry = self._registry.get_entry(name)
                raw_version = getattr(entry, "version", None)
                if isinstance(raw_version, str) and raw_version.strip():
                    version = raw_version
                elif raw_version is not None and hasattr(raw_version, "major"):
                    version = (
                        f"{raw_version.major}.{raw_version.minor}.{raw_version.patch}"
                    )
            except MemoryRegistryError:
                version = "unknown"
            adapter = self._registry.get(name)
            if hasattr(adapter, "capabilities"):
                descriptor = describe_provider(
                    adapter,
                    provider_id=name,
                    provider_kind=kind,
                    provider_version=version,
                )
                # The registry-recorded kind is a registry fact; surface it as
                # a derivative descriptor when the provider does not declare
                # it itself (registry projection remains read-only).
                if not any(
                    item.name == "backend_kind"
                    for item in descriptor.capabilities.descriptors
                ):
                    kind_descriptor = CapabilityDescriptor(
                        name="backend_kind",
                        capability_class=CapabilityClass.DECLARATIVE,
                        declared_value=kind,
                        source=_REGISTRY_METADATA_SOURCE,
                    )
                    merged = (
                        *descriptor.capabilities.descriptors,
                        kind_descriptor,
                    )
                    merged = tuple(sorted(merged, key=lambda item: item.name))
                    descriptor = replace(
                        descriptor,
                        capabilities=replace(
                            descriptor.capabilities, descriptors=merged
                        ),
                    )
                descriptors.append(descriptor)
            else:
                descriptors.append(
                    _descriptor_from_registry_metadata(
                        provider_id=name,
                        provider_kind=kind,
                        provider_version=version,
                        capabilities=self._registry.get_capabilities(name),
                    )
                )
        return GovernanceCatalogue(descriptors=tuple(descriptors))


# ── Public surface ───────────────────────────────────────────────────────────

# Commission-named schema aliases: the E12 "ProviderCapabilities" and
# "ProviderConditions" outputs are realised by the projection and condition
# tuple forms respectively.
ProviderCapabilities = CapabilityProjection
ProviderConditions = tuple[CapabilityCondition, ...]

__all__ = [
    "CapabilityClass",
    "CapabilityCondition",
    "CapabilityConditionKind",
    "CapabilityDescriptor",
    "CapabilityProjection",
    "CapabilityProjectionError",
    "ContinuityDescriptor",
    "DurabilityDescriptor",
    "GovernanceCatalogue",
    "GovernanceMetadata",
    "GovernanceSurface",
    "GovernanceSurfaceError",
    "MemoryRegistryProjection",
    "ProviderCapabilities",
    "ProviderConditions",
    "ProviderDescriptor",
    "ProviderProvenance",
    "build_governance_metadata",
    "describe_provider",
    "project_capabilities",
]
