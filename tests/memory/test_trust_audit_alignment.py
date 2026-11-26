"""
ECOS-E:14 — Trust Audit Remediation & Provider Alignment test suite.

Corrective and evidential (not architectural): re-executes the ECOS-E:10
capability trust audit against the current implementation state and asserts
that declared capability reality, projected capability, negotiated
capability, consumed capability and implemented mechanics are aligned
across the Memory subsystem.

Covers the E:14 acceptance matrix:

* TA-1..5    — trust-audit rerun: full provider census + explicit delta
               against the E:10 baseline (INV-9-6 remediated; supports_delete
               declared on every provider with delete mechanics).
* AL-1..5    — provider alignment: declared ↔ projected ↔ negotiated ↔
               consumed ↔ implemented mechanics across all providers.
* MA-1..5    — misadvertisement dispositions: Faiss ``index`` finding
               remediated; derived/replay advertisement prohibited;
               Redis/Qdrant persistence claims reaffirmed (standing
               Unverified — evidence, not declaration, remediation).
* RP-1..5    — replay survivability reassessment: no provider may declare
               replay survivability (ADR-0114 Determination 6 discipline);
               the E:11 persist → terminate → recreate → recover → replay →
               identity-continuity sequence still holds under the
               capability-aware runtime.
* FIN-1..5   — outstanding findings: INV-E13-7 (registry type/runtime
               acceptance divergence) remediated; INV-9-8 (wrong-key read
               fallback) remediated.
* ADR-1..5   — ADR protection: remediations stay within ADR-0114 (Class B
               declarations only), ADR-0093 ownership, ADR-0110 boundary
               ownership and ADR-0113 lifecycle; nothing architectural.

No external infrastructure is required: Redis/Qdrant providers are
constructed lazily (their clients never connect) and are assessed on
declarations, projection and loud consumption gates only.
"""

from __future__ import annotations

import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Mapping, cast

import pytest

from chorais.memory.adapter import MemoryAdapter, build_persona_namespace
from chorais.memory.backends.faiss_vector_memory import FaissVectorMemoryBackend
from chorais.memory.backends.in_memory import InMemoryMemoryBackend
from chorais.memory.backends.qdrant_memory import QdrantMemoryBackend
from chorais.memory.backends.redis_memory import RedisMemoryBackend
from chorais.memory.backends.sqlite_memory import SQLiteMemoryBackend
from chorais.memory.boundary import ExecutionIdentity, MemoryBoundary, MemoryContinuityClass
from chorais.memory.capability_runtime import (
    CapabilityConsumptionError,
    CapabilityConsumptionPipeline,
    CapabilityNegotiator,
    CapabilityRequirement,
    CapabilityStrength,
    CapabilityAwareMemoryRuntime,
)
from chorais.memory.governance_surface import describe_provider
from chorais.memory.memory_runtime import MemoryRuntime
from chorais.memory.models import EmbeddingVector, MemoryEntry, MemoryWriteEntry
from chorais.memory.registry import MemoryRegistry
from chorais.execution.hub import RuntimeRegistryHub
from chorais.providers.registry import ProviderRegistry
from chorais.safety.registry import SafetyRegistry
from tests.memory.file_persistent_memory_provider import FilePersistentMemoryProvider

FROZEN_CLOCK = datetime(2026, 11, 6, 12, 0, 0, tzinfo=timezone.utc)
FROZEN_CLOCK_LATER = datetime(2026, 11, 6, 12, 0, 1, tzinfo=timezone.utc)

# Standing misadvertisement finding of record (ECOS-E:10 Trust Audit, INV-9-6).
OLD_FAISS_INDEX_CLAIM = "faiss-compatible"
REMEDIATED_FAISS_INDEX_CLAIM = "in-process-brute-force-cosine"

# Derived (Class D) keys must never be provider-declared (ADR-0114 Det 4/6).
DERIVED_KEYS = ("replay_survivable", "supports_replay_survivable")


# ── Provider census fixture ───────────────────────────────────────────────────


