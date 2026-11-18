"""
Memory Boundary — ADR-0110 realisation (ECOS-E:11).

The Memory Boundary is a first-class architectural surface (PF-MEM-001) that
owns everything crossing between private Execution Memory and context-free
Provider Memory (ADR-0107, ADR-0110).  This module implements the boundary's
ratified responsibilities:

* **Promotion** — execution-side payloads are absorbed here; identity is
  stamped before anything crosses to a provider (ADR-0111 identity carriage).
* **Persistence orchestration** — persistence *semantics* are boundary-owned;
  persistence *mechanics* are delegated to providers through
  :class:`~chorais.memory.write_pipeline.MemoryWritePipeline` (ADR-0113,
  Principle 8; PF-MEM-003).
* **Restoration / recovery** — Provider Memory is the sole authoritative
  recovery source; records re-enter execution only through the boundary with
  carriage validated (ADR-0113, Principle 4).
* **Translation** — canonical record ⇆ provider ``MemoryEntry`` shape
  conversion happens here and nowhere else.
* **Identity carriage** — dual identity per ADR-0111: execution-unique
  identity (``chorais.execution_id``) and replay-deterministic identity
  (``chorais.correlation_id``) are carried in ``MemoryEntry.metadata``
  under namespaced reserved keys.
* **Replay support** — replay is *deterministic reconstruction by selection*
  (ADR-0113, Principle 3): never private-state resume, never checkpoint
  resurrection.  Selection is keyed on replay-deterministic identity.
* **Lifecycle semantics** — the ADR-0113 lifecycle taxonomy
  (Ephemeral / Persistent / Archived / Deleted; Hibernated as an
  Execution-Memory facility state) with transitions (Promoted / Recovered /
  Restored / Reclaimed) recorded as events, never states.  Revocation,
  deletion and expiration remain distinct concepts.  Deletion-fact
  provenance survives deletion without retaining deleted content.
* **Attribution** — who produced, persisted, restored or deleted a record,
  carried as boundary metadata.

Dependency direction: this module imports the memory family's public models
and the write pipeline.  It never imports ``chorais.runtime``; execution
identity is supplied by callers as :class:`ExecutionIdentity` (structurally
adaptable from an ``ExecutionContext`` via :meth:`ExecutionIdentity.from_context`).
Providers receive only ``MemoryEntry`` payloads — never context objects
(PF-MEM-003; E:8EA audit conformance).

Governance-facing metadata produced here are **facts, not verdicts**
(ECOS-E:11 commission); no capability trust, verification or compliance
evaluation is performed by this module.
"""

from __future__ import annotations

import enum
import json
from collections.abc import Callable, Iterable, Mapping, Sequence
from dataclasses import dataclass, field
from datetime import datetime, timezone
from types import MappingProxyType
from typing import Any

from chorais.execution.registry_errors import MemoryRegistryError
from chorais.memory.models import EmbeddingVector, MemoryEntry, MemoryWriteEntry
from chorais.memory.write_pipeline import MemoryWritePipeline


# ── Reserved metadata namespace ──────────────────────────────────────────────

META_PREFIX = "chorais."
"""
Namespace prefix for boundary-reserved ``MemoryEntry.metadata`` keys.

ADR-0111 requires reserved carriage keys to be namespaced so that
provider-level and user-level metadata cannot collide with, or overwrite,
boundary-carried identity.
"""

META_EXECUTION_ID = META_PREFIX + "execution_id"
"""Execution-unique identity (ADR-0111).  Distinguishes one execution run from another."""

META_CORRELATION_ID = META_PREFIX + "correlation_id"
"""Replay-deterministic identity (ADR-0111).  Collisions across equivalent runs are by design."""

META_LIFECYCLE_STATE = META_PREFIX + "lifecycle_state"
"""Current ADR-0113 lifecycle state of the record."""

META_LIFECYCLE_TRANSITIONS = META_PREFIX + "lifecycle_transitions"
"""Recorded lifecycle transition events (transitions are not states — ADR-0113, Principle 1)."""

META_PERSONA = META_PREFIX + "persona"
"""Scoping label: originating persona (ADR-0112 space scoping)."""

META_SCENA = META_PREFIX + "scena"
"""Scoping label: originating scena."""

META_REPLAY_SEQUENCE = META_PREFIX + "replay_sequence"
"""Ordinal position of the record within a replay sequence."""

META_REPLAY_INPUT = META_PREFIX + "replay_input"
"""Marks a record as a captured replay input."""

META_BOUNDARY_VERSION = META_PREFIX + "boundary_version"
"""Boundary implementation version that last touched the record."""

META_PERSISTED_AT = META_PREFIX + "persisted_at"
"""UTC timestamp at which the boundary orchestrated persistence."""

META_RESTORED_AT = META_PREFIX + "restored_at"
"""UTC timestamp at which the boundary restored the record from Provider Memory."""

META_RETENTION_HINT = META_PREFIX + "retention_hint"
"""Owner-declared retention hint (ADR-0113, Principle 5).  Meaning is boundary-owned."""

META_DELETION_PROVENANCE = META_PREFIX + "deletion_provenance"
"""Deletion-fact provenance (ADR-0113, Principle 7): a record existed, deletion occurred,
who initiated it, when — without retaining deleted content."""

RESERVED_METADATA_KEYS: frozenset[str] = frozenset(
    {
        META_EXECUTION_ID,
        META_CORRELATION_ID,
        META_LIFECYCLE_STATE,
        META_LIFECYCLE_TRANSITIONS,
        META_PERSONA,
        META_SCENA,
        META_REPLAY_SEQUENCE,
        META_REPLAY_INPUT,
        META_BOUNDARY_VERSION,
        META_PERSISTED_AT,
        META_RESTORED_AT,
        META_RETENTION_HINT,
        META_DELETION_PROVENANCE,
    }
)
"""All boundary-reserved metadata keys.  Providers must preserve these untouched (ADR-0111)."""


def is_reserved_key(key: str) -> bool:
    """Return ``True`` if *key* falls inside the boundary-reserved metadata namespace."""
    return key.startswith(META_PREFIX)


# ── Boundary errors ──────────────────────────────────────────────────────────


class MemoryBoundaryError(MemoryRegistryError):
    """Raised for Memory Boundary orchestration failures."""


