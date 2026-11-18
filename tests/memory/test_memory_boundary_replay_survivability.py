"""
ECOS-E:11 principal replay-survivability test sequence.

Proves the commission's required sequence using only persisted state:

    Execution A
      -> boundary-promoted memory writes (identity carriage stamped)
      -> persist through FilePersistentMemoryProvider
      -> process terminates (provider instance discarded, fresh one rebuilt
         from the same persisted root)
      -> memory restored through the Memory Boundary
      -> replay executed (deterministic reconstruction by selection)
      -> identity continuity verified

Also demonstrates the E11-3 ownership separation explicitly: the provider
receives only context-free ``MemoryEntry`` payloads; no execution-context
object ever crosses the membrane.
"""

from __future__ import annotations

import json
from datetime import datetime, timezone

import pytest

from chorais.memory.backend import assert_backend_conformance
from chorais.memory.boundary import (
    META_CORRELATION_ID,
    META_EXECUTION_ID,
    META_LIFECYCLE_STATE,
    META_PERSISTED_AT,
    META_REPLAY_SEQUENCE,
    MemoryBoundary,
    MemoryContinuityClass,
    ExecutionIdentity,
    assess_replay_survivability,
    read_carriage,
)
from chorais.memory.models import MemoryEntry, MemoryWriteEntry
from chorais.memory.write_pipeline import MemoryWriteConfig, MemoryWritePipeline
from tests.memory.file_persistent_memory_provider import FilePersistentMemoryProvider


FROZEN_CLOCK = datetime(2026, 11, 6, 12, 0, 0, tzinfo=timezone.utc)
FROZEN_CLOCK_LATER = datetime(2026, 11, 6, 12, 0, 1, tzinfo=timezone.utc)


def _identity_a(correlation_id: str) -> ExecutionIdentity:
    return ExecutionIdentity(
        execution_id="exec-A-0001",
        correlation_id=correlation_id,
        persona="analyst@1.0",
        scena="replay-demo@1.0",
    )


def _build_boundary(clock: datetime) -> MemoryBoundary:
    return MemoryBoundary(clock=lambda: clock)


def test_principal_replay_survivability_sequence(tmp_path):
    """The commission's principal sequence, end to end, using only persisted state."""
    root = tmp_path / "provider-root"
    correlation_id = "corr-e11-principal"

    # ---- Phase 1: Execution A promotes and persists -------------------------
    boundary_a = _build_boundary(FROZEN_CLOCK)
    identity_a = _identity_a(correlation_id)
    provider_a = FilePersistentMemoryProvider(root)
    assert_backend_conformance(provider_a)
    pipeline_a = MemoryWritePipeline(
        provider_a, MemoryWriteConfig(backend_name="file_persistent_test")
    )

    promoted: list[MemoryEntry] = []
    for seq, text in enumerate(
        [
            "Execution A observed: user prefers concise answers.",
            "Execution A observed: deployment target is eu-west.",
            "Execution A observed: retry budget is 3 attempts.",
        ],
        start=1,
    ):
        entry = boundary_a.promote(
            MemoryWriteEntry(text=text),
            identity_a,
            entry_id=f"memory:{seq}",
            replay_sequence=seq,
            continuity_class=MemoryContinuityClass.RESTART_SURVIVABLE,
        )
        facts = boundary_a.persist(entry, pipeline_a)
        promoted.append(entry)
        assert facts.lifecycle_state.value == "persistent"
        assert facts.provider_backend == "file_persistent_test"
        assert facts.execution_id == "exec-A-0001"

    plan = boundary_a.capture_replay_inputs(
        list(provider_a.retrieve("memory", top_k=10)), correlation_id=correlation_id
    )
    assert plan.selected_ids == ("memory:1", "memory:2", "memory:3")
    assert plan.deterministic is True

    # ---- Phase 2: process termination ---------------------------------------
    # The Execution A runtime objects are discarded; only the file store remains.
    del provider_a, pipeline_a, boundary_a, promoted

    # ---- Phase 3: process recreated; restore from persisted state -----------
    boundary_b = _build_boundary(FROZEN_CLOCK_LATER)
    provider_b = FilePersistentMemoryProvider(root)
    persisted_entries = provider_b.retrieve("memory", top_k=10)
    assert len(persisted_entries) == 3

    restored, recovery_facts = boundary_b.recover(persisted_entries, initiated_by="exec-B")
    assert recovery_facts["recovered"] == 3
    assert recovery_facts["rejected"] == 0
    assert recovery_facts["attribution"]["source"] == "provider-memory"
    for record in restored:
        assert record.execution_id == "exec-A-0001"
        assert record.correlation_id == correlation_id
        assert record.lifecycle_state.value == "persistent"
        assert record.persisted_at is not None
        assert record.restored_at == FROZEN_CLOCK_LATER
        transition_names = [t.transition.value for t in record.transitions]
        assert transition_names == ["promoted", "recovered"]

    # ---- Phase 4: replay executed; identity continuity verified -------------
    replayed = boundary_b.select_for_replay(persisted_entries, correlation_id=correlation_id)
    assert [e.id for e in replayed] == list(plan.selected_ids)

    validation = boundary_b.validate_replay(plan, replayed)
    assert validation.identity_continuous is True
    assert validation.correlation_id_match is True
    assert validation.replayed_ids == plan.selected_ids

    # Replay-deterministic identity matches across the process boundary;
    # execution-unique identity of Execution A is preserved on the records.
    for entry in replayed:
        carriage = read_carriage(entry)
        assert carriage[META_CORRELATION_ID] == correlation_id
        assert carriage[META_EXECUTION_ID] == "exec-A-0001"
        assert carriage[META_LIFECYCLE_STATE] == "persistent"