class _ProviderCensus:
    """All six recognised memory providers, offline-safe."""

    def __init__(self) -> None:
        self._tmp = tempfile.TemporaryDirectory(prefix="e14-census-")
        self._root = Path(self._tmp.name)
        self._db_path = str(self._root / "census.db")
        self._file_root = str(self._root / "file-store")
        self.providers: dict[str, Any] = {
            "sqlite": SQLiteMemoryBackend(self._db_path),
            "in_memory": InMemoryMemoryBackend(),
            "faiss": FaissVectorMemoryBackend(),
            "file_persistent": FilePersistentMemoryProvider(self._file_root),
            # Lazy clients — construction never connects; only capabilities(),
            # projection and consumption gates are exercised against them.
            "redis": RedisMemoryBackend("localhost"),
            "qdrant": QdrantMemoryBackend("http://localhost:6333", "e14-census"),
        }

    def capabilities(self, name: str) -> Mapping[str, Any]:
        return dict(self.providers[name].capabilities())

    def cleanup(self) -> None:
        self._tmp.cleanup()


@pytest.fixture()
def census():
    instance = _ProviderCensus()
    yield instance
    instance.cleanup()


def _offline_census():
    instance = _ProviderCensus()
    for name in ("redis", "qdrant"):
        del instance.providers[name]
    return instance


def _identity(correlation_id: str) -> ExecutionIdentity:
    return ExecutionIdentity(
        execution_id="exec-E14-0001",
        correlation_id=correlation_id,
        persona="analyst@1.0",
        scena="trust-audit-alignment@1.0",
    )


def _entry(entry_id: str = "e14-mem-1") -> MemoryEntry:
    return MemoryEntry(
        id=entry_id,
        text="e14 alignment probe",
        source="e14-test",
        timestamp=FROZEN_CLOCK,
    )


# ── TA — trust audit rerun (E14-1) ────────────────────────────────────────────


class TestTrustAuditReassessment:
    def test_ta_1_ta_2_all_six_providers_censusable(self, census):
        assert set(census.providers) == {
            "sqlite",
            "redis",
            "qdrant",
            "in_memory",
            "faiss",
            "file_persistent",
        }
        for name in census.providers:
            caps = census.capabilities(name)
            assert isinstance(caps, dict) and caps

    @pytest.mark.parametrize(
        "name",
        ["sqlite", "redis", "qdrant", "in_memory", "faiss", "file_persistent"],
    )
    def test_ta_3_protocol_floor_write_filters_embedding_unchanged(self, census, name):
        caps = census.capabilities(name)
        # E:10 baseline: supports_write Trusted across all providers — unchanged.
        assert caps["supports_write"] is True
        assert caps["supports_filters"] is True
        assert caps["supports_embedding"] is True

    def test_ta_3_delta_fiass_index_misadvertisement_remediated(self, census):
        caps = census.capabilities("faiss")
        assert caps["index"] == REMEDIATED_FAISS_INDEX_CLAIM
        assert caps["index"] != OLD_FAISS_INDEX_CLAIM
        # Honest continuity fact declared (execution-only; was absent at E:10).
        assert caps["continuity_class"] == "execution-only"

    def test_ta_3_delta_delete_capability_now_declared_where_mechanics_exist(
        self, census
    ):
        # E:10 finding: delete/TTL vocabulary absent. E:14: every provider with
        # delete mechanics declares supports_delete (mechanics-without-
        # declaration remediated, ADR-0114 Determination 5).
        for name in ("sqlite", "in_memory", "faiss", "file_persistent"):
            caps = census.capabilities(name)
            assert caps["supports_delete"] is True, name
            assert callable(getattr(census.providers[name], "delete_json", None))
        for name in ("redis", "qdrant"):
            caps = census.capabilities(name)
            assert "supports_delete" not in caps
            assert not callable(getattr(census.providers[name], "delete_json", None))

    def test_ta_3_delta_persistence_claims_unchanged_and_standing(self, census):
        # Redis "configurable" and Qdrant "durable" remain declared facts
        # (E:10: Unverified — evidence-class remediation, out of E:14 scope).
        assert census.capabilities("redis")["persistence"] == "configurable"
        assert census.capabilities("qdrant")["persistence"] == "durable"
        assert census.capabilities("qdrant")["similarity"] == "cosine"

    def test_ta_4_ta_5_evidence_class_attached_to_each_delta(self, census):
        """Every delta from the E:10 baseline carries its evidence class.

        E-S (source) evidence: the declarations themselves, asserted above.
        E-T (test) evidence: this suite. This test pins the census rule that
        json-CRUD mechanics and declarations agree per provider — the
        alignment invariant the audit rerun is checking.
        """
        for name, provider in census.providers.items():
            caps = census.capabilities(name)
            declared_crud = caps.get("supports_json_crud")
            has_search = callable(getattr(provider, "search_json", None))
            if name in ("redis", "qdrant"):
                assert declared_crud is None and not has_search, name
            else:
                assert declared_crud is True and has_search, name


