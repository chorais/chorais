"""ECOS-E:8A — Reference Memory Provider Foundation validation suite.

Work unit: ECOS-E-8A (Reference Memory Provider Foundation). Tranche ECOS-E.
Origin: ECOS-E-8A authority commission (Addenda A1–A5) — the burden is
validating that real memory providers successfully realise the accepted
Memory Provider Object Model while honouring the FC-003 configuration
consumption pathway and FC-004 governance posture.

Validation substrate (Addendum A1):
- SQLite  — local, durable, single-node, file-backed (no external service)
- Redis   — remote/hot/shared, real localhost:6379 connectivity required
- Qdrant  — vector/embedding-aware, real localhost:6333 connectivity required

Matrix coverage per provider:
- REG-1…5  registration (identity, requirements, optional values, governance)
- ADM-1…5  admission (enforcement, rejection, warn posture, observability)
- CON-1…5  configuration consumption (declaration → runtime → behavioural
           change → provenance → consumed-or-disclosed)
- EXE-1…5  execution (write / read / retrieval / persistence / mutation)
- DOC-1…5  blueprint documentation alignment (docs/providers/)

Offline tests (registration/admission) require no live services: both new
reference backends use lazy client imports and lazy connections. Live tests
are guarded by connectivity checks and are recorded as the E:8A live
validation evidence session (Addendum A1 runtime-testing authority).

Persistence-semantics assessment is deliberately out of scope here (ECOS-E:8D);
persistence is demonstrated at reconnect level only, per the commission.
"""

from __future__ import annotations

import json
import socket
import tempfile
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path
from types import SimpleNamespace
from typing import Any

import pytest

from chorais.cli.cognition_integration import build_runtime_hub
from chorais.memory.backends.qdrant_memory import QdrantMemoryBackend
from chorais.memory.backends.redis_memory import RedisMemoryBackend
from chorais.memory.backends.sqlite_memory import SQLiteMemoryBackend
from chorais.memory.models import MemoryEntry
from chorais.memory.registry import MemoryCapabilities, MemoryMetadataError
from chorais.memory.runtime import memory_retrieve
from chorais.registry.base_registry import parse_configuration_requirements
from chorais.runtime.scena_executor import ScenaExecutor

REPO_ROOT = Path(__file__).resolve().parents[2]
EVIDENCE_DIR = REPO_ROOT / "tests" / "results" / "ECOS" / "ECOS-E" / "providers"

REDIS_HOST = "localhost"
REDIS_PORT = 6379
REDIS_PREFIX = "chorais-e8a"
QDRANT_ENDPOINT = "http://localhost:6333"
QDRANT_COLLECTION = "chorais-e8a-validation"

T0 = datetime(2026, 11, 5, 12, 0, 0, tzinfo=timezone.utc)


# ---------------------------------------------------------------------------
# Environment guards (Addendum A1 live-validation authority)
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


# ---------------------------------------------------------------------------
# Shared helpers (FC-003B patterns)
# ---------------------------------------------------------------------------


def _memory_metadata(**overrides: Any) -> dict[str, Any]:
    """Registry metadata accepted by the hub's evaluator gates + FC-003 seam."""
    metadata: dict[str, Any] = {
        "security_contract": {"trust_level": "trusted", "posture": "default"},
        "provenance_contract": {
            "source_type": "workspace",
            "source_id": "ecose8a",
            "trust_level": "trusted",
        },
        "configuration_requirements": {"required": [], "optional": []},
    }
    metadata.update(overrides)
    return metadata


def _entry_metadata(registry: Any, name: str) -> dict[str, Any]:
    return dict(registry.get_entry(name).metadata_extensions)


def _persona() -> SimpleNamespace:
    return SimpleNamespace(name="Analyst", version="1.0.0", cognition={}, config={})


def _entry(entry_id: str, text: str, minutes: int, source: str = "ecose8a") -> MemoryEntry:
    return MemoryEntry(
        id=entry_id,
        text=text,
        source=source,
        timestamp=T0 + timedelta(minutes=minutes),
        metadata={},
    )


def _retrieve_via_runtime(hub: Any, backend_name: str, config: dict[str, Any]) -> tuple[list, list[str]]:
    """Consume configuration through the FC-003B G-2 declaration pathway."""
    executor = ScenaExecutor(hub)
    context = executor._coerce_context(
        {
            "memory_backend": backend_name,
            "memory_declarations": {
                "journal": {"provider": backend_name, "config": dict(config)}
            },
        }
    )
    logs: list[str] = []
    context.log = lambda **kwargs: logs.append(str(kwargs.get("message", "")))
    entries = memory_retrieve(_persona(), context)
    return list(entries), logs


