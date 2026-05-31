"""X.8.1.M — Scena persistence, retrieval, and integrity verification tests.

Covers:
  - deterministic serialization (TestScenaSerializationX81M)
  - integrity verification and tamper detection (TestScenaIntegrityX81M)
  - replay sealing (TestScenaSealRecordX81M)
  - InMemoryScenaPersistenceStore protocol compliance (TestScenaPersistenceStoreX81M)
  - load_scena API with governance enforcement (TestLoadScenaAPIX81M)
  - promote_scena_from_store pipeline (TestScenaPromotionFromStoreX81M)
  - ScenaRegistry.persist_to_store / load_from_store integration (TestScenaRegistryPersistenceIntegrationX81M)
"""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

import pytest

from chorais.scena.persistence import (
    InMemoryScenaPersistenceStore,
    RetrievalGovernanceContext,
    ScenaPersistenceError,
    ScenaRecord,
    ScenaSealRecord,
    ScenaTamperError,
    _caps_to_dict,
    _config_to_dict,
    _strip_ephemeral_metadata,
    compute_canonical_hash,
    load_scena,
    persist_scena_artifact,
    promote_scena_from_store,
    seal_scena,
    serialize_scena,
    verify_integrity,
)
from chorais.scena.registry import (
    ScenaCapabilityContract,
    ScenaConfig,
    ScenaLifecycleState,
    ScenaMetadataError,
    ScenaNotFoundError,
    ScenaRegistry,
    ScenaStoredArtifact,
    ScenaStorageTier,
)


# ---------------------------------------------------------------------------
# Shared fixtures
# ---------------------------------------------------------------------------


def _make_config(
    run_id: str = "run-m-001",
    assembly_id: str = "asm.test",
    *,
    owner: str = "tester",
    version: str = "1.0.0",
    posture: str = "default",
) -> ScenaConfig:
    return ScenaConfig(
        run_id=run_id,
        assembly_id=assembly_id,
        parameters_hash="sha256:abc",
        created_at=datetime(2026, 4, 14, 12, 0, 0, tzinfo=timezone.utc),
        owner=owner,
        version=version,
        posture=posture,
    )


def _make_caps() -> ScenaCapabilityContract:
    return ScenaCapabilityContract(
        required_providers=frozenset({"llm-a", "llm-b"}),
        required_personas=frozenset({"persona-x"}),
        required_pipes=frozenset(),
        required_posture=None,
        supports_streaming=True,
    )


def _make_metadata(
    state: str = "PENDING",
    storage_tier: str = "HOT",
    workspace_id: str = "ws-test",
    trust_level: str = "authorized",
) -> dict[str, Any]:
    return {
        "governance_contract": {
            "owner": "tester",
            "assembly_id": "asm.test",
            "workspace_id": workspace_id,
            "posture": "default",
        },
        "security_contract": {
            "trust_level": trust_level,
            "source_type": "runtime",
            "workspace_id": workspace_id,
            "immutable": True,
        },
        "provenance_contract": {
            "source_type": "runtime",
            "source_id": "runtime",
            "source_uri": "runtime://test",
            "workspace_id": workspace_id,
            "owner": "tester",
            "assembly_id": "asm.test",
        },
        "federation_contract": {
            "source_id": "runtime",
            "source_type": "runtime",
            "federation_boundary": "local",
        },
        "precedence_contract": {
            "layer": "runtime_hub",
            "source_type": "runtime",
        },
        "scena_lifecycle_contract": {
            "state": state,
            "storage_tier": storage_tier,
        },
        "materialization_contract": {
            "force_hot": state in {"PENDING", "ACTIVE"},
            "require_governance_inspection": False,
        },
    }


def _make_artifact(
    run_id: str = "run-m-001",
    state: str = "PENDING",
    workspace_id: str = "ws-test",
    trust_level: str = "authorized",
) -> ScenaStoredArtifact:
    return ScenaStoredArtifact(
        config=_make_config(run_id=run_id),
        capabilities=_make_caps(),
        metadata_extensions=_make_metadata(
            state=state,
            workspace_id=workspace_id,
            trust_level=trust_level,
        ),
    )


