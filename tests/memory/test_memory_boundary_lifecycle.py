"""
ECOS-E:11 lifecycle tests (ADR-0113 realisation — LF-1..LF-5).

Covers: canonical lifecycle states and non-state transitions, lifecycle state
persistence through a provider, recovery, replay under lifecycle constraints,
and the Revocation / Deletion / Expiration distinction with deletion-fact
provenance.
"""

from __future__ import annotations

from datetime import datetime, timezone

import pytest

from chorais.memory.boundary import (
    META_DELETION_PROVENANCE,
    META_LIFECYCLE_STATE,
    CanonicalMemoryRecord,
    DeletionFact,
    ExecutionIdentity,
    LifecycleTransitionEvent,
    MemoryBoundary,
    MemoryContinuityClass,
    MemoryLifecycleError,
    MemoryLifecycleState,
    MemoryLifecycleTransition,
    MemoryReplayError,
    read_carriage,
)
from chorais.memory.models import MemoryEntry, MemoryWriteEntry
from chorais.memory.write_pipeline import MemoryWritePipeline
from tests.memory.file_persistent_memory_provider import FilePersistentMemoryProvider

FROZEN_CLOCK = datetime(2026, 11, 6, 12, 0, 0, tzinfo=timezone.utc)
LATER_CLOCK = datetime(2026, 11, 6, 12, 0, 5, tzinfo=timezone.utc)


def _identity(execution_id: str, correlation_id: str | None = None) -> ExecutionIdentity:
    return ExecutionIdentity(execution_id=execution_id, correlation_id=correlation_id)


def _boundary(clock: datetime = FROZEN_CLOCK) -> MemoryBoundary:
    return MemoryBoundary(clock=lambda: clock)


def _promote_and_persist(boundary: MemoryBoundary, provider, entry_id: str, correlation_id=None):
    entry = boundary.promote(
        MemoryWriteEntry(text=f"lifecycle record {entry_id}"),
        _identity("exec-L", correlation_id),
        entry_id=entry_id,
        continuity_class=MemoryContinuityClass.RESTART_SURVIVABLE,
    )
    boundary.persist(entry, MemoryWritePipeline(provider))
    return entry


def test_canonical_states_exclude_hibernation_and_transitions_are_not_states():
    # Hibernated is an Execution Memory facility state, invalid on canonical records.
    with pytest.raises(MemoryLifecycleError, match="Execution Memory facility state"):
        CanonicalMemoryRecord(
            text="hibernated",
            source="execution",
            timestamp=FROZEN_CLOCK,
            execution_id="exec-h",
            entry_id="memory:h:1",
            lifecycle_state=MemoryLifecycleState.HIBERNATED,
        )


def test_lifecycle_state_persists_through_provider(tmp_path):
    """LF-2: lifecycle state survives persistence."""
    provider = FilePersistentMemoryProvider(tmp_path / "root")
    boundary = _boundary()
    _promote_and_persist(boundary, provider, "memory:lf:1", correlation_id="corr-lf")

    fresh = FilePersistentMemoryProvider(tmp_path / "root")
    loaded = fresh.retrieve("memory", top_k=10)
    carriage = read_carriage(loaded[0])
    assert carriage[META_LIFECYCLE_STATE] == "persistent"


def test_lifecycle_recovery_records_recovered_transition(tmp_path):
    """LF-3: recovery validates carriage and records the transition."""
    provider = FilePersistentMemoryProvider(tmp_path / "root")
    boundary = _boundary()
    _promote_and_persist(boundary, provider, "memory:lf:2")

    fresh = FilePersistentMemoryProvider(tmp_path / "root")
    records, facts = _boundary(LATER_CLOCK).recover(fresh.retrieve("memory", top_k=10))
    assert facts["recovered"] == 1
    record = records[0]
    names = [t.transition.value for t in record.transitions]
    assert names == ["promoted", "recovered"]
    assert MemoryLifecycleTransition.RECOVERED in {
        t.transition for t in record.transitions
    }


def test_recovery_rejects_carriageless_records_loudly(tmp_path):
    """Recovery never silently drops a record that fails validation."""
    provider = FilePersistentMemoryProvider(tmp_path / "root")
    boundary = _boundary()
    _promote_and_persist(boundary, provider, "memory:lf:3")
    # Inject a naked (carriage-less) record directly at the provider to stand
    # for legacy or corrupted persisted data.
    provider.write(
        MemoryEntry(
            id="memory:legacy",
            text="legacy naked record",
            source="legacy",
            timestamp=FROZEN_CLOCK,
        )
    )
    records, facts = boundary.recover(provider.retrieve("memory", top_k=10))
    assert len(records) == 1
    assert facts["rejected"] == 1
    assert facts["rejected_records"][0]["entry_id"] == "memory:legacy"