def _clean_redis_prefix() -> None:
    import redis

    client = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, decode_responses=True)
    keys = list(client.scan_iter(match=f"{REDIS_PREFIX}:*"))
    if keys:
        client.delete(*keys)


def _reset_qdrant_collection() -> None:
    from qdrant_client import QdrantClient

    client = QdrantClient(url=QDRANT_ENDPOINT, timeout=10)
    if client.collection_exists(QDRANT_COLLECTION):
        client.delete_collection(QDRANT_COLLECTION)


# ---------------------------------------------------------------------------
# A-1 Registration (REG-1…5) — offline
# ---------------------------------------------------------------------------


class TestA1Registration:
    def _register(self, hub: Any, name: str, backend: Any, requirements: dict[str, Any], vector: bool = False) -> None:
        register = hub.memory.register_vector_backend if vector else hub.memory.register_durable_backend
        capabilities = MemoryCapabilities(supports_persistence=not vector, supports_embedding=True)
        register(
            name,
            backend,
            identity_version="1.0",
            capabilities=capabilities,
            metadata_extensions=_memory_metadata(
                configuration_requirements=requirements,
                provenance_contract={
                    "source_type": "workspace",
                    "source_id": name,
                    "trust_level": "trusted",
                },
            ),
        )

    def test_sqlite_registration_succeeds_with_full_metadata(self) -> None:
        hub = build_runtime_hub()
        with tempfile.NamedTemporaryFile(suffix=".db") as tmp:
            self._register(
                hub,
                "ecose8a-sqlite-reg",
                SQLiteMemoryBackend(tmp.name),
                {"required": ["db_path"], "optional": []},
            )
        entry = _entry_metadata(hub.memory, "ecose8a-sqlite-reg")
        # REG-2 identity valid / REG-1 registration succeeded
        assert "ecose8a-sqlite-reg" in hub.memory.list_backends()
        # REG-3/REG-4 requirements + optional values exposed
        assert entry["configuration_requirements"]["required"] == ["db_path"]
        admission = entry["configuration_admission"]
        assert admission["status"] == "admitted"
        assert admission["required_declared"] == ["db_path"]
        assert admission["required_satisfied"] == ["db_path"]
        # REG-5 governance metadata visible
        assert entry["security_contract"]["trust_level"] == "trusted"
        assert entry["provenance_contract"]["source_id"] == "ecose8a-sqlite-reg"

    def test_redis_registration_succeeds_with_requirements(self) -> None:
        hub = build_runtime_hub()
        self._register(
            hub,
            "ecose8a-redis-reg",
            RedisMemoryBackend(REDIS_HOST),
            {"required": ["host"], "optional": ["port", "prefix"]},
        )
        entry = _entry_metadata(hub.memory, "ecose8a-redis-reg")
        assert entry["configuration_requirements"]["required"] == ["host"]
        assert entry["configuration_requirements"]["optional"] == ["port", "prefix"]
        admission = entry["configuration_admission"]
        assert admission["status"] == "admitted"
        assert admission["redacted"] is True
        # REG-5: admission + governance surfaces observable on the entry
        assert entry["security_contract"]["trust_level"] == "trusted"

    def test_qdrant_registration_succeeds_with_requirements(self) -> None:
        hub = build_runtime_hub()
        self._register(
            hub,
            "ecose8a-qdrant-reg",
            QdrantMemoryBackend(QDRANT_ENDPOINT, QDRANT_COLLECTION),
            {"required": ["endpoint", "collection"], "optional": ["vector_size"]},
            vector=True,
        )
        entry = _entry_metadata(hub.memory, "ecose8a-qdrant-reg")
        assert entry["configuration_requirements"]["required"] == ["endpoint", "collection"]
        assert entry["configuration_requirements"]["optional"] == ["vector_size"]
        assert entry["configuration_admission"]["status"] == "admitted"

    def test_backend_kind_recorded(self) -> None:
        hub = build_runtime_hub()
        self._register(
            hub,
            "ecose8a-qdrant-kind",
            QdrantMemoryBackend(QDRANT_ENDPOINT, QDRANT_COLLECTION),
            {"required": ["endpoint", "collection"], "optional": []},
            vector=True,
        )
        entry = _entry_metadata(hub.memory, "ecose8a-qdrant-kind")
        contract = entry.get("capabilities_contract")
        assert contract is not None  # capabilities domain present for vector registration