# ── AL — provider alignment (E14-2) ───────────────────────────────────────────


class TestProviderAlignment:
    @pytest.mark.parametrize(
        "name",
        ["sqlite", "redis", "qdrant", "in_memory", "faiss", "file_persistent"],
    )
    def test_al_1_al_4_declaration_to_projection_aligned_and_clean(
        self, census, name
    ):
        descriptor = describe_provider(
            census.providers[name],
            provider_id=name,
            provider_kind="test",
            provider_version="1.0.0",
        )
        declared = census.capabilities(name)
        projected = {
            d.name: d.declared_value for d in descriptor.capabilities.descriptors
        }
        assert projected == declared, name
        # No derived-advertisement violations — only INV-9-5 warning
        # diagnostics for keys outside the controlled vocabulary, never
        # dropped (e.g. "index", "network", "persistence", "similarity").
        codes = {d["code"] for d in descriptor.capabilities.diagnostics}
        assert "E12-CP-001" not in codes, name
        expected_unclassified = {
            "sqlite": (),
            "redis": ("network", "persistence"),
            "qdrant": ("network", "persistence", "similarity"),
            "in_memory": (),
            "faiss": ("index",),
            "file_persistent": ("continuity_evidence",),
        }[name]
        assert descriptor.capabilities.unclassified_keys == expected_unclassified, name
        for diagnostic in descriptor.capabilities.diagnostics:
            assert diagnostic["code"] == "E12-CP-002"
            assert diagnostic["severity"] == "warning"

    @pytest.mark.parametrize(
        "name",
        ["sqlite", "in_memory", "faiss", "file_persistent"],
    )
    def test_al_2_declared_to_negotiated_aligned(self, census, name):
        descriptor = describe_provider(
            census.providers[name],
            provider_id=name,
            provider_kind="test",
            provider_version="1.0.0",
        )
        negotiation = CapabilityNegotiator().negotiate(
            descriptor,
            requirements=[
                CapabilityRequirement("supports_write", CapabilityStrength.REQUIRED),
                CapabilityRequirement("supports_filters", CapabilityStrength.PREFERRED),
            ],
        )
        assert negotiation.satisfied is True
        assert not negotiation.required_unmet()

    def test_al_2_negotiation_rejects_unsupported_requirement_loudly(self, census):
        descriptor = describe_provider(
            census.providers["in_memory"],
            provider_id="in_memory",
            provider_kind="test",
            provider_version="1.0.0",
        )
        negotiation = CapabilityNegotiator().negotiate(
            descriptor,
            requirements=[
                CapabilityRequirement(
                    "supports_vector_search", CapabilityStrength.REQUIRED
                )
            ],
            loud=False,
        )
        assert negotiation.rejected is True
        unmet = negotiation.required_unmet()
        assert len(unmet) == 1
        assert unmet[0].requirement.name == "supports_vector_search"

    def test_al_3_declared_to_consumed_to_mechanics_aligned_offline(self, census):
        """Declared → negotiated → consumed → implemented for the four
        offline providers (Redis/Qdrant mechanics are environment-dependent
        and are only gated loudly, never invoked)."""
        offline = _offline_census()
        try:
            for name, provider in offline.providers.items():
                pipeline = CapabilityConsumptionPipeline(provider, provider_id=name)

                facts = pipeline.consume_write(_entry())
                assert facts.capability == "supports_write"
                facts = pipeline.consume_embedding("e14 probe")
                assert facts.capability == "supports_embedding"

                delete_facts = pipeline.consume_delete(namespace="e14", key="probe")
                # Delete outcome is explicit and observable (INV-9-12 discipline).
                assert delete_facts.result in (True, False)
                assert delete_facts.capability == "supports_delete"
        finally:
            offline.cleanup()

    def test_al_5_consumption_absence_is_loud_not_silent(self, census):
        # Redis/Qdrant declare no supports_delete and expose no mechanics:
        # consumption must fail loudly (E13-CON-001), never silently no-op.
        for name in ("redis", "qdrant"):
            pipeline = CapabilityConsumptionPipeline(
                census.providers[name], provider_id=name
            )
            with pytest.raises(CapabilityConsumptionError) as excinfo:
                pipeline.consume_delete(namespace="e14", key="probe")
            assert excinfo.value.failure_facts["code"] == "E13-CON-001"
            assert excinfo.value.failure_facts["severity"] == "violation"

    def test_al_5_vector_search_consumption_faiss_succeeds_qdrant_conflict(
        self, census
    ):
        # Faiss: declared + search_json mechanics → consumed successfully.
        faiss_pipeline = CapabilityConsumptionPipeline(
            census.providers["faiss"], provider_id="faiss"
        )
        faiss_pipeline.consume_write(_entry("e14-vs-1"))
        facts = faiss_pipeline.consume_vector_search(namespace="e14", query="probe")
        assert facts.capability == "supports_vector_search"

        # Qdrant: declaration truthful (server-side vector search via
        # retrieve/query_points) but the dedicated consumption surface maps
        # to search_json — the mismatch fails loudly (E13-CON-002), which is
        # the declared-fallbacks-only discipline working as ratified.
        qdrant_pipeline = CapabilityConsumptionPipeline(
            census.providers["qdrant"], provider_id="qdrant"
        )
        with pytest.raises(CapabilityConsumptionError) as excinfo:
            qdrant_pipeline.consume_vector_search(namespace="e14", query="probe")
        assert excinfo.value.failure_facts["code"] == "E13-CON-002"

    def test_al_5_generic_consumption_route_declared_not_ambient(self, census):
        """The declaration/mechanics surface mismatch (e.g. Qdrant's
        server-side vector search mapping to retrieve/query_points rather
        than search_json) has a declared, loud consumption route:
        ``consume_operation`` over the provider's own mechanics.  It is
        demonstrated here against offline mechanics (faiss write_json);
        against live Qdrant mechanics the same route executes
        environment-dependently — it is never an ambient fallback."""
        pipeline = CapabilityConsumptionPipeline(
            census.providers["faiss"], provider_id="faiss"
        )
        facts = pipeline.consume_operation(
            "supports_json_crud", "write_json", namespace="e14", key="route", value={"v": 1}
        )
        assert facts.capability == "supports_json_crud"
        assert facts.operation == "operation:write_json"
        # An undeclared capability fails the same gate loudly — the route is
        # declaration-gated, never ambient.
        with pytest.raises(CapabilityConsumptionError) as excinfo:
            pipeline.consume_operation(
                "supports_replay_streaming", "retrieve", "probe"
            )
        assert excinfo.value.failure_facts["code"] == "E13-CON-001"