class MemoryCarriageError(MemoryBoundaryError):
    """
    Raised when identity carriage is missing or invalid.

    Carriage failure is loud by design: a record without execution-unique
    identity must never silently cross the boundary (ADR-0111; ADR-0114
    loud-failure rule applied to carriage).
    """


class MemoryReplayError(MemoryBoundaryError):
    """Raised when replay selection, reconstruction or validation fails."""


class MemoryLifecycleError(MemoryBoundaryError):
    """Raised when a lifecycle transition or state is invalid under ADR-0113."""


# ── Lifecycle model (ADR-0113, Principle 1) ─────────────────────────────────


class MemoryLifecycleState(str, enum.Enum):
    """
    Canonical ADR-0113 lifecycle states.

    ``HIBERNATED`` is recognised *exclusively* as an Execution Memory facility
    state — it never appears on records promoted to Provider Memory.
    """

    EPHEMERAL = "ephemeral"
    PERSISTENT = "persistent"
    ARCHIVED = "archived"
    DELETED = "deleted"
    HIBERNATED = "hibernated"


class MemoryLifecycleTransition(str, enum.Enum):
    """
    Lifecycle transitions under ADR-0113.

    Transitions are **events**, not states: ``PROMOTED``, ``RECOVERED``,
    ``RESTORED`` and ``RECLAIMED`` are recorded against a record's history
    and must never be treated as lifecycle states (ADR-0113, Principle 1).
    """

    PROMOTED = "promoted"
    RECOVERED = "recovered"
    RESTORED = "restored"
    RECLAIMED = "reclaimed"


CANONICAL_LIFECYCLE_STATES: frozenset[MemoryLifecycleState] = frozenset(
    {
        MemoryLifecycleState.EPHEMERAL,
        MemoryLifecycleState.PERSISTENT,
        MemoryLifecycleState.ARCHIVED,
        MemoryLifecycleState.DELETED,
    }
)


class MemoryContinuityClass(str, enum.Enum):
    """
    ADR-0113, Principle 9 continuity classes.

    ``REPLAY_SURVIVABLE`` is deliberately absent: replay-survivability is a
    *derived identity-carriage property* (ADR-0113; ADR-0114 Determination 6),
    never a declared continuity class.  See :func:`assess_replay_survivability`.
    """

    EXECUTION_ONLY = "execution-only"
    RESTART_SURVIVABLE = "restart-survivable"
    DEPLOYMENT_SURVIVABLE = "deployment-survivable"
    PERMANENT = "permanent"


REPLAY_SURVIVABLE: str = "replay-survivable"
"""
Derived property name (not a lifecycle state, not a continuity class, not a
provider-advertised capability).  Replay-survivability is the outcome of
identity carriage + boundary selection + provider durability (ADR-0114).
"""


@dataclass(frozen=True)
class LifecycleTransitionEvent:
    """A recorded lifecycle transition: what moved, when, and by whose authority."""

    transition: MemoryLifecycleTransition
    at: datetime
    detail: str = ""

    def to_dict(self) -> dict[str, Any]:
        return {
            "transition": self.transition.value,
            "at": self.at.isoformat(),
            "detail": self.detail,
        }

    @classmethod
    def from_dict(cls, payload: Mapping[str, Any]) -> LifecycleTransitionEvent:
        try:
            return cls(
                transition=MemoryLifecycleTransition(payload["transition"]),
                at=datetime.fromisoformat(payload["at"]),
                detail=str(payload.get("detail", "")),
            )
        except (KeyError, ValueError) as exc:
            raise MemoryLifecycleError(
                f"Malformed lifecycle transition record: {payload!r}"
            ) from exc


def _decode_transitions(value: Any) -> tuple[LifecycleTransitionEvent, ...]:
    if not value:
        return ()
    if isinstance(value, str):
        value = json.loads(value)
    return tuple(
        item if isinstance(item, LifecycleTransitionEvent) else LifecycleTransitionEvent.from_dict(item)
        for item in value
    )


# ── Execution identity (ADR-0111) ────────────────────────────────────────────


@dataclass(frozen=True)
class ExecutionIdentity:
    """
    Dual identity carriage payload (ADR-0111).

    * ``execution_id`` — execution-unique identity.  Distinguishes distinct
      runs; used for isolation, attribution and reclamation semantics.
    * ``correlation_id`` — replay-deterministic identity.  Derived
      deterministically from seed material; collisions across equivalent
      executions are *by design* and are what make replay selection possible.
    * ``persona`` / ``scena`` — scoping labels recorded for attribution.

    Build directly, or adapt structurally from a runtime execution context via
    :meth:`from_context` (duck-typed; the boundary does not import the runtime
    family).
    """

    execution_id: str
    correlation_id: str | None = None
    persona: str | None = None
    scena: str | None = None

    def __post_init__(self) -> None:
        if not self.execution_id or not isinstance(self.execution_id, str):
            raise MemoryCarriageError(
                "ExecutionIdentity.execution_id must be a non-empty string"
            )

    @classmethod
    def from_context(cls, context: Any) -> ExecutionIdentity:
        """
        Adapt an execution-context-like object into carriage identity.

        The context object is read structurally (``getattr``) so the boundary
        keeps a one-way dependency: runtime → boundary, never the reverse.
        ``request_id`` (execution-unique) is required; ``correlation_id`` is
        the replay-deterministic identity when present.
        """
        request_id = str(getattr(context, "request_id", "") or "")
        if not request_id:
            raise MemoryCarriageError(
                "ExecutionIdentity.from_context: context has no request_id; "
                "execution-unique identity is mandatory for carriage (ADR-0111)"
            )
        return cls(
            execution_id=request_id,
            correlation_id=(
                str(getattr(context, "correlation_id", None))
                if getattr(context, "correlation_id", None)
                else None
            ),
            persona=getattr(context, "persona_id", None),
            scena=getattr(context, "scena_id", None) or getattr(context, "cluster_id", None),
        )

    def to_metadata(self) -> dict[str, Any]:
        """Return the reserved-key metadata stamps for this identity."""
        stamps: dict[str, Any] = {
            META_EXECUTION_ID: self.execution_id,
        }
        if self.correlation_id is not None:
            stamps[META_CORRELATION_ID] = self.correlation_id
        if self.persona is not None:
            stamps[META_PERSONA] = self.persona
        if self.scena is not None:
            stamps[META_SCENA] = self.scena
        return stamps