# ---------------------------------------------------------------------------
# A-2 Admission (ADM-1…5) — offline
# ---------------------------------------------------------------------------


class TestA2Admission:
    def test_redis_missing_required_host_rejects(self) -> None:
        hub = build_runtime_hub()
        with pytest.raises(MemoryMetadataError, match="missing required values: host"):
            hub.memory.register_durable_backend(
                "ecose8a-redis-incomplete",
                RedisMemoryBackend(""),
                metadata_extensions=_memory_metadata(
                    configuration_requirements={"required": ["host"], "optional": []},
                ),
             identity_version="1.0")
        assert "ecose8a-redis-incomplete" not in hub.memory.list_backends()

    def test_qdrant_missing_required_collection_rejects(self) -> None:
        hub = build_runtime_hub()
        with pytest.raises(MemoryMetadataError, match="missing required values: collection"):
            hub.memory.register_vector_backend(
                "ecose8a-qdrant-incomplete",
                QdrantMemoryBackend(QDRANT_ENDPOINT, ""),
                metadata_extensions=_memory_metadata(
                    configuration_requirements={
                        "required": ["endpoint", "collection"],
                        "optional": [],
                    },
                ),
             identity_version="1.0")
        assert "ecose8a-qdrant-incomplete" not in hub.memory.list_backends()

    def test_sqlite_missing_required_db_path_rejects(self) -> None:
        hub = build_runtime_hub()
        with pytest.raises(MemoryMetadataError, match="missing required values: db_path"):
            hub.memory.register_durable_backend(
                "ecose8a-sqlite-incomplete",
                SQLiteMemoryBackend(""),
                metadata_extensions=_memory_metadata(
                    configuration_requirements={"required": ["db_path"], "optional": []},
                ),
             identity_version="1.0")

    def test_malformed_requirements_reject_loudly(self) -> None:
        with pytest.raises(MemoryMetadataError, match="unsupported keys"):
            parse_configuration_requirements({"secret": ["x"]}, error_factory=MemoryMetadataError)
        with pytest.raises(MemoryMetadataError, match="non-empty strings"):
            parse_configuration_requirements(
                {"required": ["ok", ""]}, error_factory=MemoryMetadataError
            )

    def test_undeclared_supplied_values_warn(self) -> None:
        hub = build_runtime_hub()
        backend = RedisMemoryBackend(REDIS_HOST)
        backend.public_undeclared_flag = True  # supplied but not declared
        hub.memory.register_durable_backend(
            "ecose8a-redis-undeclared",
            backend,
            metadata_extensions=_memory_metadata(
                configuration_requirements={"required": ["host"], "optional": []},
            ),
         identity_version="1.0")
        admission = _entry_metadata(hub.memory, "ecose8a-redis-undeclared")[
            "configuration_admission"
        ]
        assert admission["status"] == "admitted_with_warnings"
        assert admission["undeclared_values"] == ["public_undeclared_flag"]
        codes = [d.code for d in hub.memory.boundary_diagnostics]
        assert "X7A02" in codes  # FC-004 warn posture at admission

    def test_admission_outcome_redacted_no_values_recorded(self) -> None:
        hub = build_runtime_hub()
        self._register_qdrant(hub, "ecose8a-qdrant-redaction")
        serialized = json.dumps(_entry_metadata(hub.memory, "ecose8a-qdrant-redaction"), default=str)
        assert QDRANT_ENDPOINT not in serialized
        assert QDRANT_COLLECTION not in serialized
        assert "redacted" in serialized

    def _register_qdrant(self, hub: Any, name: str) -> None:
        hub.memory.register_vector_backend(
            name,
            QdrantMemoryBackend(QDRANT_ENDPOINT, QDRANT_COLLECTION),
            identity_version="1.0",
            capabilities=MemoryCapabilities(supports_embedding=True),
            metadata_extensions=_memory_metadata(
                configuration_requirements={
                    "required": ["endpoint", "collection"],
                    "optional": ["vector_size"],
                },
            ),
        )


