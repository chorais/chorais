"""
ECOS-E:11 identity carriage tests (ADR-0111 realisation — E11-1).

Covers: dual identity stamping at promotion, carriage round-trips through a
provider, reserved-key namespacing, restore-time carriage validation, and
caller rejection of reserved-prefixed metadata.
"""

from __future__ import annotations

from datetime import datetime, timezone

import pytest

from chorais.memory.boundary import (
    META_CORRELATION_ID,
    META_EXECUTION_ID,
    META_PERSONA,
    META_SCENA,
    RESERVED_METADATA_KEYS,
    CanonicalMemoryRecord,
    ExecutionIdentity,
    MemoryBoundary,
    MemoryCarriageError,
    MemoryEntry,
    read_carriage,
)
from chorais.memory.models import MemoryEntry, MemoryWriteEntry
from chorais.memory.write_pipeline import MemoryWritePipeline
from tests.memory.file_persistent_memory_provider import FilePersistentMemoryProvider

FROZEN_CLOCK = datetime(2026, 11, 6, 12, 0, 0, tzinfo=timezone.utc)


def _boundary() -> MemoryBoundary:
    return MemoryBoundary(clock=lambda: FROZEN_CLOCK)


def test_promotion_stamps_dual_identity():
    boundary = _boundary()
    identity = ExecutionIdentity(
        execution_id="exec-1",
        correlation_id="corr-1",
        persona="persona@1.0",
        scena="scena@1.0",
    )
    entry = boundary.promote(
        MemoryWriteEntry(text="carriage test"),
        identity,
        entry_id="memory:c:1",
    )
    carriage = read_carriage(entry)
    assert carriage[META_EXECUTION_ID] == "exec-1"
    assert carriage[META_CORRELATION_ID] == "corr-1"
    assert carriage[META_PERSONA] == "persona@1.0"
    assert carriage[META_SCENA] == "scena@1.0"
    assert set(carriage) <= RESERVED_METADATA_KEYS


def test_carriage_survives_write_read_persistence_round_trip(tmp_path):
    """ADR-0111: identity must survive write, read, persistence, recovery paths."""
    boundary = _boundary()
    provider = FilePersistentMemoryProvider(tmp_path / "root")
    identity = ExecutionIdentity(
        execution_id="exec-rt",
        correlation_id="corr-rt",
    )
    entry = boundary.promote(
        MemoryWriteEntry(text="round trip"),
        identity,
        entry_id="memory:rt:1",
        replay_sequence=7,
    )
    boundary.persist(entry, MemoryWritePipeline(provider))

    # A fresh provider instance reads only persisted state (process restart).
    fresh = FilePersistentMemoryProvider(tmp_path / "root")
    loaded = fresh.retrieve("memory", top_k=10)
    assert len(loaded) == 1
    carriage = read_carriage(loaded[0])
    assert carriage[META_EXECUTION_ID] == "exec-rt"
    assert carriage[META_CORRELATION_ID] == "corr-rt"


def test_restore_rejects_records_without_carriage():
    """Carriage failure is loud: a record without execution identity cannot re-enter."""
    boundary = _boundary()
    naked = MemoryEntry(
        id="memory:naked",
        text="no carriage",
        source="somewhere",
        timestamp=FROZEN_CLOCK,
    )
    with pytest.raises(MemoryCarriageError, match="arriage violation"):
        boundary.restore(naked)
    with pytest.raises(MemoryCarriageError, match="no execution carriage"):
        boundary.persist(naked, MemoryWritePipeline(FilePersistentMemoryProvider("/tmp/unused-e11")))


def test_execution_identity_requires_execution_unique_identity():
    with pytest.raises(MemoryCarriageError):
        ExecutionIdentity(execution_id="")
    with pytest.raises(MemoryCarriageError, match="request_id"):
        ExecutionIdentity.from_context(object())


def test_execution_identity_adapts_structurally_from_context():
    class RuntimeLikeContext:
        request_id = "req-42"
        correlation_id = "corr-42"
        persona_id = "p@1"
        cluster_id = "c@1"

    identity = ExecutionIdentity.from_context(RuntimeLikeContext())
    assert identity.execution_id == "req-42"
    assert identity.correlation_id == "corr-42"
    assert identity.persona == "p@1"
    assert identity.scena == "c@1"


def test_callers_cannot_write_reserved_metadata_keys():
    boundary = _boundary()
    with pytest.raises(MemoryCarriageError, match="boundary-reserved"):
        boundary.promote(
            MemoryWriteEntry(text="spoof attempt"),
            ExecutionIdentity(execution_id="exec-x"),
            entry_id="memory:x:1",
            metadata={META_EXECUTION_ID: "spoofed"},
        )


def test_user_metadata_rides_alongside_reserved_keys_and_round_trips(tmp_path):
    boundary = _boundary()
    provider = FilePersistentMemoryProvider(tmp_path / "root")
    entry = boundary.promote(
        MemoryWriteEntry(text="user metadata"),
        ExecutionIdentity(execution_id="exec-u", correlation_id="corr-u"),
        entry_id="memory:u:1",
        metadata={"owner": "analyst", "topic": "deployments"},
    )
    boundary.persist(entry, MemoryWritePipeline(provider))
    fresh = FilePersistentMemoryProvider(tmp_path / "root")
    record = boundary.restore(fresh.retrieve("memory", top_k=10)[0])
    assert record.metadata["owner"] == "analyst"
    assert record.metadata["topic"] == "deployments"
    assert record.execution_id == "exec-u"


def test_from_entry_rejects_unknown_lifecycle_state():
    boundary = _boundary()
    entry = boundary.promote(
        MemoryWriteEntry(text="bad state"),
        ExecutionIdentity(execution_id="exec-s"),
        entry_id="memory:s:1",
    )
    corrupted = MemoryEntry(
        id=entry.id,
        text=entry.text,
        source=entry.source,
        timestamp=entry.timestamp,
        embedding=entry.embedding,
        metadata={**dict(entry.metadata), "chorais.lifecycle_state": "megalithic"},
    )
    with pytest.raises(Exception, match="unrecognised lifecycle state"):
        CanonicalMemoryRecord.from_entry(corrupted)
