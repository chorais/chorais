"""
ECOS-E:12 governance surface tests.

Demonstrate the commission's testing requirements:

* capability projection (classification against the ADR-0114 taxonomy),
* condition projection (expression-only, serialisable),
* metadata persistence and recovery (to_dict → JSON → from_dict equality),
* metadata inspection (deterministic inspection views),
* continuity / durability descriptor realisation,
* the facts-not-verdicts guard on governance metadata,
* read-only derivative registry projection (ADR-0093 compliant).
"""

from __future__ import annotations

import json
from datetime import datetime, timezone

import pytest

from chorais.memory.adapter import MemoryAdapter
from chorais.memory.backend import assert_backend_conformance
from chorais.memory.boundary import (
    MemoryBoundary,
    MemoryContinuityClass,
    ExecutionIdentity,
)
from chorais.memory.governance_surface import (
    CapabilityClass,
    CapabilityCondition,
    CapabilityConditionKind,
    CapabilityProjection,
    CapabilityProjectionError,
    GovernanceCatalogue,
    GovernanceMetadata,
    GovernanceSurfaceError,
    MemoryRegistryProjection,
    ProviderDescriptor,
    build_governance_metadata,
    describe_provider,
    project_capabilities,
)
from chorais.memory.models import EmbeddingVector, MemoryWriteEntry
from chorais.memory.registry import MemoryCapabilities, MemoryRegistry
from chorais.memory.write_pipeline import MemoryWritePipeline
from tests.memory.file_persistent_memory_provider import FilePersistentMemoryProvider

FROZEN_NOW = datetime(2026, 11, 6, 12, 0, 0, tzinfo=timezone.utc)


# ── Fixtures ─────────────────────────────────────────────────────────────────


@pytest.fixture()
def file_provider(tmp_path):
    return FilePersistentMemoryProvider(tmp_path / "gov-surface-root")


class _ProjectableAdapter(MemoryAdapter):
    """Minimal registry adapter that also exposes context-free capabilities()."""

    def retrieve(self, query: str, context) -> list:
        return []

    def embed(self, text: str, context) -> EmbeddingVector:
        return EmbeddingVector((0.0,) * 8)

    def write(self, entry, context) -> None:
        return None

    def capabilities(self):
        return {
            "supports_write": True,
            "supports_filters": False,
            "storage": "test-store",
            "custom_probe_key": 42,
        }


class _OpaqueAdapter(MemoryAdapter):
    """Minimal registry adapter with no capabilities() surface at all."""

    def retrieve(self, query: str, context) -> list:
        return []

    def embed(self, text: str, context) -> EmbeddingVector:
        return EmbeddingVector((0.0,) * 8)

    def write(self, entry, context) -> None:
        return None


def _registry_extensions() -> dict:
    return {
        "security_contract": {"trust_level": "test"},
        "provenance_contract": {"origin": "ecos-e12-test"},
    }


class _MisadvertisingBackend:
    """Backend that wrongly declares a derived property (ADR-0114 Det 6)."""

    def __init__(self, inner: FilePersistentMemoryProvider) -> None:
        self._inner = inner

    def capabilities(self):
        declared = dict(self._inner.capabilities())
        declared["supports_replay_survivable"] = True
        return declared

    def __getattr__(self, name):
        return getattr(self._inner, name)


# ── Capability projection (CP-1..CP-4) ───────────────────────────────────────