# ── MA — misadvertisement dispositions (E14-3) ────────────────────────────────


class TestMisadvertisementDispositions:
    def test_ma_1_ma_3_fiass_compatible_finding_remediated(self):
        # E-S source evidence: no faiss import, no "faiss-compatible" claim.
        source = Path(FaissVectorMemoryBackend.__module__.replace(".", "/") + ".py")
        assert source.exists()
        text = source.read_text()
        assert "import faiss" not in text
        # The old claim survives only inside the explanatory remediation
        # comment; no live (non-comment) line carries it.
        live_claims = [
            line
            for line in text.splitlines()
            if OLD_FAISS_INDEX_CLAIM in line and not line.lstrip().startswith("#")
        ]
        assert live_claims == []
        assert REMEDIATED_FAISS_INDEX_CLAIM in text

    @pytest.mark.parametrize(
        "name",
        ["sqlite", "redis", "qdrant", "in_memory", "faiss", "file_persistent"],
    )
    def test_ma_2_no_provider_declares_derived_properties(self, census, name):
        caps = census.capabilities(name)
        for key in DERIVED_KEYS:
            assert key not in caps, (name, key)

    def test_ma_4_ma_5_persistence_claims_reaffirmed_as_unverified_not_removed(
        self, census
    ):
        """Disposition for the two standing E:10 Unverified findings: the
        claims are honest declarative facts (Class C); remediation requires
        deployment/operational evidence (E-D/E-O), not declaration edits.
        E:14 reaffirms them; E-T evidence here pins their continuation."""
        assert census.capabilities("redis")["persistence"] == "configurable"
        assert census.capabilities("qdrant")["persistence"] == "durable"

    def test_ma_5_delete_declaration_now_matches_mechanics_everywhere(self, census):
        for name, provider in census.providers.items():
            declared = census.capabilities(name).get("supports_delete")
            has_mechanics = callable(getattr(provider, "delete_json", None))
            assert bool(declared) == has_mechanics, name


