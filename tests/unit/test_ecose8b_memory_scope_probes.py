"""ECOS-E:8B — Memory Scope & Segmentation behavioural probe suite.

Work unit: ECOS-E-8B (Memory Scope & Segmentation). Tranche ECOS-E.
Classification: Assessment / Topology / Isolation — NO implementation
authority, NO runtime modification. These probes are assessment evidence
for assessment areas B-1…B-5 and hypotheses H-1…H-5 of the E:8B
commission; they exercise the E:8A-validated reference providers through
their existing (accepted) surfaces only.

"Execution" simulation model (deliberately minimal, matching runtime
reality): each execution resolves the same declared memory backend over
the same substrate, so separate backend instances over one substrate
represent concurrent/sequential executions of scena/persona flows.

Probe map:
- P-B1  cross-execution visibility (B-1 / H-1)      → is execution memory isolated?
- P-B2  same-scena-twice overwrite (B-1 / B-2)      → cross-execution mutation risk
- P-B3  namespace partitioning via declaration config (B-5 / NS)
- P-B4  stage-executor scope isolation (B-1 / B-5)  → the scope-carrying surface
- P-B5  implicit sharing without declaration (B-3 / H-2 / H-3)

Live services per E:8A Addendum A1 authority: Redis localhost:6379,
Qdrant localhost:6333. Fixture prefixes/collections are E:8B-disposable
(ECOS-E:8A-A2 fixture authority).
"""

from __future__ import annotations

import socket
import tempfile
import urllib.request
import uuid
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

import pytest

from chorais.memory.backends.qdrant_memory import QdrantMemoryBackend
from chorais.memory.backends.redis_memory import RedisMemoryBackend
from chorais.memory.backends.sqlite_memory import SQLiteMemoryBackend
from chorais.memory.models import MemoryEntry
from chorais.runtime.memory_adapter import InMemoryBackend

REPO_ROOT = Path(__file__).resolve().parents[2]

REDIS_HOST = "localhost"
REDIS_PORT = 6379
REDIS_PREFIX_A = "chorais-e8b-exec-a"
REDIS_PREFIX_B = "chorais-e8b-exec-b"
QDRANT_ENDPOINT = "http://localhost:6333"
QDRANT_COLLECTION_A = "chorais-e8b-col-a"
QDRANT_COLLECTION_B = "chorais-e8b-col-b"

T0 = datetime(2026, 11, 5, 12, 0, 0, tzinfo=timezone.utc)


# ---------------------------------------------------------------------------
# Environment guards (E:8A Addendum A1 live-validation authority)
# ---------------------------------------------------------------------------


def _redis_available() -> bool:
    try:
        sock = socket.create_connection((REDIS_HOST, REDIS_PORT), timeout=2)
    except OSError:
        return False
    sock.close()
    return True


def _qdrant_available() -> bool:
    try:
        with urllib.request.urlopen(f"{QDRANT_ENDPOINT}/collections", timeout=3) as resp:
            return resp.status == 200
    except OSError:
        return False


REDIS_LIVE = pytest.mark.skipif(
    not _redis_available(), reason="Redis not reachable at localhost:6379"
)
QDRANT_LIVE = pytest.mark.skipif(
    not _qdrant_available(), reason="Qdrant not reachable at localhost:6333"
)


def _entry(entry_id: str, text: str, minutes: int, source: str = "ecose8b") -> MemoryEntry:
    return MemoryEntry(
        id=entry_id,
        text=text,
        source=source,
        timestamp=T0 + timedelta(minutes=minutes),
        metadata={},
    )


def _clean_redis_prefixes() -> None:
    import redis

    client = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, decode_responses=True)
    keys = list(client.scan_iter(match="chorais-e8b-*"))
    if keys:
        client.delete(*keys)


def _reset_qdrant_collections() -> None:
    from qdrant_client import QdrantClient

    client = QdrantClient(url=QDRANT_ENDPOINT, timeout=10)
    for name in (QDRANT_COLLECTION_A, QDRANT_COLLECTION_B):
        if client.collection_exists(name):
            client.delete_collection(name)


# ---------------------------------------------------------------------------
# P-B1 — Cross-execution visibility (B-1 / H-1)
# ---------------------------------------------------------------------------