class TestCapabilityProjection:
    def test_classifies_known_keys_against_adr_0114_taxonomy(self, file_provider):
        projection = project_capabilities(
            file_provider, provider_id="file-persistent", projected_at=FROZEN_NOW
        )
        by_name = {d.name: d for d in projection.descriptors}
        # Class B behavioural capabilities.
        assert by_name["supports_write"].capability_class is CapabilityClass.BEHAVIOURAL
        assert by_name["supports_filters"].capability_class is CapabilityClass.BEHAVIOURAL
        assert by_name["supports_json_crud"].capability_class is CapabilityClass.BEHAVIOURAL
        # Class C provider-declared facts.
        assert by_name["storage"].capability_class is CapabilityClass.DECLARATIVE
        assert by_name["continuity_class"].capability_class is CapabilityClass.DECLARATIVE
        assert by_name["durability_conditions"].capability_class is CapabilityClass.DECLARATIVE
        # Class letters are exposed for ADR-0114 traceability.
        assert by_name["supports_write"].to_dict()["class_letter"] == "B"
        assert by_name["storage"].to_dict()["class_letter"] == "C"
        # Descriptors are sorted by key and carry the source of truth.
        assert [d.name for d in projection.descriptors] == sorted(by_name)
        assert all(d.source == "capabilities() projection" for d in projection.descriptors)
        assert all(d.version == "1" for d in projection.descriptors)

    def test_protocol_floor_reflects_memory_backend_shape(self, file_provider):
        assert_backend_conformance(file_provider)
        projection = project_capabilities(
            file_provider, provider_id="file-persistent", projected_at=FROZEN_NOW
        )
        assert projection.protocol_floor == {
            "embed": True,
            "retrieve": True,
            "score": True,
            "write": True,
            "capabilities": True,
        }

    def test_unclassified_keys_surfaced_loudly_never_dropped(self, file_provider):
        projection = project_capabilities(
            file_provider, provider_id="file-persistent", projected_at=FROZEN_NOW
        )
        # "continuity_evidence" is outside the controlled vocabulary.
        assert "continuity_evidence" in projection.unclassified_keys
        codes = {d["code"] for d in projection.diagnostics}
        assert "E12-CP-002" in codes
        warning = next(d for d in projection.diagnostics if d["code"] == "E12-CP-002")
        assert warning["severity"] == "warning"
        assert warning["details"]["key"] == "continuity_evidence"
        # The key is still projected, not dropped.
        assert any(
            d.name == "continuity_evidence" and d.capability_class is CapabilityClass.UNCLASSIFIED
            for d in projection.descriptors
        )

    def test_derived_declaration_recorded_as_violation_never_honoured(self, file_provider):
        misadvertiser = _MisadvertisingBackend(file_provider)
        projection = project_capabilities(
            misadvertiser, provider_id="misadvertiser", projected_at=FROZEN_NOW
        )
        derived = {d.name: d for d in projection.descriptors if d.name == "supports_replay_survivable"}
        assert set(derived) == {"supports_replay_survivable"}
        assert derived["supports_replay_survivable"].capability_class is CapabilityClass.DERIVED
        violations = [d for d in projection.diagnostics if d["code"] == "E12-CP-001"]
        assert len(violations) == 1
        assert violations[0]["severity"] == "violation"
        assert "never provider-advertised" in violations[0]["message"]
        assert violations[0]["details"]["key"] == "supports_replay_survivable"

    def test_projection_requires_capabilities_mapping(self):
        class _NoCapabilities:
            pass

        with pytest.raises(CapabilityProjectionError):
            project_capabilities(_NoCapabilities(), provider_id="x")

        class _BadCapabilities:
            def capabilities(self):
                return ["not", "a", "mapping"]

        with pytest.raises(CapabilityProjectionError):
            project_capabilities(_BadCapabilities(), provider_id="x")

    def test_projection_is_serialisable_and_recoverable(self, file_provider):
        projection = project_capabilities(
            file_provider, provider_id="file-persistent", projected_at=FROZEN_NOW
        )
        restored = CapabilityProjection.from_dict(
            json.loads(json.dumps(projection.to_dict()))
        )
        assert restored == projection


# ── Capability conditions (CC-1..CC-4) ───────────────────────────────────────


class TestCapabilityConditions:
    def test_condition_is_expression_only_no_adjudication(self):
        condition = CapabilityCondition(
            kind=CapabilityConditionKind.DURABILITY,
            expression="state survives process termination within the same root",
            description="provider-declared durability condition",
        )
        # Expression-only by design: no evaluation, satisfaction or
        # adjudication logic exists on condition objects (E12-2).
        for forbidden_method in (
            "evaluate",
            "is_satisfied",
            "satisfies",
            "adjudicate",
            "check",
            "enforce",
        ):
            assert not hasattr(condition, forbidden_method)

    def test_condition_round_trip(self):
        condition = CapabilityCondition(
            kind=CapabilityConditionKind.CONTINUITY,
            expression="restart-survivable within a single host",
        )
        restored = CapabilityCondition.from_dict(json.loads(json.dumps(condition.to_dict())))
        assert restored == condition

    def test_condition_rejects_empty_expression(self):
        with pytest.raises(CapabilityProjectionError):
            CapabilityCondition(kind=CapabilityConditionKind.DEPLOYMENT, expression="   ")

    def test_durability_conditions_surfaced_from_provider_declarations(self, file_provider):
        descriptor = describe_provider(
            file_provider,
            provider_id="file-persistent",
            provider_kind="durable",
            provider_version="1.0.0",
            configuration_requirements=("root_dir",),
            projected_at=FROZEN_NOW,
        )
        durability_conditions = [
            c for c in descriptor.conditions if c.kind is CapabilityConditionKind.DURABILITY
        ]
        assert len(durability_conditions) == 1
        assert durability_conditions[0].expression == (
            "state survives process termination and recreation within the "
            "same test root directory; no deployment durability is claimed"
        )
        assert descriptor.configuration_requirements == ("root_dir",)