def read_carriage(entry: MemoryEntry) -> dict[str, Any]:
    """
    Extract boundary carriage metadata from *entry*.

    Returns the reserved-key subset of ``entry.metadata``.  Providers must
    preserve these keys untouched through round-trips (ADR-0111).
    """
    return {k: v for k, v in entry.metadata.items() if is_reserved_key(k)}


# ── Canonical memory record (E11-2) ──────────────────────────────────────────


@dataclass(frozen=True)
class CanonicalMemoryRecord:
    """
    The boundary-canonical memory record (ECOS-E:11 E11-2).

    This is the single shape the Boundary reasons about.  It carries:

    * identity fields (execution-unique, replay-deterministic, scoping),
    * lifecycle fields (state + recorded transition events),
    * replay fields (sequence ordinal, replay-input marker),
    * boundary/persistence metadata (boundary version, persisted/restored at),
    * provider payload fields (text, embedding, source, timestamp, extra metadata).

    Translation between :class:`CanonicalMemoryRecord` and
    :class:`~chorais.memory.models.MemoryEntry` is a **Boundary responsibility**
    (ADR-0110) and is implemented by :meth:`to_entry` / :meth:`from_entry`.
    """

    text: str
    source: str
    timestamp: datetime
    execution_id: str
    correlation_id: str | None = None
    persona: str | None = None
    scena: str | None = None
    lifecycle_state: MemoryLifecycleState = MemoryLifecycleState.EPHEMERAL
    transitions: tuple[LifecycleTransitionEvent, ...] = ()
    replay_sequence: int | None = None
    replay_input: bool = False
    retention_hint: str | None = None
    continuity_class: MemoryContinuityClass | None = None
    boundary_version: str = "1"
    persisted_at: datetime | None = None
    restored_at: datetime | None = None
    embedding: EmbeddingVector | None = None
    entry_id: str | None = None
    metadata: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not self.text:
            raise MemoryBoundaryError("CanonicalMemoryRecord.text must be non-empty")
        if not self.source:
            raise MemoryBoundaryError("CanonicalMemoryRecord.source must be non-empty")
        if not self.execution_id:
            raise MemoryCarriageError(
                "CanonicalMemoryRecord.execution_id is mandatory (ADR-0111 carriage)"
            )
        if not isinstance(self.lifecycle_state, MemoryLifecycleState):
            raise MemoryLifecycleError(
                f"lifecycle_state must be a MemoryLifecycleState, got "
                f"{type(self.lifecycle_state).__name__!r}"
            )
        if self.lifecycle_state is MemoryLifecycleState.HIBERNATED:
            raise MemoryLifecycleError(
                "HIBERNATED is an Execution Memory facility state and is invalid "
                "on a canonical record crossing to Provider Memory (ADR-0113, "
                "Principle 1)"
            )
        if self.lifecycle_state is MemoryLifecycleState.DELETED:
            provenance = self.metadata.get(META_DELETION_PROVENANCE)
            if not (isinstance(provenance, Mapping) and provenance.get("existed")):
                raise MemoryLifecycleError(
                    "DELETED canonical records are tombstones and must carry "
                    "deletion-fact provenance; construct them via "
                    "MemoryBoundary.record_deletion (ADR-0113, Principle 7)"
                )
        if isinstance(self.metadata, dict):
            object.__setattr__(self, "metadata", MappingProxyType(dict(self.metadata)))

    # ------------------------------------------------------------------
    # Translation (Boundary-owned)
    # ------------------------------------------------------------------

    def to_metadata(self) -> dict[str, Any]:
        """Build the full reserved-key metadata stamp for this record."""
        stamps: dict[str, Any] = {
            META_EXECUTION_ID: self.execution_id,
            META_LIFECYCLE_STATE: self.lifecycle_state.value,
            META_BOUNDARY_VERSION: self.boundary_version,
        }
        if self.correlation_id is not None:
            stamps[META_CORRELATION_ID] = self.correlation_id
        if self.persona is not None:
            stamps[META_PERSONA] = self.persona
        if self.scena is not None:
            stamps[META_SCENA] = self.scena
        if self.replay_sequence is not None:
            stamps[META_REPLAY_SEQUENCE] = self.replay_sequence
        if self.replay_input:
            stamps[META_REPLAY_INPUT] = True
        if self.retention_hint is not None:
            stamps[META_RETENTION_HINT] = self.retention_hint
        if self.continuity_class is not None:
            stamps[META_PREFIX + "continuity_class"] = self.continuity_class.value
        if self.persisted_at is not None:
            stamps[META_PERSISTED_AT] = self.persisted_at.isoformat()
        if self.restored_at is not None:
            stamps[META_RESTORED_AT] = self.restored_at.isoformat()
        if self.transitions:
            stamps[META_LIFECYCLE_TRANSITIONS] = [t.to_dict() for t in self.transitions]
        stamps[META_DELETION_PROVENANCE] = self.metadata.get(META_DELETION_PROVENANCE)
        if stamps[META_DELETION_PROVENANCE] is None:
            del stamps[META_DELETION_PROVENANCE]
        # User/provider metadata rides alongside reserved keys.
        for key, value in self.metadata.items():
            if not is_reserved_key(str(key)):
                stamps[key] = value
        return stamps

    def to_entry(self, *, entry_id: str | None = None) -> MemoryEntry:
        """
        Translate this record into a context-free provider ``MemoryEntry``.

        This is the Boundary's outbound translation: the provider family
        receives only ``MemoryEntry`` payloads (PF-MEM-003).
        """
        resolved_id = entry_id or self.entry_id
        if not resolved_id:
            raise MemoryBoundaryError(
                "CanonicalMemoryRecord has no entry_id; supply one via the "
                "record or the entry_id parameter"
            )
        return MemoryEntry(
            id=resolved_id,
            text=self.text,
            source=self.source,
            timestamp=self.timestamp,
            embedding=self.embedding,
            metadata=self.to_metadata(),
        )

    @classmethod
    def from_entry(cls, entry: MemoryEntry, *, boundary_version: str = "1") -> CanonicalMemoryRecord:
        """
        Translate a provider ``MemoryEntry`` back into a canonical record.

        This is the Boundary's inbound translation.  Carriage is validated
        loudly: a record without execution-unique identity raises
        :exc:`MemoryCarriageError` (ADR-0111).

        Raises
        ------
        MemoryCarriageError
            If ``chorais.execution_id`` is absent from the entry metadata.
        MemoryLifecycleError
            If a stored lifecycle state is not a recognised ADR-0113 state.
        """
        execution_id = entry.metadata.get(META_EXECUTION_ID)
        if not execution_id:
            raise MemoryCarriageError(
                f"Carriage violation: entry {entry.id!r} carries no "
                f"{META_EXECUTION_ID!r} stamp; records cannot re-enter "
                "execution without boundary carriage (ADR-0111)"
            )
        state_raw = entry.metadata.get(META_LIFECYCLE_STATE)
        if state_raw is None:
            state = MemoryLifecycleState.EPHEMERAL
        else:
            try:
                state = MemoryLifecycleState(str(state_raw))
            except ValueError as exc:
                raise MemoryLifecycleError(
                    f"Entry {entry.id!r} carries unrecognised lifecycle state "
                    f"{state_raw!r}"
                ) from exc
        transitions = _decode_transitions(entry.metadata.get(META_LIFECYCLE_TRANSITIONS))
        continuity_raw = entry.metadata.get(META_PREFIX + "continuity_class")
        continuity = None
        if continuity_raw is not None:
            try:
                continuity = MemoryContinuityClass(str(continuity_raw))
            except ValueError as exc:
                raise MemoryLifecycleError(
                    f"Entry {entry.id!r} carries unrecognised continuity class "
                    f"{continuity_raw!r}"
                ) from exc
        persisted_at_raw = entry.metadata.get(META_PERSISTED_AT)
        restored_at_raw = entry.metadata.get(META_RESTORED_AT)
        reserved = {k for k in entry.metadata if is_reserved_key(str(k))}
        extra = {k: v for k, v in entry.metadata.items() if k not in reserved}
        return cls(
            text=entry.text,
            source=entry.source,
            timestamp=entry.timestamp,
            execution_id=str(execution_id),
            correlation_id=entry.metadata.get(META_CORRELATION_ID),
            persona=entry.metadata.get(META_PERSONA),
            scena=entry.metadata.get(META_SCENA),
            lifecycle_state=state,
            transitions=transitions,
            replay_sequence=entry.metadata.get(META_REPLAY_SEQUENCE),
            replay_input=bool(entry.metadata.get(META_REPLAY_INPUT, False)),
            retention_hint=entry.metadata.get(META_RETENTION_HINT),
            continuity_class=continuity,
            boundary_version=str(entry.metadata.get(META_BOUNDARY_VERSION, boundary_version)),
            persisted_at=(
                datetime.fromisoformat(str(persisted_at_raw)) if persisted_at_raw else None
            ),
            restored_at=(
                datetime.fromisoformat(str(restored_at_raw)) if restored_at_raw else None
            ),
            embedding=entry.embedding,
            entry_id=entry.id,
            metadata=extra,
        )