class TestPB1CrossExecutionVisibility:
    """Two executions resolve the same backend/substrate. Can execution B
    see execution A's memory? Expected per current reality: YES — memory
    is deployment-scoped, not execution-scoped."""

    def test_sqlite_execution_b_sees_execution_a(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = str(Path(tmpdir) / "shared-deployment.db")
            exec_a = SQLiteMemoryBackend(db_path)
            secret_id = f"exec-a-{uuid.uuid4().hex[:8]}"
            exec_a.write(_entry(secret_id, "execution A private note", 0))

            exec_b = SQLiteMemoryBackend(db_path)  # execution B, same deployment
            rows = exec_b.retrieve("q", top_k=10)
            assert any(e.id == secret_id for e in rows), (
                "H-1 probe: execution B observed execution A's write — "
                "execution memory is NOT isolated on the same substrate"
            )

    @REDIS_LIVE
    def test_redis_execution_b_sees_execution_a(self) -> None:
        _clean_redis_prefixes()
        exec_a = RedisMemoryBackend(REDIS_HOST, prefix=REDIS_PREFIX_A)
        secret_id = f"redis-exec-a-{uuid.uuid4().hex[:8]}"
        exec_a.write(_entry(secret_id, "execution A private note", 0))

        exec_b = RedisMemoryBackend(REDIS_HOST, prefix=REDIS_PREFIX_A)
        rows = exec_b.retrieve("q", top_k=10)
        assert any(e.id == secret_id for e in rows)

    @QDRANT_LIVE
    def test_qdrant_execution_b_sees_execution_a(self) -> None:
        _reset_qdrant_collections()
        exec_a = QdrantMemoryBackend(QDRANT_ENDPOINT, QDRANT_COLLECTION_A)
        exec_a.write(_entry("qdrant-exec-a-1", "execution A neighbour text", 0))

        exec_b = QdrantMemoryBackend(QDRANT_ENDPOINT, QDRANT_COLLECTION_A)
        rows = exec_b.retrieve("execution A neighbour text", top_k=5)
        assert any(e.id == "qdrant-exec-a-1" for e in rows)


# ---------------------------------------------------------------------------
# P-B2 — Same-scena-twice / cross-execution overwrite (B-1 / B-2)
# ---------------------------------------------------------------------------


class TestPB2CrossExecutionOverwrite:
    """The commission question: can execution memory overwrite unrelated
    execution memory? Same deterministic entry id + shared substrate →
    execution 2 mutates execution 1's entry."""

    def test_sqlite_second_execution_overwrites_first(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = str(Path(tmpdir) / "shared-deployment.db")
            entry_id = "scena-summary-latest"  # deterministic id, both executions

            exec_1 = SQLiteMemoryBackend(db_path)
            exec_1.write(_entry(entry_id, "execution 1 result", 0))

            exec_2 = SQLiteMemoryBackend(db_path)
            exec_2.write(_entry(entry_id, "execution 2 result", 1))

            # Execution 1's world now shows execution 2's content.
            rows = exec_1.retrieve("q", top_k=5)
            assert rows[0].id == entry_id
            assert rows[0].text == "execution 2 result", (
                "H-1 probe: execution 2 overwrote execution 1's entry — "
                "unintended cross-execution mutation is possible with "
                "deterministic ids on a shared substrate"
            )

    @REDIS_LIVE
    def test_redis_second_execution_overwrites_first(self) -> None:
        _clean_redis_prefixes()
        entry_id = "scena-summary-latest"
        exec_1 = RedisMemoryBackend(REDIS_HOST, prefix=REDIS_PREFIX_A)
        exec_1.write(_entry(entry_id, "execution 1 result", 0))
        exec_2 = RedisMemoryBackend(REDIS_HOST, prefix=REDIS_PREFIX_A)
        exec_2.write(_entry(entry_id, "execution 2 result", 1))
        rows = exec_1.retrieve("q", top_k=5)
        assert rows[0].text == "execution 2 result"


# ---------------------------------------------------------------------------
# P-B3 — Namespace partitioning via declaration configuration (B-5 / NS)
# ---------------------------------------------------------------------------


class TestPB3DeclarationNamespacePartitioning:
    """De-facto namespace boundaries observed through the accepted FC-003B
    configuration pathway: Redis prefix, Qdrant collection, SQLite db file.
    Two executions with different declaration configs are fully isolated;
    identical configs fully share. Isolation is by configuration, never by
    execution identity."""

    @REDIS_LIVE
    def test_redis_prefix_partitioning(self) -> None:
        _clean_redis_prefixes()
        exec_a = RedisMemoryBackend(REDIS_HOST, prefix=REDIS_PREFIX_A)
        exec_a.write(_entry("ns-probe-a", "namespace A entry", 0))

        exec_b = RedisMemoryBackend(REDIS_HOST, prefix=REDIS_PREFIX_B)
        rows_b = exec_b.retrieve("q", top_k=10)
        assert not any(e.id == "ns-probe-a" for e in rows_b), (
            "NS probe: Redis prefix acts as a hard namespace boundary — "
            "execution B (prefix B) cannot see execution A (prefix A)"
        )
        rows_a = exec_a.retrieve("q", top_k=10)
        assert any(e.id == "ns-probe-a" for e in rows_a)

        # Same declaration → same namespace → shared
        exec_a2 = RedisMemoryBackend(REDIS_HOST, prefix=REDIS_PREFIX_A)
        rows_a2 = exec_a2.retrieve("q", top_k=10)
        assert any(e.id == "ns-probe-a" for e in rows_a2)

    @QDRANT_LIVE
    def test_qdrant_collection_partitioning(self) -> None:
        _reset_qdrant_collections()
        exec_a = QdrantMemoryBackend(QDRANT_ENDPOINT, QDRANT_COLLECTION_A)
        exec_a.write(_entry("ns-probe-a", "namespace A neighbour text", 0))

        exec_b = QdrantMemoryBackend(QDRANT_ENDPOINT, QDRANT_COLLECTION_B)
        rows_b = exec_b.retrieve("namespace A neighbour text", top_k=5)
        assert not any(e.id == "ns-probe-a" for e in rows_b), (
            "NS probe: Qdrant collection acts as a hard namespace boundary"
        )
        rows_a = exec_a.retrieve("namespace A neighbour text", top_k=5)
        assert any(e.id == "ns-probe-a" for e in rows_a)

    def test_sqlite_file_partitioning(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            db_a = str(Path(tmpdir) / "namespace-a.db")
            db_b = str(Path(tmpdir) / "namespace-b.db")
            exec_a = SQLiteMemoryBackend(db_a)
            exec_a.write(_entry("ns-probe-a", "namespace A entry", 0))

            exec_b = SQLiteMemoryBackend(db_b)
            rows_b = exec_b.retrieve("q", top_k=10)
            assert not any(e.id == "ns-probe-a" for e in rows_b), (
                "NS probe: SQLite db file acts as a hard namespace boundary"
            )


# ---------------------------------------------------------------------------
# P-B4 — Stage-executor scope isolation (B-1 / B-5, discovered alternative)
# ---------------------------------------------------------------------------


class TestPB4StageExecutorScopeIsolation:
    """The stage-executor memory surface (chorais/runtime/memory_adapter.py)
    carries an explicit scope dimension with scope-keyed storage. Probing
    that the scope boundary is real: same backend instance, different
    scopes → isolated; same scope → shared."""

    def test_scope_keyed_isolation_within_one_backend(self) -> None:
        backend = InMemoryBackend()
        context: dict[str, Any] = {}
        backend.write("short_term", {"key": "k1", "value": "exec note"}, context=context)  # type: ignore[arg-type]
        backend.write("persona", {"key": "k2", "value": "persona note"}, context=context)  # type: ignore[arg-type]

        short_term = backend.read("short_term", {"key": "k1"}, context=context)  # type: ignore[arg-type]
        with pytest.raises(KeyError):
            # The stage-executor surface does not leak cross-scope: a key
            # absent from "persona" raises rather than resolving from
            # "short_term" (strict scope isolation).
            backend.read("persona", {"key": "k1"}, context=context)  # type: ignore[arg-type]
        assert short_term is not None, "scope write/read round-trip within one scope"

    def test_same_scope_shared_between_callers(self) -> None:
        backend = InMemoryBackend()
        context_a: dict[str, Any] = {}
        context_b: dict[str, Any] = {}
        backend.write("long_term", {"key": "shared-key", "value": "from A"}, context=context_a)  # type: ignore[arg-type]
        seen = backend.read("long_term", {"key": "shared-key"}, context=context_b)  # type: ignore[arg-type]
        assert seen is not None, (
            "B-3 probe: within one scope, distinct callers share state — "
            "scope is the isolation boundary, not the caller identity"
        )

    def test_supported_scopes_are_fixed_and_declared(self) -> None:
        backend = InMemoryBackend()
        assert set(backend.data.keys()) == {"short_term", "long_term", "persona", "session"}, (
            "B-5 probe: the stage-executor surface has a fixed, declared "
            "scope vocabulary — a discovered alternative to the "
            "Global→Shared→Scena→Execution candidate hierarchy"
        )
        assert not backend.supports_scope("execution-42"), (
            "B-1 probe: execution-scoped memory has no scope slot in the "
            "stage-executor surface — execution identity is not a scope"
        )


# ---------------------------------------------------------------------------
# P-B5 — Implicit sharing without declaration (B-3 / H-2 / H-3)
# ---------------------------------------------------------------------------


class TestPB5ImplicitSharing:
    """H-2/H-3 evidence: sharing currently happens implicitly (same
    substrate = shared) with no sharing declaration anywhere; a shared
    surface is therefore a valid concept but is not yet an explicit,
    declared one."""

    @REDIS_LIVE
    def test_sharing_requires_no_declaration(self) -> None:
        _clean_redis_prefixes()
        writer = RedisMemoryBackend(REDIS_HOST, prefix=REDIS_PREFIX_A)
        writer.write(_entry("implicit-share", "written without any sharing declaration", 0))

        reader = RedisMemoryBackend(REDIS_HOST, prefix=REDIS_PREFIX_A)
        rows = reader.retrieve("q", top_k=10)
        assert any(e.id == "implicit-share" for e in rows), (
            "H-2/H-3 probe: two executions share memory purely by "
            "resolving the same declaration config — sharing is implicit "
            "(default), not explicit (declared)"
        )