# ── Continuity + durability descriptors (CT-1..CT-4) ─────────────────────────


class TestContinuityDescriptors:
    def test_continuity_descriptor_from_file_provider_declaration(self, file_provider):
        descriptor = describe_provider(
            file_provider,
            provider_id="file-persistent",
            provider_kind="durable",
            provider_version="1.0.0",
            projected_at=FROZEN_NOW,
        )
        continuity = descriptor.continuity
        assert continuity is not None
        assert continuity.continuity_class is MemoryContinuityClass.RESTART_SURVIVABLE
        assert continuity.declared_value == "restart-survivable"
        # Continuity facts are replay-related inputs, never the derivation.
        assert continuity.replay_related is True
        assert "test_memory_boundary_replay_survivability" in continuity.notes
        assert descriptor.durability is not None
        assert descriptor.durability.scope == "provider-declared"
        assert len(descriptor.durability.conditions) == 1

    def test_provider_without_continuity_declaration_yields_none(self):
        class _PlainBackend:
            def capabilities(self):
                return {"supports_write": True}

        descriptor = describe_provider(
            _PlainBackend(),
            provider_id="plain",
            provider_kind="ephemeral",
            provider_version="0.1.0",
            projected_at=FROZEN_NOW,
        )
        assert descriptor.continuity is None
        assert descriptor.durability is None

    def test_declared_replay_survivable_continuity_class_is_a_violation(self):
        class _WrongContinuityBackend:
            def capabilities(self):
                return {"continuity_class": "replay-survivable"}

        descriptor = describe_provider(
            _WrongContinuityBackend(),
            provider_id="wrong-continuity",
            provider_kind="durable",
            provider_version="0.1.0",
            projected_at=FROZEN_NOW,
        )
        continuity = descriptor.continuity
        assert continuity is not None
        assert continuity.continuity_class is None
        codes = {d["code"] for d in continuity.diagnostics}
        assert "E12-CT-002" in codes
        violation = next(d for d in continuity.diagnostics if d["code"] == "E12-CT-002")
        assert violation["severity"] == "violation"
        assert "derived property" in violation["message"]

    def test_continuity_descriptor_round_trip(self, file_provider):
        descriptor = describe_provider(
            file_provider,
            provider_id="file-persistent",
            provider_kind="durable",
            provider_version="1.0.0",
            projected_at=FROZEN_NOW,
        )
        restored = ProviderDescriptor.from_dict(json.loads(json.dumps(descriptor.to_dict())))
        assert restored == descriptor


# ── Provider metadata persistence + recovery (PM-1..PM-4) ────────────────────


class TestProviderMetadataPersistence:
    def test_provider_descriptor_persists_and_recovers_from_json_file(
        self, file_provider, tmp_path
    ):
        provenance = None  # default runtime-projection provenance
        descriptor = describe_provider(
            file_provider,
            provider_id="file-persistent",
            provider_kind="durable",
            provider_version="1.0.0",
            configuration_requirements=("root_dir",),
            provenance=provenance,
            projected_at=FROZEN_NOW,
        )
        payload = descriptor.to_dict()
        path = tmp_path / "provider-descriptor.json"
        path.write_text(json.dumps(payload, indent=2, sort_keys=True), encoding="utf-8")

        reloaded = json.loads(path.read_text(encoding="utf-8"))
        recovered = ProviderDescriptor.from_dict(reloaded)
        # Equality across a serialisation boundary (metadata recovery).
        assert recovered == descriptor
        assert recovered.capabilities.provider_id == "file-persistent"
        assert recovered.continuity is not None
        assert recovered.continuity.continuity_class is MemoryContinuityClass.RESTART_SURVIVABLE

    def test_descriptor_inspection_view_is_deterministic(self, file_provider):
        descriptor = describe_provider(
            file_provider,
            provider_id="file-persistent",
            provider_kind="durable",
            provider_version="1.0.0",
            projected_at=FROZEN_NOW,
        )
        surface = GovernanceCatalogue(descriptors=(descriptor,)).inspect("file-persistent")
        first = surface.inspect()
        second = surface.inspect()
        assert first == second
        assert first["provider_id"] == "file-persistent"
        assert first["provider_kind"] == "durable"
        assert first["continuity_declared"] is True
        assert first["durability_declared"] is True
        assert first["surface_kind"] == "governance-facing facts surface"