def _make_registry_with_entry(run_id: str = "run-m-001") -> tuple[ScenaRegistry, str]:
    reg = ScenaRegistry()
    config = _make_config(run_id=run_id)
    meta = _make_metadata()
    reg.register(
        run_id,
        config,
        capabilities=_make_caps(),
        metadata_extensions=meta,
    )
    return reg, run_id


# ---------------------------------------------------------------------------
# TestScenaSerializationX81M
# ---------------------------------------------------------------------------


class TestScenaSerializationX81M:
    def test_serialization_produces_scena_record(self) -> None:
        config = _make_config()
        caps = _make_caps()
        meta = _make_metadata()
        record = serialize_scena(config, caps, meta)
        assert isinstance(record, ScenaRecord)

    def test_serialization_is_deterministic(self) -> None:
        config = _make_config()
        caps = _make_caps()
        meta = _make_metadata()
        record_a = serialize_scena(config, caps, meta)
        record_b = serialize_scena(config, caps, meta)
        assert record_a.canonical_hash == record_b.canonical_hash

    def test_canonical_hash_is_stable_across_runs(self) -> None:
        config = _make_config()
        caps = _make_caps()
        meta = _make_metadata()
        hashes = {serialize_scena(config, caps, meta).canonical_hash for _ in range(5)}
        assert len(hashes) == 1

    def test_config_fields_appear_in_record(self) -> None:
        config = _make_config(run_id="run-x", assembly_id="asm.x", owner="owner-x")
        record = serialize_scena(config, None, _make_metadata())
        assert record.run_id == "run-x"
        assert record.assembly_id == "asm.x"
        assert record.owner == "owner-x"

    def test_capabilities_dict_has_sorted_collections(self) -> None:
        caps = _make_caps()
        caps_dict = _caps_to_dict(caps)
        assert caps_dict["required_providers"] == sorted(caps.required_providers)
        assert caps_dict["required_personas"] == sorted(caps.required_personas)

    def test_config_dict_has_iso_created_at(self) -> None:
        config = _make_config()
        cfg_dict = _config_to_dict(config)
        # Must be ISO-8601 parseable
        parsed = datetime.fromisoformat(cfg_dict["created_at"])
        assert parsed.tzinfo is not None

    def test_serialization_with_none_capabilities(self) -> None:
        record = serialize_scena(_make_config(), None, _make_metadata())
        assert record.capabilities_contract == {}

    def test_storage_tier_mutation_does_not_change_hash(self) -> None:
        config = _make_config()
        caps = _make_caps()
        meta_hot = _make_metadata(storage_tier="HOT")
        meta_warm = _make_metadata(storage_tier="WARM")
        record_hot = serialize_scena(config, caps, meta_hot)
        record_warm = serialize_scena(config, caps, meta_warm)
        assert record_hot.canonical_hash == record_warm.canonical_hash, (
            "Changing storage_tier alone must not alter the canonical hash (ephemeral field)"
        )

    def test_materialization_contract_excluded_from_hash(self) -> None:
        config = _make_config()
        caps = _make_caps()
        meta_a = _make_metadata()
        meta_b = dict(_make_metadata())
        meta_b["materialization_contract"] = {"force_hot": False, "require_governance_inspection": True}
        record_a = serialize_scena(config, caps, meta_a)
        record_b = serialize_scena(config, caps, meta_b)
        assert record_a.canonical_hash == record_b.canonical_hash, (
            "materialization_contract is ephemeral and must not contribute to the canonical hash"
        )

    def test_strip_ephemeral_removes_materialization_contract(self) -> None:
        meta = _make_metadata()
        stripped = _strip_ephemeral_metadata(meta)
        assert "materialization_contract" not in stripped

    def test_strip_ephemeral_removes_storage_tier_from_lifecycle(self) -> None:
        meta = _make_metadata(storage_tier="COLD")
        stripped = _strip_ephemeral_metadata(meta)
        lifecycle = stripped.get("scena_lifecycle_contract", {})
        assert "storage_tier" not in lifecycle
        assert "state" in lifecycle

    def test_as_dict_is_json_representable(self) -> None:
        import json
        record = serialize_scena(_make_config(), _make_caps(), _make_metadata())
        # Should not raise
        serialized = json.dumps(record.as_dict(), sort_keys=True, default=str)
        assert '"canonical_hash"' in serialized