# ---------------------------------------------------------------------------
# A-3 Configuration consumption (CON-1…5) — FC-003B declaration pathway
# ---------------------------------------------------------------------------


class _ConsumptionBase:
    """Shared CON-matrix body: declaration values alter retrieval behaviour."""

    backend_name: str

    def _prepare(self) -> Any:
        raise NotImplementedError

    def _run_consumption(self, hub: Any) -> None:
        # CON-1/CON-2: declared top_k reaches the provider and is consumed.
        entries_top1, logs1 = _retrieve_via_runtime(hub, self.backend_name, {"top_k": 1})
        assert len(entries_top1) == 1
        # CON-3: behavioural change — the only difference between runs is the
        # declared configuration value.
        entries_top3, logs3 = _retrieve_via_runtime(hub, self.backend_name, {"top_k": 3})
        assert len(entries_top3) == 3
        assert entries_top3[0].id == entries_top1[0].id  # same ordering head
        # CON-4: provenance visible — declaration origin + key names only.
        for logs in (logs1, logs3):
            consumption = [line for line in logs if "config_source=declaration:journal" in line]
            assert consumption
            assert "keys=['top_k']" in consumption[0]
            assert "top_k=1" not in consumption[0] and "top_k=3" not in consumption[0]
        # CON-5: consumed-or-disclosed — top_k is disclosed in machine-readable
        # requirements and declared optional values.
        entry = _entry_metadata(hub.memory, self.backend_name)
        assert "top_k" in entry["configuration_requirements"]["optional"]

    def _admission_for(self, requirements: dict[str, Any]) -> dict[str, Any]:
        return _memory_metadata(configuration_requirements=requirements)


class TestA3SqliteConsumption(_ConsumptionBase):
    backend_name = "ecose8a-sqlite-con"

    def test_declaration_top_k_consumed(self) -> None:
        hub = build_runtime_hub()
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = str(Path(tmpdir) / "ecose8a-sqlite-con.db")
            backend = SQLiteMemoryBackend(db_path)
            for i in range(3):
                backend.write(_entry(f"sqlite-{i}", f"ecose8a sqlite entry {i}", i))
            hub.memory.register_durable_backend(
                self.backend_name,
                backend,
                identity_version="1.0",
                capabilities=MemoryCapabilities(supports_persistence=True),
                metadata_extensions=self._admission_for(
                    {"required": ["db_path"], "optional": ["top_k"]}
                ),
            )
            self._run_consumption(hub)


class TestA3RedisConsumption(_ConsumptionBase):
    backend_name = "ecose8a-redis-con"

    @REDIS_LIVE
    def test_declaration_top_k_consumed_live(self) -> None:
        _clean_redis_prefix()
        hub = build_runtime_hub()
        backend = RedisMemoryBackend(REDIS_HOST, prefix=REDIS_PREFIX)
        for i in range(3):
            backend.write(_entry(f"redis-{i}", f"ecose8a redis entry {i}", i))
        hub.memory.register_durable_backend(
            self.backend_name,
            backend,
            metadata_extensions=self._admission_for(
                {"required": ["host"], "optional": ["port", "prefix", "top_k"]}
            ),
        )
        self._run_consumption(hub)


class TestA3QdrantConsumption(_ConsumptionBase):
    backend_name = "ecose8a-qdrant-con"

    @QDRANT_LIVE
    def test_declaration_top_k_consumed_live(self) -> None:
        _reset_qdrant_collection()
        hub = build_runtime_hub()
        backend = QdrantMemoryBackend(QDRANT_ENDPOINT, QDRANT_COLLECTION)
        for i in range(3):
            backend.write(_entry(f"qdrant-{i}", f"ecose8a qdrant entry {i}", i))
        hub.memory.register_vector_backend(
            self.backend_name,
            backend,
            capabilities=MemoryCapabilities(supports_embedding=True),
            metadata_extensions=self._admission_for(
                {"required": ["endpoint", "collection"], "optional": ["vector_size", "top_k"]}
            ),
        )
        self._run_consumption(hub)


# ---------------------------------------------------------------------------
# A-4 Execution (EXE-1…5)
# ---------------------------------------------------------------------------