def test_replay_selects_only_matching_correlation_identity(tmp_path):
    """LF-4: replay under lifecycle constraints — deterministic selection."""
    provider = FilePersistentMemoryProvider(tmp_path / "root")
    boundary = _boundary()

    e1 = boundary.promote(
        MemoryWriteEntry(text="run one input"),
        _identity("exec-R1", "corr-r"),
        entry_id="memory:r:1",
        replay_sequence=1,
    )
    e2 = boundary.promote(
        MemoryWriteEntry(text="run one input two"),
        _identity("exec-R1", "corr-r"),
        entry_id="memory:r:2",
        replay_sequence=2,
    )
    e3 = boundary.promote(
        MemoryWriteEntry(text="unrelated run"),
        _identity("exec-R2", "corr-other"),
        entry_id="memory:r:3",
        replay_sequence=1,
    )
    pipeline = MemoryWritePipeline(provider)
    for entry in (e1, e2, e3):
        boundary.persist(entry, pipeline)

    stored = provider.retrieve("memory", top_k=10)
    selected = boundary.select_for_replay(stored, correlation_id="corr-r")
    assert [e.id for e in selected] == ["memory:r:1", "memory:r:2"]

    plan = boundary.capture_replay_inputs(stored, correlation_id="corr-r")
    validation = boundary.validate_replay(plan, selected)
    assert validation.identity_continuous is True


def test_replay_validation_detects_identity_discontinuity(tmp_path):
    provider = FilePersistentMemoryProvider(tmp_path / "root")
    boundary = _boundary()
    e1 = boundary.promote(
        MemoryWriteEntry(text="one"),
        _identity("exec-V", "corr-v"),
        entry_id="memory:v:1",
        replay_sequence=1,
    )
    e2 = boundary.promote(
        MemoryWriteEntry(text="two"),
        _identity("exec-V", "corr-v"),
        entry_id="memory:v:2",
        replay_sequence=2,
    )
    pipeline = MemoryWritePipeline(provider)
    boundary.persist(e1, pipeline)
    boundary.persist(e2, pipeline)
    stored = provider.retrieve("memory", top_k=10)
    plan = boundary.capture_replay_inputs(stored, correlation_id="corr-v")

    # A replay that sees only a subset is not identity-continuous.
    subset = boundary.select_for_replay(stored, correlation_id="corr-v")[:1]
    validation = boundary.validate_replay(plan, subset)
    assert validation.identity_continuous is False

    with pytest.raises(MemoryReplayError, match="replayed selection is empty"):
        boundary.validate_replay(plan, [])


def test_revocation_is_not_deletion(tmp_path):
    """ADR-0113 Principle 6: Revocation ≠ Deletion ≠ Expiration."""
    provider = FilePersistentMemoryProvider(tmp_path / "root")
    boundary = _boundary()
    _promote_and_persist(boundary, provider, "memory:rev:1")

    stored = provider.retrieve("memory", top_k=10)[0]
    revoked = boundary.revoke(stored, initiated_by="persona-owner")
    # The record and its content continue to exist after revocation.
    assert revoked.text != "<deleted>"
    assert revoked.lifecycle_state is not MemoryLifecycleState.DELETED
    assert META_DELETION_PROVENANCE not in revoked.metadata


def test_deletion_produces_tombstone_with_provenance_not_content(tmp_path):
    """ADR-0113 Principle 7: deletion-fact provenance survives; content does not."""
    provider = FilePersistentMemoryProvider(tmp_path / "root")
    boundary = _boundary()
    original = _promote_and_persist(boundary, provider, "memory:del:1", correlation_id="corr-del")
    original_text = original.text

    stored = provider.retrieve("memory", top_k=10)[0]
    tombstone = boundary.record_deletion(stored, initiated_by="persona-owner")

    assert tombstone.lifecycle_state is MemoryLifecycleState.DELETED
    assert tombstone.text == "<deleted>"
    assert tombstone.text != original_text
    fact = tombstone.metadata[META_DELETION_PROVENANCE]
    assert isinstance(fact, dict)
    assert fact["existed"] is True
    assert fact["initiated_by"] == "persona-owner"
    assert fact["content_retained"] is False
    assert fact["entry_id"] == "memory:del:1"
    # Provenance is structured and serialisable.
    assert DeletionFact(
        deleted_at=datetime.fromisoformat(fact["deleted_at"]),
        initiated_by=fact["initiated_by"],
        entry_id=fact["entry_id"],
    ).to_dict()["existed"] is True


def test_deletion_is_not_repeatable(tmp_path):
    provider = FilePersistentMemoryProvider(tmp_path / "root")
    boundary = _boundary()
    _promote_and_persist(boundary, provider, "memory:del:2")
    stored = provider.retrieve("memory", top_k=10)[0]
    tombstone = boundary.record_deletion(stored, initiated_by="owner")
    with pytest.raises(MemoryLifecycleError, match="not repeatable"):
        boundary.record_deletion(
            tombstone.to_entry() if tombstone.entry_id else stored,
            initiated_by="owner",
        )


def test_promoted_transition_is_recorded_not_a_state(tmp_path):
    """Transitions are events (ADR-0113 Principle 1) — PROMOTED never a state."""
    boundary = _boundary()
    entry = boundary.promote(
        MemoryWriteEntry(text="transition event"),
        _identity("exec-T"),
        entry_id="memory:t:1",
    )
    carriage = read_carriage(entry)
    assert carriage[META_LIFECYCLE_STATE] == "ephemeral"
    transitions = carriage["chorais.lifecycle_transitions"]
    assert transitions[0]["transition"] == MemoryLifecycleTransition.PROMOTED.value
    assert isinstance(transitions[0], dict)  # recorded event, not a state value
    events = [LifecycleTransitionEvent.from_dict(t) for t in transitions]
    assert events[0].transition is MemoryLifecycleTransition.PROMOTED