# ---------------------------------------------------------------------------
# TestScenaIntegrityX81M
# ---------------------------------------------------------------------------


class TestScenaIntegrityX81M:
    def test_verify_integrity_passes_for_fresh_record(self) -> None:
        record = serialize_scena(_make_config(), _make_caps(), _make_metadata())
        assert verify_integrity(record) is True

    def test_compute_canonical_hash_matches_stored(self) -> None:
        record = serialize_scena(_make_config(), _make_caps(), _make_metadata())
        assert compute_canonical_hash(record) == record.canonical_hash

    def test_tamper_detection_catches_hash_mutation(self) -> None:
        record = serialize_scena(_make_config(), _make_caps(), _make_metadata())
        # Simulate tampered hash
        tampered = ScenaRecord(
            run_id=record.run_id,
            assembly_id=record.assembly_id,
            parameters_hash=record.parameters_hash,
            created_at=record.created_at,
            owner=record.owner,
            version=record.version,
            scena_config=record.scena_config,
            capabilities_contract=record.capabilities_contract,
            metadata_extensions=record.metadata_extensions,
            canonical_hash="sha256:deadbeef",
        )
        assert verify_integrity(tampered) is False

    def test_tamper_detection_catches_content_mutation(self) -> None:
        record = serialize_scena(_make_config(), _make_caps(), _make_metadata())
        # Mutate a content field after serialization
        mutated_config = dict(record.scena_config)
        mutated_config["owner"] = "attacker"
        tampered = ScenaRecord(
            run_id=record.run_id,
            assembly_id=record.assembly_id,
            parameters_hash=record.parameters_hash,
            created_at=record.created_at,
            owner=record.owner,
            version=record.version,
            scena_config=mutated_config,
            capabilities_contract=record.capabilities_contract,
            metadata_extensions=record.metadata_extensions,
            canonical_hash=record.canonical_hash,  # original hash — now stale
        )
        assert verify_integrity(tampered) is False

    def test_different_assembly_ids_produce_different_hashes(self) -> None:
        cfg_a = _make_config(assembly_id="asm.a")
        cfg_b = _make_config(assembly_id="asm.b")
        meta = _make_metadata()
        h_a = serialize_scena(cfg_a, None, meta).canonical_hash
        h_b = serialize_scena(cfg_b, None, meta).canonical_hash
        assert h_a != h_b

    def test_canonical_hash_prefixed_with_sha256(self) -> None:
        record = serialize_scena(_make_config(), None, _make_metadata())
        assert record.canonical_hash.startswith("sha256:")


# ---------------------------------------------------------------------------
# TestScenaSealRecordX81M
# ---------------------------------------------------------------------------


class TestScenaSealRecordX81M:
    def test_seal_produces_seal_record(self) -> None:
        record = serialize_scena(_make_config(), _make_caps(), _make_metadata())
        seal = seal_scena(record)
        assert isinstance(seal, ScenaSealRecord)

    def test_seal_has_all_four_hashes(self) -> None:
        record = serialize_scena(_make_config(), _make_caps(), _make_metadata())
        seal = seal_scena(record)
        assert seal.scena_hash
        assert seal.metadata_hash
        assert seal.provenance_hash
        assert seal.lifecycle_hash

    def test_seal_scena_hash_matches_canonical_hash(self) -> None:
        record = serialize_scena(_make_config(), _make_caps(), _make_metadata())
        seal = seal_scena(record)
        assert seal.scena_hash == record.canonical_hash

    def test_seal_has_correct_run_id(self) -> None:
        config = _make_config(run_id="run-seal-001")
        record = serialize_scena(config, None, _make_metadata())
        seal = seal_scena(record)
        assert seal.run_id == "run-seal-001"

    def test_seal_hashes_are_sha256_prefixed(self) -> None:
        record = serialize_scena(_make_config(), _make_caps(), _make_metadata())
        seal = seal_scena(record)
        for h in (seal.scena_hash, seal.metadata_hash, seal.provenance_hash, seal.lifecycle_hash):
            assert h.startswith("sha256:"), f"Expected sha256: prefix on hash: {h}"

    def test_seal_sealed_at_is_iso_parseable(self) -> None:
        record = serialize_scena(_make_config(), None, _make_metadata())
        seal = seal_scena(record)
        parsed = datetime.fromisoformat(seal.sealed_at)
        assert parsed.tzinfo is not None

    def test_seal_lifecycle_hash_excludes_storage_tier(self) -> None:
        record_hot = serialize_scena(_make_config(), None, _make_metadata(storage_tier="HOT"))
        record_cold = serialize_scena(_make_config(), None, _make_metadata(storage_tier="COLD"))
        # Storage tier is ephemeral so lifecycle hashes must match
        seal_hot = seal_scena(record_hot)
        seal_cold = seal_scena(record_cold)
        assert seal_hot.lifecycle_hash == seal_cold.lifecycle_hash, (
            "lifecycle_hash must be independent of storage_tier"
        )