class TestA4SqliteExecution:
    def test_write_read_persist_mutate(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = str(Path(tmpdir) / "ecose8a-sqlite-exe.db")
            backend = SQLiteMemoryBackend(db_path)
            backend.write(_entry("sqlite-exe-1", "write me", 0))
            # EXE-2 read
            rows = backend.retrieve("q", top_k=5)
            assert [e.id for e in rows] == ["sqlite-exe-1"]
            # EXE-5 mutation — same id, new text (upsert)
            backend.write(_entry("sqlite-exe-1", "rewritten", 1))
            rows = backend.retrieve("q", top_k=5)
            assert rows[0].text == "rewritten"
            # EXE-4 persistence — new backend instance over the same file
            reopened = SQLiteMemoryBackend(db_path)
            assert reopened.retrieve("q", top_k=5)[0].text == "rewritten"
            # EXE-3 retrieval honours filters.source
            backend.write(_entry("sqlite-exe-2", "other source", 2, source="other"))
            rows = backend.retrieve("q", top_k=5, filters={"source": "other"})
            assert [e.id for e in rows] == ["sqlite-exe-2"]


class TestA4RedisExecution:
    @REDIS_LIVE
    def test_write_read_persist_mutate_live(self) -> None:
        _clean_redis_prefix()
        backend = RedisMemoryBackend(REDIS_HOST, prefix=REDIS_PREFIX)
        backend.write(_entry("redis-exe-1", "write me", 0))
        # EXE-2 read
        rows = backend.retrieve("q", top_k=5)
        assert [e.id for e in rows] == ["redis-exe-1"]
        # EXE-5 mutation — idempotent upsert of the same id
        backend.write(_entry("redis-exe-1", "rewritten", 1))
        rows = backend.retrieve("q", top_k=5)
        assert rows[0].text == "rewritten"
        # EXE-4 persistence — a fresh backend instance (new connection) sees
        # the same dataset (connection-restart durability; server-restart
        # durability is Redis-configuration dependent → documented Configurable,
        # assessed in E:8D).
        fresh = RedisMemoryBackend(REDIS_HOST, prefix=REDIS_PREFIX)
        assert fresh.retrieve("q", top_k=5)[0].text == "rewritten"
        # EXE-3 retrieval honours filters.source
        backend.write(_entry("redis-exe-2", "other source", 2, source="other"))
        rows = backend.retrieve("q", top_k=5, filters={"source": "other"})
        assert [e.id for e in rows] == ["redis-exe-2"]
        # EXE-1 write validated with deterministic ordering (timestamp DESC)
        backend.write(_entry("redis-exe-3", "later", 3))
        rows = backend.retrieve("q", top_k=5)
        assert [e.id for e in rows] == ["redis-exe-3", "redis-exe-2", "redis-exe-1"]


class TestA4QdrantExecution:
    @QDRANT_LIVE
    def test_write_retrieve_mutate_persist_live(self) -> None:
        _reset_qdrant_collection()
        backend = QdrantMemoryBackend(QDRANT_ENDPOINT, QDRANT_COLLECTION)
        # EXE-1 write — creates the collection on first write
        backend.write(_entry("qdrant-exe-1", "nearest neighbour text", 0))
        backend.write(_entry("qdrant-exe-2", "distant unrelated text", 1))
        # EXE-3 retrieval — real vector search; the semantically closest entry
        # ranks first
        rows = backend.retrieve("nearest neighbour text", top_k=2)
        assert rows[0].id == "qdrant-exe-1"
        assert len(rows) == 2
        # EXE-2 read — payload round-trip integrity
        assert rows[1].text == "distant unrelated text"
        # EXE-5 mutation — upsert overwrite of the same id
        backend.write(_entry("qdrant-exe-2", "rewritten payload", 2))
        rows = backend.retrieve("rewritten payload", top_k=2)
        assert any(e.id == "qdrant-exe-2" and e.text == "rewritten payload" for e in rows)
        # EXE-4 persistence — a fresh client (new connection) sees the dataset
        fresh = QdrantMemoryBackend(QDRANT_ENDPOINT, QDRANT_COLLECTION)
        rows = fresh.retrieve("rewritten payload", top_k=5)
        assert any(e.id == "qdrant-exe-2" and e.text == "rewritten payload" for e in rows)
        # filters.source consumed as a server-side payload filter
        backend.write(_entry("qdrant-exe-3", "filtered source text", 3, source="other"))
        rows = backend.retrieve("filtered source text", top_k=5, filters={"source": "other"})
        assert [e.id for e in rows] == ["qdrant-exe-3"]


# ---------------------------------------------------------------------------
# A-5 Observation — provenance surfaces & secret protection (offline + live)
# ---------------------------------------------------------------------------


class TestA5Observation:
    def test_provenance_surfaces_visible_sqlite(self) -> None:
        hub = build_runtime_hub()
        with tempfile.NamedTemporaryFile(suffix=".db") as tmp:
            backend = SQLiteMemoryBackend(tmp.name)
            for i in range(2):
                backend.write(_entry(f"obs-{i}", f"observation entry {i}", i))
            hub.memory.register_durable_backend(
                "ecose8a-sqlite-obs",
                backend,
                capabilities=MemoryCapabilities(supports_persistence=True),
                metadata_extensions=_memory_metadata(
                    configuration_requirements={"required": ["db_path"], "optional": ["top_k"]},
                    provenance_contract={
                        "source_type": "workspace",
                        "source_id": "ecose8a-sqlite-obs",
                        "trust_level": "trusted",
                    },
                ),
             identity_version="1.0")
            _, logs = _retrieve_via_runtime(hub, "ecose8a-sqlite-obs", {"top_k": 1})
            assert any("memory.retrieve" in line for line in logs)
            entry = _entry_metadata(hub.memory, "ecose8a-sqlite-obs")
            assert entry["configuration_admission"]["status"] == "admitted"
            assert entry["provenance_contract"]["source_id"] == "ecose8a-sqlite-obs"
            # Secret protection: db_path value never recorded in entry metadata
            assert str(tmp.name) not in json.dumps(entry, default=str)

    @REDIS_LIVE
    def test_provenance_surfaces_visible_redis(self) -> None:
        _clean_redis_prefix()
        hub = build_runtime_hub()
        backend = RedisMemoryBackend(REDIS_HOST, prefix=REDIS_PREFIX)
        backend.write(_entry("redis-obs-1", "observation entry", 0))
        hub.memory.register_durable_backend(
            "ecose8a-redis-obs",
            backend,
            metadata_extensions=_memory_metadata(
                configuration_requirements={"required": ["host"], "optional": ["port", "prefix"]},
            ),
         identity_version="1.0")
        _, logs = _retrieve_via_runtime(hub, "ecose8a-redis-obs", {"top_k": 1})
        assert any("config_source=declaration:journal" in line for line in logs)
        serialized = json.dumps(_entry_metadata(hub.memory, "ecose8a-redis-obs"), default=str)
        assert REDIS_HOST not in serialized  # secret-value protection


# ---------------------------------------------------------------------------
# A-6 Object Model coverage signals + DOC alignment
# ---------------------------------------------------------------------------


class TestA6ObjectModelAndDocs:
    def test_capabilities_signals_recorded(self) -> None:
        with tempfile.NamedTemporaryFile(suffix=".db") as tmp:
            sqlite_caps = dict(SQLiteMemoryBackend(tmp.name).capabilities())
        redis_caps = dict(RedisMemoryBackend(REDIS_HOST).capabilities())
        qdrant_caps = dict(QdrantMemoryBackend(QDRANT_ENDPOINT, QDRANT_COLLECTION).capabilities())
        assert sqlite_caps["storage"] == "sqlite"
        assert redis_caps["storage"] == "redis"
        assert qdrant_caps["storage"] == "qdrant"
        assert qdrant_caps["supports_vector_search"] is True
        assert not sqlite_caps["supports_vector_search"]
        assert not redis_caps["supports_vector_search"]

    def test_blueprints_exist_and_disclose_configuration(self) -> None:
        docs = {
            "sqlite": REPO_ROOT / "docs" / "providers" / "memory_sqlite.md",
            "redis": REPO_ROOT / "docs" / "providers" / "memory_redis.md",
            "qdrant": REPO_ROOT / "docs" / "providers" / "memory_qdrant.md",
        }
        required_keys = {
            "sqlite": ["db_path"],
            "redis": ["host"],
            "qdrant": ["endpoint", "collection"],
        }
        for family, path in docs.items():
            # DOC-1 blueprint completed (machine-checked existence + content)
            assert path.exists(), f"missing provider blueprint: {path}"
            content = path.read_text()
            for key in required_keys[family]:
                # DOC-2/DOC-3: required keys disclosed in the blueprint
                assert key in content, f"{path} does not disclose required key {key}"
            # DOC-5: validation evidence section present
            assert "Validation" in content or "validation" in content