# ── Replay model (ADR-0113, Principle 3) ─────────────────────────────────────


@dataclass(frozen=True)
class ReplayPlan:
    """
    A deterministic replay selection (ADR-0113, Principle 3).

    Replay reconstructs memory visibility **by selection**: the plan names the
    exact records (by provider entry id, in deterministic order) that a replayed
    execution will see.  It carries no private execution state.
    """

    correlation_id: str
    selected_ids: tuple[str, ...]
    captured_at: datetime
    deterministic: bool = True

    def to_dict(self) -> dict[str, Any]:
        return {
            "correlation_id": self.correlation_id,
            "selected_ids": list(self.selected_ids),
            "captured_at": self.captured_at.isoformat(),
            "deterministic": self.deterministic,
        }


@dataclass(frozen=True)
class ReplayValidation:
    """Outcome facts of replay validation — identity continuity, not content equality."""

    correlation_id: str
    plan_ids: tuple[str, ...]
    replayed_ids: tuple[str, ...]
    identity_continuous: bool
    execution_id_match: bool
    correlation_id_match: bool

    def to_dict(self) -> dict[str, Any]:
        return {
            "correlation_id": self.correlation_id,
            "plan_ids": list(self.plan_ids),
            "replayed_ids": list(self.replayed_ids),
            "identity_continuous": self.identity_continuous,
            "execution_id_match": self.execution_id_match,
            "correlation_id_match": self.correlation_id_match,
        }


# ── Persistence facts (governance-facing metadata — facts, not verdicts) ─────


@dataclass(frozen=True)
class PersistenceFacts:
    """
    Governance-facing facts about a boundary-orchestrated persistence.

    These are observations for future governance evaluation (ECOS-E:11
    "governance surface preparation").  They assert nothing about capability
    maturity, verification status or trust.
    """

    entry_id: str
    provider_backend: str
    persisted_at: datetime
    lifecycle_state: MemoryLifecycleState
    continuity_class: MemoryContinuityClass | None
    execution_id: str
    correlation_id: str | None

    def to_dict(self) -> dict[str, Any]:
        return {
            "entry_id": self.entry_id,
            "provider_backend": self.provider_backend,
            "persisted_at": self.persisted_at.isoformat(),
            "lifecycle_state": self.lifecycle_state.value,
            "continuity_class": (
                self.continuity_class.value if self.continuity_class else None
            ),
            "execution_id": self.execution_id,
            "correlation_id": self.correlation_id,
        }


@dataclass(frozen=True)
class DeletionFact:
    """
    Deletion-fact provenance (ADR-0113, Principle 7).

    Records that a record existed, that a deletion occurred, who initiated it
    and when — **without retaining deleted content**.
    """

    deleted_at: datetime
    initiated_by: str
    entry_id: str
    existed: bool = True
    content_retained: bool = False

    def to_dict(self) -> dict[str, Any]:
        return {
            "existed": self.existed,
            "deleted_at": self.deleted_at.isoformat(),
            "initiated_by": self.initiated_by,
            "entry_id": self.entry_id,
            "content_retained": self.content_retained,
        }


# ── The Memory Boundary ──────────────────────────────────────────────────────