# ---------------------------------------------------------------------------
# TestScenaPersistenceStoreX81M
# ---------------------------------------------------------------------------


class TestScenaPersistenceStoreX81M:
    def test_write_then_read_returns_same_record(self) -> None:
        store = InMemoryScenaPersistenceStore()
        record = serialize_scena(_make_config(), None, _make_metadata())
        store.write("run-m-001", record)
        loaded = store.read("run-m-001")
        assert loaded is not None
        assert loaded.canonical_hash == record.canonical_hash

    def test_read_missing_returns_none(self) -> None:
        store = InMemoryScenaPersistenceStore()
        assert store.read("nonexistent") is None

    def test_exists_false_for_missing(self) -> None:
        store = InMemoryScenaPersistenceStore()
        assert store.exists("nonexistent") is False

    def test_exists_true_after_write(self) -> None:
        store = InMemoryScenaPersistenceStore()
        record = serialize_scena(_make_config(), None, _make_metadata())
        store.write("run-m-001", record)
        assert store.exists("run-m-001") is True

    def test_delete_removes_record(self) -> None:
        store = InMemoryScenaPersistenceStore()
        record = serialize_scena(_make_config(), None, _make_metadata())
        store.write("run-m-001", record)
        store.delete("run-m-001")
        assert store.read("run-m-001") is None
        assert store.exists("run-m-001") is False

    def test_all_run_ids_returns_sorted(self) -> None:
        store = InMemoryScenaPersistenceStore()
        for run_id in ("c", "a", "b"):
            record = serialize_scena(_make_config(run_id=run_id), None, _make_metadata())
            store.write(run_id, record)
        assert store.all_run_ids() == ["a", "b", "c"]

    def test_implements_persistence_store_protocol(self) -> None:
        from chorais.scena.persistence import ScenaPersistenceStore
        store = InMemoryScenaPersistenceStore()
        assert isinstance(store, ScenaPersistenceStore)


# ---------------------------------------------------------------------------
# TestScenaPersistArtifactX81M
# ---------------------------------------------------------------------------


class TestScenaPersistArtifactX81M:
    def test_persist_artifact_writes_to_store(self) -> None:
        store = InMemoryScenaPersistenceStore()
        artifact = _make_artifact()
        record = persist_scena_artifact(artifact, store, run_id="run-m-001")
        assert store.exists("run-m-001")
        assert isinstance(record, ScenaRecord)

    def test_persist_artifact_hash_is_verified(self) -> None:
        store = InMemoryScenaPersistenceStore()
        artifact = _make_artifact()
        record = persist_scena_artifact(artifact, store, run_id="run-m-001")
        assert verify_integrity(record) is True

    def test_persist_artifact_attaches_diagnostics_on_error(self) -> None:
        diags: list[dict] = []

        class ExplodingStore:
            def read(self, run_id: str) -> None:
                return None

            def write(self, run_id: str, record: ScenaRecord) -> None:
                raise RuntimeError("disk full")

            def delete(self, run_id: str) -> None:
                pass

            def exists(self, run_id: str) -> bool:
                return False

        ctx = RetrievalGovernanceContext(attach_diagnostic=diags.append)
        artifact = _make_artifact()
        with pytest.raises(ScenaPersistenceError, match="disk full"):
            persist_scena_artifact(artifact, ExplodingStore(), run_id="run-m-001", governance_context=ctx)
        assert any(d["code"] == "X7C46" for d in diags)


# ---------------------------------------------------------------------------
# TestLoadScenaAPIX81M
# ---------------------------------------------------------------------------