# ── RP — replay survivability reassessment (E14-5) ────────────────────────────


class TestReplaySurvivabilityReassessment:
    @pytest.mark.parametrize(
        "name",
        ["sqlite", "redis", "qdrant", "in_memory", "faiss", "file_persistent"],
    )
    def test_rp_1_replay_survivability_is_never_provider_declared(
        self, census, name
    ):
        caps = census.capabilities(name)
        for key in DERIVED_KEYS:
            assert key not in caps, (name, key)
        # Continuity facts, where declared, remain Class C declarative
        # facts and never claim replay survivability.
        continuity = caps.get("continuity_class")
        if continuity is not None:
            assert "replay" not in str(continuity), (name, continuity)

    def test_rp_2_continuity_facts_declared_where_applicable(self, census):
        assert census.capabilities("faiss")["continuity_class"] == "execution-only"
        assert (
            census.capabilities("file_persistent")["continuity_class"]
            == "restart-survivable"
        )
        assert "durability_conditions" in census.capabilities("file_persistent")

    def test_rp_3_rp_4_rp_5_replay_sequence_survives_capability_aware_runtime(self):
        """E:11 principal sequence re-executed under the E:13 capability-aware
        runtime: persist → terminate → recreate → recover → replay → identity
        continuity, using only persisted state."""
        tmp = tempfile.TemporaryDirectory(prefix="e14-replay-")
        root = str(Path(tmp.name))
        correlation_id = "corr-e14-replay"
        try:
            registry_a = MemoryRegistry()
            provider_a = FilePersistentMemoryProvider(root)
            registry_a.register_durable_backend("file_persistent_test", provider_a, identity_version="1.0")
            runtime_a = CapabilityAwareMemoryRuntime(
                registry_a, boundary=MemoryBoundary(clock=lambda: FROZEN_CLOCK)
            )
            identity = _identity(correlation_id)
            for seq, text in enumerate(["e14: fact one", "e14: fact two"], start=1):
                runtime_a.persist(
                    "file_persistent_test",
                    MemoryWriteEntry(text=text),
                    identity,
                    entry_id=f"memory:{seq}",
                    replay_sequence=seq,
                    continuity_class=MemoryContinuityClass.RESTART_SURVIVABLE,
                )
            # Process termination.
            del runtime_a, registry_a, provider_a

            # Process recreated from persisted state only.
            registry_b = MemoryRegistry()
            provider_b = FilePersistentMemoryProvider(root)
            registry_b.register_durable_backend("file_persistent_test", provider_b, identity_version="1.0")
            runtime_b = CapabilityAwareMemoryRuntime(
                registry_b, boundary=MemoryBoundary(clock=lambda: FROZEN_CLOCK_LATER)
            )
            recovered = runtime_b.recover("file_persistent_test")
            assert recovered["recovery"]["recovered"] == 2
            assert recovered["recovery"]["rejected"] == 0

            replayed = runtime_b.replay(
                "file_persistent_test", correlation_id=correlation_id
            )
            assert replayed["identity_continuous"] is True
            assert replayed["plan"]["correlation_id"] == correlation_id
            assert replayed["plan"]["selected_ids"] == ["memory:1", "memory:2"]
            assert replayed["validation"]["execution_id_match"] is True
            assert provider_b.store_path().exists()
        finally:
            tmp.cleanup()