class MemoryBoundary:
    """
    The Memory Boundary — first-class architectural surface (ADR-0110).

    Owns promotion, persistence orchestration, restoration, translation,
    identity carriage, replay support, lifecycle semantics and attribution.
    Providers never see execution context; execution never talks to providers
    except through this surface.

    Parameters
    ----------
    boundary_version:
        Version stamp written into every record the boundary touches.
    clock:
        Injectable UTC clock (returns :class:`datetime`) for deterministic
        testing.  Defaults to ``datetime.now(timezone.utc)``.
    """

    def __init__(
        self,
        *,
        boundary_version: str = "1",
        clock: Callable[[], datetime] | None = None,
    ) -> None:
        self._boundary_version = boundary_version
        self._clock = clock or (lambda: datetime.now(timezone.utc))

    @property
    def boundary_version(self) -> str:
        """Version stamp this boundary instance writes into records."""
        return self._boundary_version

    # ------------------------------------------------------------------
    # Promotion (identity carriage happens here — ADR-0111)
    # ------------------------------------------------------------------

    def promote(
        self,
        write: MemoryWriteEntry,
        identity: ExecutionIdentity,
        *,
        entry_id: str,
        source: str = "execution",
        replay_sequence: int | None = None,
        retention_hint: str | None = None,
        continuity_class: MemoryContinuityClass | None = None,
        embedding: EmbeddingVector | None = None,
        metadata: Mapping[str, Any] | None = None,
    ) -> MemoryEntry:
        """
        Promote an execution-side write into a context-free provider entry.

        This is the boundary's outbound crossing point: the execution payload
        is absorbed here, execution-unique and replay-deterministic identity
        are stamped under reserved metadata keys, the ``PROMOTED`` transition
        is recorded, and a context-free :class:`~chorais.memory.models.MemoryEntry`
        is emitted for the provider family.  Providers receive no context
        objects (PF-MEM-003).

        Parameters
        ----------
        write:
            The execution-side write payload.
        identity:
            The dual identity carriage payload (ADR-0111).
        entry_id:
            Provider entry identifier for the resulting record.
        replay_sequence:
            Optional ordinal position within a replay sequence.
        retention_hint:
            Optional owner-declared retention hint (ADR-0113, Principle 5).
        continuity_class:
            Optional declared continuity class (ADR-0113, Principle 9).
        embedding:
            Optional pre-computed embedding.
        metadata:
            Optional user/provider metadata (carried alongside reserved keys;
            reserved-prefixed keys supplied here are rejected).

        Returns
        -------
        MemoryEntry
            A context-free entry carrying boundary identity carriage.
        """
        extra: dict[str, Any] = {}
        if metadata:
            for key in metadata:
                if is_reserved_key(str(key)):
                    raise MemoryCarriageError(
                        f"metadata key {key!r} falls inside the boundary-reserved "
                        f"{META_PREFIX!r} namespace and cannot be supplied by callers"
                    )
            extra = dict(metadata)
        record = CanonicalMemoryRecord(
            text=write.text,
            source=source or "execution",
            timestamp=self._clock(),
            execution_id=identity.execution_id,
            correlation_id=identity.correlation_id,
            persona=identity.persona,
            scena=identity.scena,
            lifecycle_state=MemoryLifecycleState.EPHEMERAL,
            transitions=(
                LifecycleTransitionEvent(
                    transition=MemoryLifecycleTransition.PROMOTED,
                    at=self._clock(),
                    detail=f"promoted by execution {identity.execution_id}",
                ),
            ),
            replay_sequence=replay_sequence,
            retention_hint=retention_hint,
            continuity_class=continuity_class,
            boundary_version=self._boundary_version,
            embedding=embedding,
            entry_id=entry_id,
            metadata=extra,
        )
        if not record.source:
            raise MemoryBoundaryError("promoted record requires a non-empty source")
        return record.to_entry()

    # ------------------------------------------------------------------
    # Persistence orchestration (semantics boundary-owned, mechanics provider-owned)
    # ------------------------------------------------------------------

    def persist(
        self,
        entry: MemoryEntry,
        pipeline: MemoryWritePipeline,
        *,
        continuity_class: MemoryContinuityClass | None = None,
    ) -> PersistenceFacts:
        """
        Orchestrate persistence of a promoted entry through a provider.

        Lifecycle semantics are boundary-owned: the record's state moves to
        ``PERSISTENT`` and the persistence timestamp is stamped *before* the
        provider mechanics are invoked.  Provider mechanics run through
        :class:`~chorais.memory.write_pipeline.MemoryWritePipeline` — the sole
        runtime caller of ``backend.write`` — so policy, capability and size
        governance remain uniform (ADR-0113, Principle 8; PF-MEM-003).

        Parameters
        ----------
        entry:
            A boundary-promoted entry (must carry execution carriage).
        pipeline:
            The write pipeline bound to the target provider.
        continuity_class:
            Optional continuity class declared for this persistence
            (ADR-0113, Principle 9).

        Returns
        -------
        PersistenceFacts
            Governance-facing facts about the persistence.

        Raises
        ------
        MemoryCarriageError
            If the entry carries no execution-unique identity.
        """
        carriage = read_carriage(entry)
        if not carriage.get(META_EXECUTION_ID):
            raise MemoryCarriageError(
                f"persist: entry {entry.id!r} has no execution carriage; "
                "promote through the boundary first (ADR-0111)"
            )
        now = self._clock()
        transitions = list(_decode_transitions(carriage.get(META_LIFECYCLE_TRANSITIONS)))
        persisted = self._restamp(
            entry,
            {
                META_LIFECYCLE_STATE: MemoryLifecycleState.PERSISTENT.value,
                META_PERSISTED_AT: now.isoformat(),
                META_BOUNDARY_VERSION: self._boundary_version,
                **(
                    {META_PREFIX + "continuity_class": continuity_class.value}
                    if continuity_class is not None
                    else {}
                ),
            },
            extra_transitions=transitions,
        )
        pipeline.write(persisted)
        correlation = carriage.get(META_CORRELATION_ID)
        return PersistenceFacts(
            entry_id=persisted.id,
            provider_backend=pipeline.config.backend_name,
            persisted_at=now,
            lifecycle_state=MemoryLifecycleState.PERSISTENT,
            continuity_class=continuity_class,
            execution_id=str(carriage[META_EXECUTION_ID]),
            correlation_id=str(correlation) if correlation is not None else None,
        )

    # ------------------------------------------------------------------
    # Restoration and recovery (provider → execution re-entry)
    # ------------------------------------------------------------------

    def restore(self, entry: MemoryEntry) -> CanonicalMemoryRecord:
        """
        Restore a single provider record back into the canonical execution view.

        The provider record is translated inbound, carriage is validated, the
        ``RESTORED`` transition is recorded and the restoration timestamp is
        stamped.  Provider Memory is the sole authoritative source; nothing is
        restored from execution-private state (ADR-0113, Principle 4).

        Raises
        ------
        MemoryCarriageError
            If the entry carries no execution-unique identity.
        """
        record = CanonicalMemoryRecord.from_entry(entry, boundary_version=self._boundary_version)
        now = self._clock()
        restored = record.transitions + (
            LifecycleTransitionEvent(
                transition=MemoryLifecycleTransition.RESTORED,
                at=now,
                detail=f"restored from provider record {entry.id!r}",
            ),
        )
        return self._with_restored(record, now, entry.id)

    def recover(
        self,
        entries: Iterable[MemoryEntry],
        *,
        initiated_by: str = "boundary",
    ) -> tuple[tuple[CanonicalMemoryRecord, ...], dict[str, Any]]:
        """
        Recover a set of provider records into canonical execution records.

        Recovery is boundary-owned (ADR-0113, Principle 4).  Every record is
        validated for carriage and lifecycle integrity; records failing
        validation are reported in the recovery facts and are **not** silently
        dropped (loud failure).  The ``RECOVERED`` transition is recorded on
        each successfully recovered record.

        Returns
        -------
        tuple
            ``(records, facts)`` where *records* are canonical records and
            *facts* is a governance-facing recovery summary (attribution,
            counts, rejected record ids with reasons).
        """
        recovered: list[CanonicalMemoryRecord] = []
        rejected: list[dict[str, Any]] = []
        now = self._clock()
        for entry in entries:
            try:
                record = CanonicalMemoryRecord.from_entry(
                    entry, boundary_version=self._boundary_version
                )
            except (MemoryCarriageError, MemoryLifecycleError) as exc:
                rejected.append({"entry_id": entry.id, "reason": str(exc)})
                continue
            transitions = record.transitions + (
                LifecycleTransitionEvent(
                    transition=MemoryLifecycleTransition.RECOVERED,
                    at=now,
                    detail=f"recovered by {initiated_by} from provider record {entry.id!r}",
                ),
            )
            record = CanonicalMemoryRecord(
                text=record.text,
                source=record.source,
                timestamp=record.timestamp,
                execution_id=record.execution_id,
                correlation_id=record.correlation_id,
                persona=record.persona,
                scena=record.scena,
                lifecycle_state=record.lifecycle_state,
                transitions=transitions,
                replay_sequence=record.replay_sequence,
                replay_input=record.replay_input,
                retention_hint=record.retention_hint,
                continuity_class=record.continuity_class,
                boundary_version=self._boundary_version,
                persisted_at=record.persisted_at,
                restored_at=now,
                embedding=record.embedding,
                entry_id=record.entry_id,
                metadata=record.metadata,
            )
            recovered.append(record)
        facts: dict[str, Any] = {
            "recovered": len(recovered),
            "rejected": len(rejected),
            "rejected_records": rejected,
            "initiated_by": initiated_by,
            "recovered_at": now.isoformat(),
            "attribution": {
                "source": "provider-memory",
                "boundary_version": self._boundary_version,
            },
        }
        return tuple(recovered), facts

    # ------------------------------------------------------------------
    # Replay support (deterministic reconstruction by selection)
    # ------------------------------------------------------------------

    def capture_replay_inputs(
        self,
        entries: Sequence[MemoryEntry],
        *,
        correlation_id: str,
    ) -> ReplayPlan:
        """
        Capture a deterministic replay plan for *correlation_id*.

        Selection is keyed on replay-deterministic identity (ADR-0111): all
        provider entries whose ``chorais.correlation_id`` matches are selected,
        ordered deterministically by ``(replay_sequence, timestamp, id)``.
        The plan is a fact about which records a replay will see — it contains
        no private execution state (ADR-0113, Principle 3).

        Raises
        ------
        MemoryReplayError
            If *correlation_id* is empty or no entries carry it.
        """
        if not correlation_id:
            raise MemoryReplayError("capture_replay_inputs: correlation_id is required")
        selected = self.select_for_replay(entries, correlation_id=correlation_id)
        if not selected:
            raise MemoryReplayError(
                f"capture_replay_inputs: no provider records carry "
                f"correlation_id {correlation_id!r}; replay cannot be planned"
            )
        return ReplayPlan(
            correlation_id=correlation_id,
            selected_ids=tuple(item.id for item in selected),
            captured_at=self._clock(),
        )

    def select_for_replay(
        self,
        entries: Iterable[MemoryEntry],
        *,
        correlation_id: str,
    ) -> tuple[MemoryEntry, ...]:
        """
        Deterministically select the records visible to a replay of *correlation_id*.

        Ordering is fully deterministic: ``(replay_sequence, timestamp, id)``.
        Records without matching correlation identity are never selected.
        """
        if not correlation_id:
            raise MemoryReplayError("select_for_replay: correlation_id is required")
        matches = [
            entry
            for entry in entries
            if entry.metadata.get(META_CORRELATION_ID) == correlation_id
        ]
        matches.sort(
            key=lambda e: (
                e.metadata.get(META_REPLAY_SEQUENCE, 0),
                e.timestamp.isoformat(),
                e.id,
            )
        )
        return tuple(matches)

    def validate_replay(
        self,
        plan: ReplayPlan,
        replayed: Sequence[MemoryEntry],
        *,
        expected_execution_id: str | None = None,
    ) -> ReplayValidation:
        """
        Validate a replayed selection against its plan — identity continuity.

        Replay validation checks **identity continuity**, not content
        equality: the replayed records must carry the plan's correlation
        identity in the plan's order.  When *expected_execution_id* is
        supplied, the original execution-unique identity is also compared
        (a replay performed by a *different* execution legitimately carries a
        different execution id — the mismatch is reported as a fact, not a
        failure).

        Raises
        ------
        MemoryReplayError
            If the replayed selection is empty.
        """
        if not replayed:
            raise MemoryReplayError(
                "validate_replay: replayed selection is empty; "
                "replay reconstructed nothing"
            )
        replayed_ids = tuple(item.id for item in replayed)
        correlation_match = all(
            item.metadata.get(META_CORRELATION_ID) == plan.correlation_id
            for item in replayed
        )
        if expected_execution_id is not None:
            execution_ids = {
                str(item.metadata.get(META_EXECUTION_ID)) for item in replayed
            }
            execution_match = execution_ids == {expected_execution_id}
        else:
            execution_match = True
        continuous = (
            replayed_ids == plan.selected_ids
            and correlation_match
        )
        return ReplayValidation(
            correlation_id=plan.correlation_id,
            plan_ids=plan.selected_ids,
            replayed_ids=replayed_ids,
            identity_continuous=continuous,
            execution_id_match=execution_match,
            correlation_id_match=correlation_match,
        )

    # ------------------------------------------------------------------
    # Lifecycle semantics: revocation / deletion / expiration (ADR-0113 P6, P7)
    # ------------------------------------------------------------------

    def revoke(self, entry: MemoryEntry, *, initiated_by: str) -> CanonicalMemoryRecord:
        """
        Revoke access to *entry* — withdraw access; **not** deletion.

        Revocation is recorded as a lifecycle transition with attribution.
        The record and its content continue to exist (ADR-0113, Principle 6:
        Revocation ≠ Deletion ≠ Expiration).
        """
        record = CanonicalMemoryRecord.from_entry(entry, boundary_version=self._boundary_version)
        now = self._clock()
        transitions = record.transitions + (
            LifecycleTransitionEvent(
                transition=MemoryLifecycleTransition.RECLAIMED,
                at=now,
                detail=f"access revoked by {initiated_by} (revocation is not deletion)",
            ),
        )
        return self._derive(record, transitions=transitions)

    def record_deletion(
        self,
        entry: MemoryEntry,
        *,
        initiated_by: str,
    ) -> CanonicalMemoryRecord:
        """
        Record deletion of *entry* as a tombstone with deletion-fact provenance.

        Deleted data remains deleted; deletion-fact provenance survives
        (ADR-0113, Principle 7).  The tombstone retains **no deleted content**:
        its text is a fixed marker, and the provenance fact records that the
        record existed, that deletion occurred, who initiated it and when.

        The tombstone lifecycle state is ``DELETED``.
        """
        now = self._clock()
        fact = DeletionFact(
            deleted_at=now,
            initiated_by=initiated_by,
            entry_id=entry.id,
        )
        provenance = entry.metadata.get(META_DELETION_PROVENANCE)
        if isinstance(provenance, Mapping) and provenance.get("existed"):
            raise MemoryLifecycleError(
                f"entry {entry.id!r} is already a deletion tombstone; "
                "deletion is not repeatable"
            )
        record = CanonicalMemoryRecord.from_entry(entry, boundary_version=self._boundary_version)
        transitions = record.transitions + (
            LifecycleTransitionEvent(
                transition=MemoryLifecycleTransition.RECLAIMED,
                at=now,
                detail=f"deleted by {initiated_by}; deletion-fact provenance retained",
            ),
        )
        tombstone = CanonicalMemoryRecord(
            text="<deleted>",
            source="memory_boundary",
            timestamp=now,
            execution_id=record.execution_id,
            correlation_id=record.correlation_id,
            persona=record.persona,
            scena=record.scena,
            lifecycle_state=MemoryLifecycleState.DELETED,
            transitions=transitions,
            replay_sequence=record.replay_sequence,
            replay_input=False,
            retention_hint=record.retention_hint,
            continuity_class=record.continuity_class,
            boundary_version=self._boundary_version,
            persisted_at=record.persisted_at,
            embedding=None,
            entry_id=record.entry_id,
            metadata={**dict(record.metadata), META_DELETION_PROVENANCE: fact.to_dict()},
        )
        return tombstone

    # ------------------------------------------------------------------
    # Governance-facing facts (facts, not verdicts — ECOS-E:11 commission)
    # ------------------------------------------------------------------

    def governance_facts(
        self,
        records: Iterable[CanonicalMemoryRecord],
    ) -> dict[str, Any]:
        """
        Produce governance-facing metadata for *records* — facts, not verdicts.

        Emits identity, replay, persistence, continuity and lifecycle metadata
        suitable for future governance evaluation (ECOS-E:11 "Governance
        Surface Preparation").  No verification, maturity, compliance or trust
        determination is performed here.
        """
        items = list(records)
        identity_facts: list[dict[str, Any]] = []
        lifecycle_counts: dict[str, int] = {}
        replay_capable = 0
        persisted = 0
        continuity: dict[str, int] = {}
        for record in items:
            identity_facts.append(
                {
                    "entry_id": record.entry_id,
                    "execution_id": record.execution_id,
                    "correlation_id": record.correlation_id,
                    "persona": record.persona,
                    "scena": record.scena,
                }
            )
            state = record.lifecycle_state.value
            lifecycle_counts[state] = lifecycle_counts.get(state, 0) + 1
            if record.correlation_id is not None:
                replay_capable += 1
            if record.persisted_at is not None:
                persisted += 1
            if record.continuity_class is not None:
                cc = record.continuity_class.value
                continuity[cc] = continuity.get(cc, 0) + 1
        return {
            "boundary_version": self._boundary_version,
            "record_count": len(items),
            "identity": identity_facts,
            "lifecycle_states": lifecycle_counts,
            "lifecycle_transitions": sorted(
                {
                    t.transition.value
                    for record in items
                    for t in record.transitions
                }
            ),
            "replay": {
                "records_with_deterministic_identity": replay_capable,
                "replay_survivable_inputs_present": (
                    replay_capable == len(items) and len(items) > 0
                ),
                "note": (
                    "replay-survivability is a derived property: identity "
                    "carriage + boundary selection + provider durability "
                    "(ADR-0114 Determination 6). This flag reports carriage "
                    "inputs only."
                ),
            },
            "persistence": {
                "records_persisted": persisted,
            },
            "continuity_classes_declared": continuity,
        }

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    def _restamp(
        self,
        entry: MemoryEntry,
        stamps: Mapping[str, Any],
        *,
        extra_transitions: Sequence[LifecycleTransitionEvent] = (),
    ) -> MemoryEntry:
        """Return a copy of *entry* with additional reserved-key stamps applied."""
        merged = dict(entry.metadata)
        merged.update(stamps)
        if extra_transitions:
            merged[META_LIFECYCLE_TRANSITIONS] = [
                t.to_dict() for t in extra_transitions
            ]
        return MemoryEntry(
            id=entry.id,
            text=entry.text,
            source=entry.source,
            timestamp=entry.timestamp,
            embedding=entry.embedding,
            metadata=merged,
        )

    def _derive(
        self,
        record: CanonicalMemoryRecord,
        *,
        transitions: tuple[LifecycleTransitionEvent, ...],
    ) -> CanonicalMemoryRecord:
        return CanonicalMemoryRecord(
            text=record.text,
            source=record.source,
            timestamp=record.timestamp,
            execution_id=record.execution_id,
            correlation_id=record.correlation_id,
            persona=record.persona,
            scena=record.scena,
            lifecycle_state=record.lifecycle_state,
            transitions=transitions,
            replay_sequence=record.replay_sequence,
            replay_input=record.replay_input,
            retention_hint=record.retention_hint,
            continuity_class=record.continuity_class,
            boundary_version=self._boundary_version,
            persisted_at=record.persisted_at,
            restored_at=record.restored_at,
            embedding=record.embedding,
            entry_id=record.entry_id,
            metadata=record.metadata,
        )

    def _with_restored(
        self,
        record: CanonicalMemoryRecord,
        now: datetime,
        entry_id: str,
    ) -> CanonicalMemoryRecord:
        restored = record.transitions + (
            LifecycleTransitionEvent(
                transition=MemoryLifecycleTransition.RESTORED,
                at=now,
                detail=f"restored from provider record {entry_id!r}",
            ),
        )
        return CanonicalMemoryRecord(
            text=record.text,
            source=record.source,
            timestamp=record.timestamp,
            execution_id=record.execution_id,
            correlation_id=record.correlation_id,
            persona=record.persona,
            scena=record.scena,
            lifecycle_state=record.lifecycle_state,
            transitions=restored,
            replay_sequence=record.replay_sequence,
            replay_input=record.replay_input,
            retention_hint=record.retention_hint,
            continuity_class=record.continuity_class,
            boundary_version=self._boundary_version,
            persisted_at=record.persisted_at,
            restored_at=now,
            embedding=record.embedding,
            entry_id=record.entry_id,
            metadata=record.metadata,
        )