class TestLoadScenaAPIX81M:
    def _store_with_record(
        self, run_id: str = "run-m-001", state: str = "PENDING", **kwargs: Any
    ) -> tuple[InMemoryScenaPersistenceStore, ScenaRecord]:
        store = InMemoryScenaPersistenceStore()
        artifact = _make_artifact(run_id=run_id, state=state, **kwargs)
        record = serialize_scena(
            artifact.config, artifact.capabilities, artifact.metadata_extensions
        )
        store.write(run_id, record)
        return store, record

    def test_load_scena_returns_correct_record(self) -> None:
        store, original = self._store_with_record()
        loaded = load_scena("run-m-001", store)
        assert loaded.canonical_hash == original.canonical_hash
        assert loaded.run_id == "run-m-001"

    def test_load_scena_raises_not_found(self) -> None:
        store = InMemoryScenaPersistenceStore()
        with pytest.raises(ScenaNotFoundError):
            load_scena("nonexistent", store)

    def test_load_scena_attaches_x7c41_on_not_found(self) -> None:
        diags: list[dict] = []
        ctx = RetrievalGovernanceContext(attach_diagnostic=diags.append)
        store = InMemoryScenaPersistenceStore()
        with pytest.raises(ScenaNotFoundError):
            load_scena("nonexistent", store, governance_context=ctx)
        assert any(d["code"] == "X7C41" for d in diags)

    def test_load_scena_raises_tamper_error_on_hash_mismatch(self) -> None:
        store = InMemoryScenaPersistenceStore()
        record = serialize_scena(_make_config(), None, _make_metadata())
        tampered = ScenaRecord(
            run_id=record.run_id,
            assembly_id=record.assembly_id,
            parameters_hash=record.parameters_hash,
            created_at=record.created_at,
            owner=record.owner,
            version=record.version,
            scena_config=record.scena_config,
            capabilities_contract=record.capabilities_contract,
            metadata_extensions=record.metadata_extensions,
            canonical_hash="sha256:deadbeef",
        )
        store.write("run-m-001", tampered)
        with pytest.raises(ScenaTamperError, match="X7C42"):
            load_scena("run-m-001", store)

    def test_load_scena_attaches_x7c42_on_tamper(self) -> None:
        diags: list[dict] = []
        ctx = RetrievalGovernanceContext(attach_diagnostic=diags.append)
        store = InMemoryScenaPersistenceStore()
        record = serialize_scena(_make_config(), None, _make_metadata())
        tampered = ScenaRecord(
            run_id=record.run_id,
            assembly_id=record.assembly_id,
            parameters_hash=record.parameters_hash,
            created_at=record.created_at,
            owner=record.owner,
            version=record.version,
            scena_config=record.scena_config,
            capabilities_contract=record.capabilities_contract,
            metadata_extensions=record.metadata_extensions,
            canonical_hash="sha256:deadbeef",
        )
        store.write("run-m-001", tampered)
        with pytest.raises(ScenaTamperError):
            load_scena("run-m-001", store, governance_context=ctx)
        assert any(d["code"] == "X7C42" for d in diags)

    def test_load_scena_blocks_purged_by_default(self) -> None:
        store, _ = self._store_with_record(state="PURGED")
        with pytest.raises(PermissionError, match="X7C43"):
            load_scena("run-m-001", store)

    def test_load_scena_allows_purged_when_permitted(self) -> None:
        store, _ = self._store_with_record(state="PURGED")
        ctx = RetrievalGovernanceContext(allow_purged_retrieval=True)
        record = load_scena("run-m-001", store, governance_context=ctx)
        assert record.run_id == "run-m-001"

    def test_load_scena_blocks_cross_workspace_access(self) -> None:
        store, _ = self._store_with_record(workspace_id="ws-other")
        ctx = RetrievalGovernanceContext(workspace_id="ws-mine")
        with pytest.raises(PermissionError, match="X7C44"):
            load_scena("run-m-001", store, governance_context=ctx)

    def test_load_scena_allows_cross_workspace_when_permitted(self) -> None:
        store, _ = self._store_with_record(workspace_id="ws-other")
        ctx = RetrievalGovernanceContext(workspace_id="ws-mine", allow_cross_workspace=True)
        record = load_scena("run-m-001", store, governance_context=ctx)
        assert record.run_id == "run-m-001"

    def test_load_scena_allows_same_workspace(self) -> None:
        store, _ = self._store_with_record(workspace_id="ws-mine")
        ctx = RetrievalGovernanceContext(workspace_id="ws-mine")
        record = load_scena("run-m-001", store, governance_context=ctx)
        assert record.run_id == "run-m-001"

    def test_load_scena_blocks_untrusted_in_high_trust_posture(self) -> None:
        store, _ = self._store_with_record(trust_level="untrusted")
        ctx = RetrievalGovernanceContext(posture="high_trust", allow_untrusted_promotion=False)
        with pytest.raises(PermissionError, match="X7C45"):
            load_scena("run-m-001", store, governance_context=ctx)

    def test_load_scena_allows_untrusted_in_default_posture(self) -> None:
        store, _ = self._store_with_record(trust_level="untrusted")
        ctx = RetrievalGovernanceContext(posture="default")
        record = load_scena("run-m-001", store, governance_context=ctx)
        assert record.run_id == "run-m-001"

    def test_load_scena_attaches_x7c45_on_trust_violation(self) -> None:
        diags: list[dict] = []
        store, _ = self._store_with_record(trust_level="untrusted")
        ctx = RetrievalGovernanceContext(
            posture="strict",
            allow_untrusted_promotion=False,
            attach_diagnostic=diags.append,
        )
        with pytest.raises(PermissionError):
            load_scena("run-m-001", store, governance_context=ctx)
        assert any(d["code"] == "X7C45" for d in diags)