# ── FIN — outstanding findings (E14-6) ────────────────────────────────────────


class _FilterIgnoringBackend:
    """Backend without ``read_json`` whose ``retrieve`` ignores filters and
    returns stored entries — reproduces the INV-9-8 wrong-key hazard shape."""

    def __init__(self) -> None:
        self.stored: list[MemoryEntry] = []

    def embed(self, text: str) -> EmbeddingVector:
        return EmbeddingVector((0.1,))

    def retrieve(self, query: str, *, top_k: int = 10, filters=None):  # noqa: ANN001
        return list(self.stored[:top_k])

    def score(
        self, query_embedding: EmbeddingVector, entries: list[MemoryEntry]
    ) -> list:
        from chorais.memory.models import ScoredEntry

        return [
            ScoredEntry(entry=e, score=1.0 / (i + 1), rank=0)
            for i, e in enumerate(entries)
        ]

    def write(self, entry: MemoryEntry) -> None:
        self.stored.append(entry)

    def capabilities(self) -> Mapping[str, Any]:
        return {"supports_write": True}


class _LegacyAdapter(MemoryAdapter):
    """A legacy MemoryAdapter-subclass provider registered alongside
    backend-style providers (INV-E13-7 runtime acceptance shape)."""

    def retrieve(self, query: str, context: Any) -> list:
        return []

    def embed(self, text: str, context: Any) -> EmbeddingVector:
        return EmbeddingVector((0.0,) * 4)

    def write(self, entry, context: Any) -> None:
        return None

    def capabilities(self) -> Mapping[str, Any]:
        return {"supports_write": True}


class TestRuntimeAlignmentFindings:
    def test_fin_1_inv_e13_7_registry_accepts_both_provider_styles(self):
        """INV-E13-7 remediation: MemoryRegistry registers backend-style
        providers *and* legacy MemoryAdapter subclasses at runtime — the
        type-level acceptance now matches the runtime reality (no
        type: ignore required)."""
        registry = MemoryRegistry()
        registry.register("legacy_adapter", _LegacyAdapter(), identity_version="1.0")
        registry.register_ephemeral_backend("backend_style", InMemoryMemoryBackend(), identity_version="1.0")
        assert isinstance(registry.get("legacy_adapter"), _LegacyAdapter)
        assert isinstance(registry.get("backend_style"), InMemoryMemoryBackend)
        assert registry.backend_kind("backend_style") == "ephemeral"

    def test_fin_1_legacy_adapter_and_backend_share_registry_surface(self):
        registry = MemoryRegistry()
        registry.register("legacy_adapter", _LegacyAdapter(), identity_version="1.0")
        registry.register_ephemeral_backend("backend_style", InMemoryMemoryBackend(), identity_version="1.0")
        for name in ("legacy_adapter", "backend_style"):
            entry = registry.get(name)
            caps_fn = getattr(entry, "capabilities")
            assert callable(caps_fn)
            caps: Mapping[str, Any] = cast(Mapping[str, Any], caps_fn())
            assert caps["supports_write"] is True
            assert registry.get_capabilities(name) is not None

    def test_fin_2_inv_9_8_wrong_key_read_returns_not_found(self):
        """The read_json fallback on a backend without read_json must never
        return a different key's value when filters are ignored."""
        namespace = build_persona_namespace("persona-e14")
        backend = _FilterIgnoringBackend()
        # An unrelated key's entry is what a filter-ignoring backend would
        # return for any query.
        backend.stored.append(
            MemoryEntry(
                id=f"{namespace}:unrelated",
                text='{"secret": "other-key-value"}',
                source="e14-test",
                timestamp=FROZEN_CLOCK,
                metadata={"namespace": namespace, "key": "unrelated"},
            )
        )
        memory = MemoryRegistry()
        memory.register("filter_ignoring", backend, identity_version="1.0")
        hub = RuntimeRegistryHub(
            providers=ProviderRegistry(),
            memory=memory,
            safety=SafetyRegistry(),
        )
        runtime = MemoryRuntime(hub=hub)

        result = runtime.read_json("filter_ignoring", persona_id="persona-e14", key="wanted")
        assert result.payload is None  # not found — never the other key's value

        required = runtime.read_json(
            "filter_ignoring", persona_id="persona-e14", key="wanted", required=False
        )
        assert required.payload is None

    def test_fin_2_inv_9_8_matching_identity_still_returns_value(self):
        namespace = build_persona_namespace("persona-e14")
        backend = _FilterIgnoringBackend()
        backend.stored.append(
            MemoryEntry(
                id=f"{namespace}:wanted",
                text='{"answer": 42}',
                source="e14-test",
                timestamp=FROZEN_CLOCK,
                metadata={"namespace": namespace, "key": "wanted"},
            )
        )
        memory = MemoryRegistry()
        memory.register("filter_ignoring", backend, identity_version="1.0")
        hub = RuntimeRegistryHub(
            providers=ProviderRegistry(),
            memory=memory,
            safety=SafetyRegistry(),
        )
        runtime = MemoryRuntime(hub=hub)

        result = runtime.read_json("filter_ignoring", persona_id="persona-e14", key="wanted")
        assert result.payload == {"answer": 42}

    def test_fin_3_fiass_delete_consumption_explicit_outcome(self, census):
        pipeline = CapabilityConsumptionPipeline(
            census.providers["faiss"], provider_id="faiss"
        )
        facts_missing = pipeline.consume_delete(namespace="e14", key="absent")
        assert facts_missing.result is False  # explicit, observable absence
        census.providers["faiss"].write_json(
            namespace="e14", key="present", value={"v": 1}
        )
        facts_present = pipeline.consume_delete(namespace="e14", key="present")
        assert facts_present.result is True