# ── Derived replay-survivability assessment (ADR-0114 Determination 6) ───────


def assess_replay_survivability(
    records: Iterable[CanonicalMemoryRecord],
    *,
    provider_capabilities: Mapping[str, Any] | None = None,
) -> dict[str, Any]:
    """
    Assess the derived ``replay-survivable`` property — producing facts, not verdicts.

    Replay-survivability is **derived, never declared** (ADR-0114
    Determination 6): it is the outcome of identity carriage + boundary
    selection + provider durability.  This helper reports the three inputs so
    future governance evaluation can weigh them; it does not assign
    verification states or maturity levels.

    Returns
    -------
    dict
        Facts: carriage inputs present per record, boundary selection
        availability, and the provider durability declarations relevant to
        replay (taken from the provider's ``capabilities()`` — declarations,
        not verified claims).
    """
    items = list(records)
    carriage_inputs = [
        {
            "entry_id": record.entry_id,
            "execution_id_present": bool(record.execution_id),
            "correlation_id_present": record.correlation_id is not None,
            "replay_sequence_present": record.replay_sequence is not None,
        }
        for record in items
    ]
    all_carriage = bool(items) and all(
        row["execution_id_present"] and row["correlation_id_present"]
        for row in carriage_inputs
    )
    durability_declarations: dict[str, Any] = {}
    if provider_capabilities is not None:
        for key in ("supports_write", "supports_json_crud", "supports_vector_search"):
            if key in provider_capabilities:
                durability_declarations[key] = provider_capabilities[key]
        cc = provider_capabilities.get("continuity_class")
        if cc is not None:
            durability_declarations["continuity_class"] = cc
    return {
        "derived_property": REPLAY_SURVIVABLE,
        "records_assessed": len(items),
        "carriage_inputs": carriage_inputs,
        "identity_carriage_inputs_present": all_carriage,
        "boundary_selection": "available" if all_carriage else "unavailable",
        "provider_durability_declarations": durability_declarations,
        "note": (
            "This assessment reports inputs as facts. It assigns no "
            "verification state and no maturity level; replay-survivability "
            "remains a derived property under ADR-0114."
        ),
    }