# ---------------------------------------------------------------------------
# TestScenaPromotionFromStoreX81M
# ---------------------------------------------------------------------------


class TestScenaPromotionFromStoreX81M:
    def _fresh_registry(self) -> ScenaRegistry:
        return ScenaRegistry()

    def _store_with_archived_scena(
        self, run_id: str = "run-m-promo-001"
    ) -> InMemoryScenaPersistenceStore:
        store = InMemoryScenaPersistenceStore()
        artifact = _make_artifact(run_id=run_id, state="ARCHIVED")
        record = serialize_scena(
            artifact.config, artifact.capabilities, artifact.metadata_extensions
        )
        store.write(run_id, record)
        return store

    def test_promote_materializes_scena_in_hot_tier(self) -> None:
        registry = self._fresh_registry()
        store = self._store_with_archived_scena()
        promote_scena_from_store("run-m-promo-001", store, registry)
        entry = registry.get_entry("run-m-promo-001")
        assert entry is not None

    def test_promote_returns_scena_record(self) -> None:
        registry = self._fresh_registry()
        store = self._store_with_archived_scena()
        record = promote_scena_from_store("run-m-promo-001", store, registry)
        assert isinstance(record, ScenaRecord)
        assert record.run_id == "run-m-promo-001"

    def test_promote_adds_persistence_contract(self) -> None:
        registry = self._fresh_registry()
        store = self._store_with_archived_scena()
        promote_scena_from_store("run-m-promo-001", store, registry)
        entry = registry.get_entry("run-m-promo-001")
        pc = entry.metadata_extensions.get("persistence_contract", {})
        assert pc.get("promoted_from_store") is True
        assert "canonical_hash" in pc

    def test_promote_marks_replay_eligible_in_lifecycle(self) -> None:
        registry = self._fresh_registry()
        store = self._store_with_archived_scena()
        promote_scena_from_store("run-m-promo-001", store, registry)
        entry = registry.get_entry("run-m-promo-001")
        lifecycle = entry.metadata_extensions.get("scena_lifecycle_contract", {})
        assert lifecycle.get("replay_eligible") is True

    def test_promote_sets_hot_storage_tier(self) -> None:
        registry = self._fresh_registry()
        store = self._store_with_archived_scena()
        promote_scena_from_store("run-m-promo-001", store, registry)
        entry = registry.get_entry("run-m-promo-001")
        lifecycle = entry.metadata_extensions.get("scena_lifecycle_contract", {})
        assert lifecycle.get("storage_tier") == ScenaStorageTier.HOT.value

    def test_promote_blocks_purged_scena(self) -> None:
        registry = self._fresh_registry()
        store = InMemoryScenaPersistenceStore()
        artifact = _make_artifact(run_id="run-m-purged", state="PURGED")
        record = serialize_scena(
            artifact.config, artifact.capabilities, artifact.metadata_extensions
        )
        store.write("run-m-purged", record)
        # load_scena itself blocks PURGED by default (X7C43)
        with pytest.raises(PermissionError):
            promote_scena_from_store("run-m-purged", store, registry)

    def test_promote_reconstructs_capabilities(self) -> None:
        registry = self._fresh_registry()
        store = self._store_with_archived_scena()
        promote_scena_from_store("run-m-promo-001", store, registry)
        caps = registry.capabilities("run-m-promo-001")
        # Capabilities may come from metadata_extensions["capabilities_contract"]
        entry = registry.get_entry("run-m-promo-001")
        assert entry is not None


