"""
Delegation Boundary Contracts — Chorais ↔ Cognition (ADR-0092)

D-3 CAVEAT (tech-lead ruling, 2026-09-29) — READ FIRST
------------------------------------------------------
This module is a **boundary-owned contract family**. Although physically
resident in Cognition, these types are conceptually a **Boundary Contract**,
not a Cognition internal type.

Import direction (binding):

    Chorais runtime  -->  cognition.delegation.contracts      # sanctioned
    Cognition        -->  chorais.* / chord.* (this module)   # prohibited

This module is the single sanctioned production Chorais→cognition import
surface. It must remain 100% stdlib: zero ``chorais`` imports and zero
``chord`` imports (import-direction baseline ruling — Option 1, tech lead,
2026-09-29). The pre-existing cognition→chorais/chord crossings elsewhere
under ``cognition/**`` are frozen as the implementation baseline; see the
S1 import-direction guard (tests/integration) and the S1 implementation
report for the corrected-baseline record.

Authoritative documents:

    - docs/adr/ADR-0092-ownership-boundaries-and-cognition-delegation.md
    - docs/design/cognition/delegation-boundary-design.md          (M.4.0 §3–§4)
    - docs/design/cognition/delegation-implementation-readiness.md (M.4.1 §3)

Governance compliance:

    - NOT IR. These are boundary contracts (request/response semantics at an
      authority seam), not an IR family (C-Q1 / AF-6). M-S10 (extension beats
      creation) was satisfied by the M.4.2 ownership review, which proved by
      elimination that no existing authoritative owner exists — this module is
      the sole approved creation of the M.4 implementation tranche.
    - M-S8: no renames of governed surfaces.
    - M-S9: no silent semantic degradation — validation never mutates supplied
      values; canonicalisation happens only in ``to_dict`` transport output.

Pattern provenance:

    Extends the established ToolInvocationRequest / ToolInvocationResult
    boundary-contract pattern (chorais/chorais/runtime/runtime_classes.py),
    including its frozen-slots validation discipline and mapping-freezing
    helpers. The helper functions at the foot of this module are deliberate
    local replicas of the house pattern — required because of the
    stdlib-only constraint above.

Ruling carriage:

    - D-2 (authored semantics): the request carries the actor by REFERENCE
      (e.g. ``Persona@1.0``), never the fully expanded actor definition.
      Resolution happens via the registry (cognition/registry/resolve.py),
      not via payload drift.
    - D-4 (memory transport): values-in-context. ``context`` carries execution
      values, including memory-resolved values; ``memory_references`` are
      declarations that Chorais resolves to values BEFORE delegation. Cognition
      reads, reasons and suggests writes; it never becomes the memory
      persistence authority. Response ``memory_outputs`` are declarations
      ONLY, persisted by Chorais via the Memory authority.
    - D-5 (governance transport): ``governance_metadata`` is a read-only
      governance envelope derived from RGE. Cognition may narrow, annotate and
      recommend; it may NOT widen. Response ``governance_outcomes`` are
      advisory-to-runtime data, never enforcement, and are always audited by
      Chorais.
    - D-8 (determinism, fully ratified): ``runtime_metadata`` carries stable
      fields only for identity purposes; lifecycle wall-clock fields are
      excluded from identity (x8133 precedent). The delegation counter is
      scoped per scena execution (DR-1).
    - D-9: response ``adjudication_outcomes`` carry escalation declarations;
      runtime escalation mapping remains Chorais-owned.

Determinism-critical rule (design §4.3):

    Response fields are **echoed or produced** — never re-derived by Cognition
    from its own wall-clock state. Identity-relevant response content
    (``replay_metadata``) is limited to stable fields. This is the
    response-side half of D-8 and the M-S9-compliant way to keep the boundary
    replay-safe.

Canonical transport (S2 NATOS materialisation input):

    ``to_dict()`` emits a canonical dict: recursively sorted mapping keys,
    tuples rendered as lists. Values must be JSON-compatible for transport.
    ``from_dict()`` is the exact inverse at semantic granularity: missing
    required keys, unknown keys and non-mapping payloads are rejected loudly
    (canonical round-trip integrity — no silent data loss at an authority
    boundary; approved default, tech lead 2026-09-29). NATOS converters (S2)
    must strip transport fields before semantic materialisation.
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field, is_dataclass
from enum import Enum
from types import MappingProxyType
from typing import Any, Mapping

__all__ = ["ActorType", "DelegationRequest", "DelegationResponse"]

# ============================================================
# Actor Type (capability model — ADR-0092)
# ============================================================


class ActorType(str, Enum):
    """Capability role of the delegated cognitive actor (ADR-0092 §4).

    The capability model: personas, clusters and arbiters are cognitive actor
    types; arbiters are specialised adjudicative actors, not a separate
    runtime mechanism (M.3 arbitration-as-capability finding).
    """

    PERSONA = "persona"
    CLUSTER = "cluster"
    ARBITER = "arbiter"


# ============================================================
# Delegation Request (Chorais -> Cognition)
# ============================================================


@dataclass(frozen=True, slots=True)
class DelegationRequest:
    """Request contract: Chorais delegates one cognitive execution to Cognition.

    Ten-field model per delegation-implementation-readiness.md §3.2. Chorais
    owns every field; Cognition consumes the request and never rewrites
    identity fields (``execution_id`` is echo-only in the response).
    """

    execution_id: str
    stage_id: str
    actor_reference: str
    actor_type: ActorType
    query: str
    context: Mapping[str, Any] = field(default_factory=dict)
    runtime_metadata: Mapping[str, Any] = field(default_factory=dict)
    governance_metadata: Mapping[str, Any] = field(default_factory=dict)
    memory_references: Sequence[str] = ()
    execution_parameters: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        _require_text("execution_id", self.execution_id)
        _require_text("stage_id", self.stage_id)
        _require_text("actor_reference", self.actor_reference)
        if isinstance(self.actor_type, ActorType):
            pass
        elif isinstance(self.actor_type, str):
            try:
                object.__setattr__(self, "actor_type", ActorType(self.actor_type))
            except ValueError as exc:
                raise ValueError(
                    "actor_type must be one of 'persona', 'cluster', 'arbiter'"
                ) from exc
        else:
            raise ValueError(
                "actor_type must be ActorType or one of 'persona', 'cluster', 'arbiter'"
            )
        # Structural-repair carrier (S6): validated non-empty after strip,
        # stored verbatim — never silently normalised (M-S9).
        _require_text("query", self.query, strip=True)
        _require_mapping("context", self.context)
        _require_mapping("runtime_metadata", self.runtime_metadata)
        _require_mapping("governance_metadata", self.governance_metadata)
        _require_str_sequence("memory_references", self.memory_references)
        _require_mapping("execution_parameters", self.execution_parameters)
        object.__setattr__(self, "context", _freeze_mapping(self.context))
        object.__setattr__(self, "runtime_metadata", _freeze_mapping(self.runtime_metadata))
        object.__setattr__(self, "governance_metadata", _freeze_mapping(self.governance_metadata))
        object.__setattr__(self, "memory_references", tuple(self.memory_references))
        object.__setattr__(self, "execution_parameters", _freeze_mapping(self.execution_parameters))

    def to_dict(self) -> dict[str, Any]:
        """Canonical transport dict (recursively sorted keys, tuples as lists)."""
        return _canonical_value(
            {
                "actor_reference": self.actor_reference,
                "actor_type": self.actor_type.value,
                "context": self.context,
                "execution_id": self.execution_id,
                "execution_parameters": self.execution_parameters,
                "governance_metadata": self.governance_metadata,
                "memory_references": self.memory_references,
                "query": self.query,
                "runtime_metadata": self.runtime_metadata,
                "stage_id": self.stage_id,
            }
        )

    @classmethod
    def from_dict(cls, payload: Mapping[str, Any]) -> DelegationRequest:
        """Materialise from a canonical transport dict (exact inverse of to_dict)."""
        if not isinstance(payload, Mapping):
            raise TypeError("payload must be a mapping")
        for key in _REQUEST_REQUIRED_KEYS:
            if key not in payload:
                raise ValueError(f"missing required key: {key}")
        for key in payload:
            if key not in _REQUEST_KEYS:
                raise ValueError(f"unknown key: {key}")
        return cls(
            execution_id=payload["execution_id"],
            stage_id=payload["stage_id"],
            actor_reference=payload["actor_reference"],
            actor_type=payload["actor_type"],
            query=payload["query"],
            context=payload.get("context", {}),
            runtime_metadata=payload.get("runtime_metadata", {}),
            governance_metadata=payload.get("governance_metadata", {}),
            memory_references=payload.get("memory_references", ()),
            execution_parameters=payload.get("execution_parameters", {}),
        )


# ============================================================
# Delegation Response (Cognition -> Chorais)
# ============================================================


@dataclass(frozen=True, slots=True)
class DelegationResponse:
    """Response contract: Cognition returns one cognitive execution to Chorais.

    Eight-field model per delegation-implementation-readiness.md §3.3 /
    delegation-boundary-design.md §4.1. Cognition produces and echoes; Chorais
    persists and audits (ADR-0092 §5).

    Determinism (design §4.3): fields are echoed or produced — never
    re-derived from wall-clock state. ``replay_metadata`` carries stable
    hashes and the per-scena-execution delegation counter (D-8 / DR-1);
    bounded assets are referenced by the scena seal (X.8.1.N; D-7).
    """

    execution_id: str
    actor_reference: str
    outputs: Mapping[str, Any]
    traces: tuple[Any, ...] = ()
    governance_outcomes: Mapping[str, Any] = field(default_factory=dict)
    adjudication_outcomes: Mapping[str, Any] = field(default_factory=dict)
    memory_outputs: tuple[Mapping[str, Any], ...] = ()
    replay_metadata: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        _require_text("execution_id", self.execution_id)
        _require_text("actor_reference", self.actor_reference)
        _require_mapping("outputs", self.outputs)
        _require_mapping("governance_outcomes", self.governance_outcomes)
        _require_mapping("adjudication_outcomes", self.adjudication_outcomes)
        _require_mapping("replay_metadata", self.replay_metadata)
        # Trace payloads are permissive by ruling (tech lead, 2026-09-29):
        # references are string-or-mapping; the trace system is not what S1
        # constrains. Chain integrity remains cognition-side.
        _require_sequence("traces", self.traces)
        _require_mapping_sequence("memory_outputs", self.memory_outputs)
        object.__setattr__(self, "outputs", _freeze_mapping(self.outputs))
        object.__setattr__(self, "governance_outcomes", _freeze_mapping(self.governance_outcomes))
        object.__setattr__(self, "adjudication_outcomes", _freeze_mapping(self.adjudication_outcomes))
        object.__setattr__(self, "replay_metadata", _freeze_mapping(self.replay_metadata))
        object.__setattr__(self, "traces", tuple(self.traces))
        object.__setattr__(self, "memory_outputs", tuple(self.memory_outputs))

    def echoes(self, request: DelegationRequest) -> bool:
        """True when the response faithfully echoes the request's identity fields.

        Round-trip identity (design §4.1): ``execution_id`` and
        ``actor_reference`` are echo-only — Cognition never rewrites them.
        """
        if not isinstance(request, DelegationRequest):
            raise TypeError("request must be a DelegationRequest")
        return (
            self.execution_id == request.execution_id
            and self.actor_reference == request.actor_reference
        )

    def to_dict(self) -> dict[str, Any]:
        """Canonical transport dict (recursively sorted keys, tuples as lists)."""
        return _canonical_value(
            {
                "actor_reference": self.actor_reference,
                "adjudication_outcomes": self.adjudication_outcomes,
                "execution_id": self.execution_id,
                "governance_outcomes": self.governance_outcomes,
                "memory_outputs": self.memory_outputs,
                "outputs": self.outputs,
                "replay_metadata": self.replay_metadata,
                "traces": self.traces,
            }
        )

    @classmethod
    def from_dict(cls, payload: Mapping[str, Any]) -> DelegationResponse:
        """Materialise from a canonical transport dict (exact inverse of to_dict)."""
        if not isinstance(payload, Mapping):
            raise TypeError("payload must be a mapping")
        for key in _RESPONSE_REQUIRED_KEYS:
            if key not in payload:
                raise ValueError(f"missing required key: {key}")
        for key in payload:
            if key not in _RESPONSE_KEYS:
                raise ValueError(f"unknown key: {key}")
        return cls(
            execution_id=payload["execution_id"],
            actor_reference=payload["actor_reference"],
            outputs=payload["outputs"],
            traces=payload.get("traces", ()),
            governance_outcomes=payload.get("governance_outcomes", {}),
            adjudication_outcomes=payload.get("adjudication_outcomes", {}),
            memory_outputs=payload.get("memory_outputs", ()),
            replay_metadata=payload.get("replay_metadata", {}),
        )


# ============================================================
# Canonical key sets (from_dict integrity)
# ============================================================

_REQUEST_REQUIRED_KEYS = (
    "actor_reference",
    "actor_type",
    "execution_id",
    "query",
    "stage_id",
)
_REQUEST_KEYS = _REQUEST_REQUIRED_KEYS + (
    "context",
    "execution_parameters",
    "governance_metadata",
    "memory_references",
    "runtime_metadata",
)

_RESPONSE_REQUIRED_KEYS = (
    "actor_reference",
    "execution_id",
    "outputs",
)
_RESPONSE_KEYS = _RESPONSE_REQUIRED_KEYS + (
    "adjudication_outcomes",
    "governance_outcomes",
    "memory_outputs",
    "replay_metadata",
    "traces",
)

# ============================================================
# Validation & freezing helpers
#
# Deliberate local replicas of the house pattern in
# chorais/chorais/runtime/runtime_classes.py — this module must remain
# stdlib-only with zero chorais/chord imports (import-direction baseline).
# ============================================================


def _require_text(name: str, value: Any, *, strip: bool = False) -> None:
    if not isinstance(value, str):
        raise TypeError(f"{name} must be a string")
    if not (value.strip() if strip else value):
        raise ValueError(f"{name} must be non-empty")


def _require_mapping(name: str, value: Any) -> None:
    if not isinstance(value, Mapping):
        raise TypeError(f"{name} must be a mapping")


def _require_sequence(name: str, value: Any) -> None:
    if isinstance(value, (str, bytes)):
        raise TypeError(f"{name} must be a sequence, not a bare string or bytes")
    if not isinstance(value, Sequence):
        raise TypeError(f"{name} must be a sequence")


def _require_str_sequence(name: str, value: Any) -> None:
    _require_sequence(name, value)
    for element in value:
        if not isinstance(element, str):
            raise TypeError(f"{name} elements must be strings")


def _require_mapping_sequence(name: str, value: Any) -> None:
    _require_sequence(name, value)
    for element in value:
        if not isinstance(element, Mapping):
            raise TypeError(f"{name} elements must be mappings")


def _freeze_mapping(mapping: Mapping[str, Any]) -> Mapping[str, Any]:
    frozen: dict[str, Any] = {}
    for key, value in mapping.items():
        if not isinstance(key, str):
            raise TypeError("mapping keys must be strings")
        frozen[key] = _freeze_value(value)
    return MappingProxyType(frozen)


def _freeze_value(value: Any) -> Any:
    if is_dataclass(value):
        return value
    if isinstance(value, Mapping):
        return _freeze_mapping(value)
    if isinstance(value, list):
        return tuple(_freeze_value(item) for item in value)
    if isinstance(value, tuple):
        return tuple(_freeze_value(item) for item in value)
    return value


def _canonical_value(value: Any) -> Any:
    if isinstance(value, Mapping):
        return {key: _canonical_value(value[key]) for key in sorted(value)}
    if isinstance(value, (list, tuple)):
        return [_canonical_value(item) for item in value]
    return value