def test_provider_receives_only_context_free_entries(tmp_path):
    """E11-3 ownership separation: no context object crosses the membrane."""
    root = tmp_path / "provider-root"
    boundary = _build_boundary(FROZEN_CLOCK)
    provider = FilePersistentMemoryProvider(root)

    class FakeContext:
        """Stands in for an ExecutionContext — must never reach the provider."""

        request_id = "exec-ctx-0001"
        correlation_id = "corr-ctx"
        persona_id = "p@1"
        cluster_id = "s@1"

    identity = ExecutionIdentity.from_context(FakeContext())
    entry = boundary.promote(
        MemoryWriteEntry(text="boundary absorbs execution context"),
        identity,
        entry_id="memory:ctx:1",
    )
    pipeline = MemoryWritePipeline(provider, MemoryWriteConfig(backend_name="file_persistent_test"))
    boundary.persist(entry, pipeline)

    store = json.loads((root / "memory.json").read_text(encoding="utf-8"))
    for raw in store["entries"].values():
        # The persisted payload must be pure MemoryEntry shape — no context keys.
        assert set(raw) == {"id", "text", "source", "timestamp", "embedding", "metadata"}
        assert "memory_state" not in json.dumps(raw)
        assert "ExecutionContext" not in json.dumps(raw)


def test_governance_facts_are_facts_not_verdicts(tmp_path):
    """Governance-facing metadata reports inputs; assigns no trust or maturity."""
    root = tmp_path / "provider-root"
    boundary = _build_boundary(FROZEN_CLOCK)
    provider = FilePersistentMemoryProvider(root)
    identity = _identity_a("corr-facts")
    entry = boundary.promote(
        MemoryWriteEntry(text="fact producer"),
        identity,
        entry_id="memory:facts:1",
        continuity_class=MemoryContinuityClass.RESTART_SURVIVABLE,
    )
    boundary.persist(entry, MemoryWritePipeline(provider))
    restored, _ = boundary.recover(provider.retrieve("memory", top_k=10))

    facts = boundary.governance_facts(restored)
    assert facts["record_count"] == 1
    assert facts["identity"][0]["execution_id"] == "exec-A-0001"
    assert facts["identity"][0]["correlation_id"] == "corr-facts"
    assert facts["lifecycle_states"] == {"persistent": 1}
    assert facts["persistence"]["records_persisted"] == 1
    assert facts["replay"]["records_with_deterministic_identity"] == 1
    assert facts["replay"]["replay_survivable_inputs_present"] is True
    # Facts, not verdicts: no trust/verification/maturity vocabulary appears.
    blob = json.dumps(facts)
    for forbidden in ("verified", "trusted", "maturity", "compliant"):
        assert forbidden not in blob

    assessment = assess_replay_survivability(
        restored, provider_capabilities=provider.capabilities()
    )
    assert assessment["derived_property"] == "replay-survivable"
    assert assessment["identity_carriage_inputs_present"] is True
    assert assessment["boundary_selection"] == "available"
    # Provider declarations are reported as declarations, never as verdicts.
    assert assessment["provider_durability_declarations"]["continuity_class"] == (
        "restart-survivable"
    )


def test_persistence_facts_are_recorded(tmp_path):
    root = tmp_path / "provider-root"
    boundary = _build_boundary(FROZEN_CLOCK)
    provider = FilePersistentMemoryProvider(root)
    entry = boundary.promote(
        MemoryWriteEntry(text="facts on persistence"),
        ExecutionIdentity(execution_id="exec-A-0002", correlation_id="corr-f2"),
        entry_id="memory:f2:1",
        replay_sequence=1,
    )
    facts = boundary.persist(
        entry, MemoryWritePipeline(provider), continuity_class=MemoryContinuityClass.RESTART_SURVIVABLE
    )
    assert facts.entry_id == "memory:f2:1"
    assert facts.persisted_at == FROZEN_CLOCK
    assert facts.lifecycle_state.value == "persistent"
    assert facts.continuity_class is MemoryContinuityClass.RESTART_SURVIVABLE
    assert facts.to_dict()["correlation_id"] == "corr-f2"

    stored = provider.retrieve("memory", top_k=10)[0]
    carriage = read_carriage(stored)
    assert META_PERSISTED_AT in carriage
    assert carriage[META_REPLAY_SEQUENCE] == 1


def test_replay_plan_fails_loudly_without_matching_identity(tmp_path):
    boundary = _build_boundary(FROZEN_CLOCK)
    provider = FilePersistentMemoryProvider(tmp_path / "provider-root")
    entry = boundary.promote(
        MemoryWriteEntry(text="no correlation carriage target"),
        ExecutionIdentity(execution_id="exec-A-0003"),
        entry_id="memory:f3:1",
    )
    boundary.persist(entry, MemoryWritePipeline(provider))
    entries = provider.retrieve("memory", top_k=10)

    with pytest.raises(Exception, match="no provider records carry"):
        boundary.capture_replay_inputs(entries, correlation_id="corr-missing")