# ── ADR — architecture protection (E14-7 / ADR-1..5) ──────────────────────────


class TestArchitectureProtection:
    def test_adr_1_2_boundary_still_owns_persistence_semantics(self):
        """Remediation did not move persistence ownership: providers expose
        mechanics; the boundary (write pipeline) remains the authoritative
        ownership surface — verified here via the E:11 file provider still
        persisting through the capability-aware runtime path."""
        tmp = tempfile.TemporaryDirectory(prefix="e14-adr-")
        try:
            registry = MemoryRegistry()
            provider = FilePersistentMemoryProvider(str(Path(tmp.name)))
            registry.register_durable_backend("file_persistent_test", provider, identity_version="1.0")
            runtime = CapabilityAwareMemoryRuntime(
                registry, boundary=MemoryBoundary(clock=lambda: FROZEN_CLOCK)
            )
            result = runtime.persist(
                "file_persistent_test",
                MemoryWriteEntry(text="boundary ownership unchanged"),
                _identity("corr-e14-adr"),
                entry_id="memory:1",
                replay_sequence=1,
                continuity_class=MemoryContinuityClass.RESTART_SURVIVABLE,
            )
            assert result["persistence"]["lifecycle_state"] == "persistent"
            assert provider.store_path().exists()
        finally:
            tmp.cleanup()

    def test_adr_4_remediations_are_class_b_declarations_only(self, census):
        """Every E:14 remediation added Class B behavioural declarations
        (supports_delete) or corrected Class C facts (index,
        continuity_class) — no new capability classes, no vocabulary
        rewrites, no ADR changes."""
        for name in census.providers:
            caps = census.capabilities(name)
            for key in caps:
                assert not key.startswith("supports_replay"), (name, key)
        # No provider gained capabilities beyond the ratified vocabulary.
        faiss_caps = census.capabilities("faiss")
        assert set(faiss_caps) == {
            "supports_write",
            "supports_filters",
            "supports_embedding",
            "supports_json_crud",
            "supports_vector_search",
            "supports_delete",
            "index",
            "continuity_class",
        }