# ── Governance metadata: facts, not verdicts (GS-1..GS-4) ────────────────────


class TestGovernanceMetadata:
    def _records_for_facts(self, file_provider, tmp_path):
        boundary = MemoryBoundary(clock=lambda: FROZEN_NOW)
        identity = ExecutionIdentity(
            execution_id="exec-gov-0001",
            correlation_id="corr-gov-surface",
            persona="analyst@1.0",
            scena="gov-surface@1.0",
        )
        entry = boundary.promote(
            MemoryWriteEntry(text="governance surface fact producer"),
            identity,
            entry_id="memory:gov-surface:1",
            continuity_class=MemoryContinuityClass.RESTART_SURVIVABLE,
        )
        boundary.persist(entry, MemoryWritePipeline(file_provider))
        restored, _ = boundary.recover(file_provider.retrieve("memory", top_k=10))
        return boundary, restored

    def test_governance_metadata_is_facts_not_verdicts(self, file_provider, tmp_path):
        boundary, records = self._records_for_facts(file_provider, tmp_path)
        descriptor = describe_provider(
            file_provider,
            provider_id="file-persistent",
            provider_kind="durable",
            provider_version="1.0.0",
            projected_at=FROZEN_NOW,
        )
        metadata = build_governance_metadata(
            descriptor,
            boundary=boundary,
            records=records,
            produced_at=FROZEN_NOW,
        )
        assert metadata.subject_provider_id == "file-persistent"
        assert metadata.capability_facts
        assert metadata.condition_facts
        assert metadata.continuity_facts is not None
        assert metadata.record_facts is not None
        assert metadata.record_facts["record_count"] == 1
        # Facts, not verdicts: no trust/verification/maturity vocabulary.
        blob = json.dumps(metadata.to_dict())
        for forbidden in ("verified", "trusted", "maturity", "compliant"):
            assert forbidden not in blob

    def test_governance_metadata_round_trip(self, file_provider, tmp_path):
        descriptor = describe_provider(
            file_provider,
            provider_id="file-persistent",
            provider_kind="durable",
            provider_version="1.0.0",
            projected_at=FROZEN_NOW,
        )
        metadata = build_governance_metadata(descriptor, produced_at=FROZEN_NOW)
        restored = GovernanceMetadata.from_dict(json.loads(json.dumps(metadata.to_dict())))
        assert restored == metadata

    def test_record_facts_require_boundary(self, file_provider):
        descriptor = describe_provider(
            file_provider,
            provider_id="file-persistent",
            provider_kind="durable",
            provider_version="1.0.0",
            projected_at=FROZEN_NOW,
        )
        with pytest.raises(GovernanceSurfaceError):
            build_governance_metadata(descriptor, records=[])


# ── Governance catalogue discovery + inspection (GS-3, E12-6) ────────────────


class TestGovernanceCatalogue:
    def test_catalogue_discovery_and_inspection_are_deterministic(self, file_provider, tmp_path):
        plain = FilePersistentMemoryProvider(tmp_path / "plain-root")
        descriptor_a = describe_provider(
            file_provider,
            provider_id="file-persistent",
            provider_kind="durable",
            provider_version="1.0.0",
            projected_at=FROZEN_NOW,
        )
        descriptor_b = describe_provider(
            plain,
            provider_id="plain-persistent",
            provider_kind="durable",
            provider_version="1.0.0",
            projected_at=FROZEN_NOW,
        )
        catalogue = GovernanceCatalogue(
            descriptors=(descriptor_b, descriptor_a), projected_at=FROZEN_NOW
        )
        first = catalogue.catalogue()
        second = catalogue.catalogue()
        assert first == second
        assert [view["provider_id"] for view in first] == ["file-persistent", "plain-persistent"]
        assert catalogue.find_by_capability("supports_write") == (
            "file-persistent",
            "plain-persistent",
        )
        assert catalogue.find_by_capability("supports_ttl") == ()
        surface = catalogue.inspect("file-persistent")
        assert surface.descriptor is descriptor_a
        with pytest.raises(GovernanceSurfaceError):
            catalogue.inspect("not-registered")

    def test_catalogue_is_serialisable_and_recoverable(self, file_provider, tmp_path):
        descriptor = describe_provider(
            file_provider,
            provider_id="file-persistent",
            provider_kind="durable",
            provider_version="1.0.0",
            projected_at=FROZEN_NOW,
        )
        catalogue = GovernanceCatalogue(
            descriptors=(descriptor,), projected_at=FROZEN_NOW
        )
        restored = GovernanceCatalogue.from_dict(json.loads(json.dumps(catalogue.to_dict())))
        assert restored == catalogue