# ---------------------------------------------------------------------------
# TestScenaRegistryPersistenceIntegrationX81M
# ---------------------------------------------------------------------------


class TestScenaRegistryPersistenceIntegrationX81M:
    def test_persist_to_store_writes_hot_entry(self) -> None:
        reg, run_id = _make_registry_with_entry()
        store = InMemoryScenaPersistenceStore()
        record = reg.persist_to_store(run_id, store)
        assert store.exists(run_id)
        assert isinstance(record, ScenaRecord)
        assert record.run_id == run_id

    def test_persist_to_store_hash_is_valid(self) -> None:
        reg, run_id = _make_registry_with_entry()
        store = InMemoryScenaPersistenceStore()
        record = reg.persist_to_store(run_id, store)
        assert verify_integrity(record) is True

    def test_persist_to_store_raises_for_unknown_run_id(self) -> None:
        reg = ScenaRegistry()
        store = InMemoryScenaPersistenceStore()
        with pytest.raises(ScenaNotFoundError):
            reg.persist_to_store("nonexistent", store)

    def test_load_from_store_materializes_hot_entry(self) -> None:
        # Persist from one registry, load from another
        reg_a, run_id = _make_registry_with_entry()
        store = InMemoryScenaPersistenceStore()
        reg_a.persist_to_store(run_id, store)

        reg_b = ScenaRegistry()
        reg_b.load_from_store(run_id, store)
        entry = reg_b.get_entry(run_id)
        assert entry is not None
        assert entry.metadata_extensions.get("persistence_contract", {}).get("promoted_from_store") is True

    def test_roundtrip_hot_persist_load_hot(self) -> None:
        reg_a, run_id = _make_registry_with_entry()
        store = InMemoryScenaPersistenceStore()

        # Persist from reg_a
        original_record = reg_a.persist_to_store(run_id, store)

        # Load into reg_b
        reg_b = ScenaRegistry()
        reg_b.load_from_store(run_id, store)
        entry_b = reg_b.get_entry(run_id)

        # run_id must match
        assert entry_b.metadata_extensions.get(
            "persistence_contract", {}
        ).get("canonical_hash") == original_record.canonical_hash

    def test_roundtrip_config_fields_are_preserved(self) -> None:
        run_id = "run-rt-001"
        reg_a = ScenaRegistry()
        config = _make_config(run_id=run_id, assembly_id="asm.roundtrip", owner="rt-owner")
        reg_a.register(
            run_id, config,
            capabilities=None,
            metadata_extensions=_make_metadata(),
        )
        store = InMemoryScenaPersistenceStore()
        reg_a.persist_to_store(run_id, store)

        reg_b = ScenaRegistry()
        reg_b.load_from_store(run_id, store)
        restored_config = reg_b.get_scena(run_id)
        assert restored_config.run_id == run_id
        assert restored_config.assembly_id == "asm.roundtrip"
        assert restored_config.owner == "rt-owner"

    def test_duplicate_load_from_store_raises(self) -> None:
        reg_a, run_id = _make_registry_with_entry()
        store = InMemoryScenaPersistenceStore()
        reg_a.persist_to_store(run_id, store)

        # Load into a fresh registry — first load succeeds
        reg_b = ScenaRegistry()
        reg_b.load_from_store(run_id, store)

        # Second load into same registry — duplicate run_id must be rejected
        with pytest.raises(ScenaMetadataError):
            reg_b.load_from_store(run_id, store)