# ── Public surface ───────────────────────────────────────────────────────────

__all__ = [
    # Errors
    "MemoryBoundaryError",
    "MemoryCarriageError",
    "MemoryLifecycleError",
    "MemoryReplayError",
    # Lifecycle model
    "CANONICAL_LIFECYCLE_STATES",
    "LifecycleTransitionEvent",
    "MemoryContinuityClass",
    "MemoryLifecycleState",
    "MemoryLifecycleTransition",
    "REPLAY_SURVIVABLE",
    # Identity carriage
    "ExecutionIdentity",
    "read_carriage",
    "RESERVED_METADATA_KEYS",
    "is_reserved_key",
    "META_BOUNDARY_VERSION",
    "META_CORRELATION_ID",
    "META_DELETION_PROVENANCE",
    "META_EXECUTION_ID",
    "META_LIFECYCLE_STATE",
    "META_LIFECYCLE_TRANSITIONS",
    "META_PERSISTED_AT",
    "META_PERSONA",
    "META_PREFIX",
    "META_REPLAY_INPUT",
    "META_REPLAY_SEQUENCE",
    "META_RESTORED_AT",
    "META_RETENTION_HINT",
    "META_SCENA",
    # Canonical record
    "CanonicalMemoryRecord",
    # Replay
    "ReplayPlan",
    "ReplayValidation",
    # Facts
    "DeletionFact",
    "PersistenceFacts",
    # The boundary
    "MemoryBoundary",
    # Derived assessment
    "assess_replay_survivability",
]