# ── Registry projection: read-only, derivative, ADR-0093 compliant ──────────


class TestMemoryRegistryProjection:
    def test_projection_over_registry_is_read_only_and_derivative(self, tmp_path):
        registry = MemoryRegistry()
        projectable = _ProjectableAdapter()
        registry.register_durable_backend(
            "projectable-backend",
            projectable,
            capabilities=MemoryCapabilities(supports_persistence=True),
            metadata_extensions=_registry_extensions(),
            identity_version="1.0.0",
        )
        before_list = registry.list_backends()
        before_caps = registry.get_capabilities("projectable-backend")

        projection = MemoryRegistryProjection(registry)
        # Read-only by construction: no mutation surface exists.
        for forbidden_method in ("register", "unregister", "remove", "attach_diagnostic"):
            assert not hasattr(projection, forbidden_method)

        catalogue = projection.project()
        # Registry state is untouched by projection.
        assert registry.list_backends() == before_list
        after_caps = registry.get_capabilities("projectable-backend")
        assert after_caps.supports_persistence == before_caps.supports_persistence
        assert after_caps.supports_embedding == before_caps.supports_embedding
        assert after_caps.supports_retrieval == before_caps.supports_retrieval
        assert dict(after_caps.metadata) == dict(before_caps.metadata)

        # The projectable adapter is projected from capabilities().
        descriptor = next(
            d for d in catalogue.descriptors if d.provider_id == "projectable-backend"
        )
        assert descriptor.provider_kind == "durable"
        assert descriptor.provider_version == "1.0.0"
        by_name = {item.name: item for item in descriptor.capabilities.descriptors}
        assert by_name["supports_write"].capability_class is CapabilityClass.BEHAVIOURAL
        assert by_name["backend_kind"].declared_value == "durable"
        # Unknown keys are surfaced loudly, never dropped (INV-9-5 discipline).
        assert "custom_probe_key" in descriptor.capabilities.unclassified_keys
        assert catalogue.find_by_capability("supports_write") == ("projectable-backend",)

    def test_registry_metadata_only_projection_for_opaque_adapter(self):
        registry = MemoryRegistry()
        registry.register_ephemeral_backend(
            "opaque-backend",
            _OpaqueAdapter(),
            capabilities=MemoryCapabilities(
                supports_persistence=False,
                metadata={"backend_kind": "ephemeral"},
            ),
            metadata_extensions=_registry_extensions(),
            identity_version="1.0.0",
        )
        catalogue = MemoryRegistryProjection(registry).project()
        descriptor = next(
            d for d in catalogue.descriptors if d.provider_id == "opaque-backend"
        )
        assert descriptor.provider_kind == "ephemeral"
        names = {item.name for item in descriptor.capabilities.descriptors}
        assert names == {
            "supports_embedding",
            "supports_persistence",
            "supports_retrieval",
            "backend_kind",
        }
        # Registry-derived descriptors are explicitly marked derivative.
        assert all(
            item.source == "registry metadata projection"
            for item in descriptor.capabilities.descriptors
        )
        view = catalogue.catalogue()[0]
        assert view["provider_id"] == "opaque-backend"
        assert view["continuity_declared"] is False

    def test_registry_projection_is_serialisable(self, tmp_path):
        registry = MemoryRegistry()
        registry.register_durable_backend(
            "projectable-backend",
            _ProjectableAdapter(),
            capabilities=MemoryCapabilities(supports_persistence=True),
            metadata_extensions=_registry_extensions(),
            identity_version="1.0.0",
        )
        catalogue = MemoryRegistryProjection(registry).project()
        payload = catalogue.to_dict()
        assert payload["derivative"] is True
        restored = GovernanceCatalogue.from_dict(json.loads(json.dumps(payload)))
        assert [d.provider_id for d in restored.descriptors] == ["projectable-backend"]
