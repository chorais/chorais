"""
ECOS-E:13 — Capability Consumption & Runtime Integration test suite.

Covers the E:13 acceptance matrix:

* NEG-1..5   — runtime capability negotiation (Discover→Match→Resolve→
               Fallback→Reject; Required/Preferred/Optional; declared
               fallbacks only).
* SEL-1..5   — capability-aware provider selection over an *explicit*
               candidate snapshot (Name-Primary / Kind-Refined /
               Capability-Verified; no capability-driven discovery).
* RES-1..5   — runtime provider resolution against the live registry.
* COND-1..5  — condition evaluation (controlled grammar; evaluation not
               adjudication; provider-declared conditions surfaced as facts).
* CON-1..5   — capability-gated consumption (absence loud; falsy
               declarations loud; conflicts loud; replay never consumed).
* FAIL-1..5  — explicit failure model (every failure loud and diagnostic-
               carrying; silent degradation prohibited).
* INT-1..5   — runtime integration with the E:11 Memory Boundary, including
               the commission's **Special Assessment**: capability-aware
               runtime selection must not invalidate the E:11 outcomes
               (persist → terminate → recreate → recover → replay → identity
               continuity, using the FilePersistentMemoryProvider).

Tests use the deterministic file-based persistent test provider established
in E:11 plus small inline test-only dummy providers; no external
infrastructure is required.
"""

from __future__ import annotations

from datetime import datetime, timezone

import pytest

from chorais.memory.backend import assert_backend_conformance
from chorais.memory.boundary import ExecutionIdentity, MemoryBoundary, MemoryContinuityClass
from chorais.memory.capability_runtime import (
    CapabilityConsumptionError,
    CapabilityConsumptionPipeline,
    CapabilityNegotiationError,
    CapabilityNegotiator,
    CapabilityRequirement,
    CapabilitySelector,
    CapabilitySelectionError,
    CapabilityStrength,
    CapabilityRuntimeError,
    CapabilityAwareMemoryRuntime,
    ConditionEvaluator,
    ConditionFacts,
    ConditionRequirement,
    ConditionState,
    ProviderResolver,
)
from chorais.memory.governance_surface import (
    CapabilityClass,
    CapabilityConditionKind,
    describe_provider,
)
from chorais.memory.models import EmbeddingVector, MemoryEntry, MemoryWriteEntry
from chorais.memory.registry import MemoryRegistry
from tests.memory.file_persistent_memory_provider import FilePersistentMemoryProvider

FROZEN_CLOCK = datetime(2026, 11, 6, 12, 0, 0, tzinfo=timezone.utc)
FROZEN_CLOCK_LATER = datetime(2026, 11, 6, 12, 0, 1, tzinfo=timezone.utc)


# ── Test-only dummy providers (inline; not production providers) ─────────────


class FullBackend:
    """Provider declaring its full behavioural surface (with delete mechanics)."""

    def __init__(self) -> None:
        self.written: list[MemoryEntry] = []
        self.deleted: list[tuple[str, str]] = []

    def embed(self, text: str) -> EmbeddingVector:
        return EmbeddingVector((0.1, 0.2, 0.3))

    def retrieve(self, query: str, *, top_k: int = 10, filters=None):  # noqa: ANN001
        return []

    def score(self, query_embedding: EmbeddingVector, entries):  # noqa: ANN001
        return []

    def write(self, entry: MemoryEntry) -> None:
        self.written.append(entry)

    def delete_json(self, *, namespace: str, key: str) -> bool:
        self.deleted.append((namespace, key))
        return True

    def capabilities(self) -> dict:
        return {
            "supports_write": True,
            "supports_filters": True,
            "supports_embedding": True,
            "supports_delete": True,
            "tier": "standard",
        }


class ReadOnlyBackend:
    """Provider that declares ``supports_write: False`` — writing must never occur."""

    def embed(self, text: str) -> EmbeddingVector:
        return EmbeddingVector((0.5,))

    def retrieve(self, query: str, *, top_k: int = 10, filters=None):  # noqa: ANN001
        return []

    def score(self, query_embedding: EmbeddingVector, entries):  # noqa: ANN001
        return []

    def write(self, entry: MemoryEntry) -> None:
        raise AssertionError("write must never be consumed against a read-only provider")

    def capabilities(self) -> dict:
        return {
            "supports_write": False,
            "supports_filters": True,
            "supports_embedding": True,
        }


class NoFiltersBackend:
    """Provider that does not declare ``supports_filters`` at all."""

    def embed(self, text: str) -> EmbeddingVector:
        return EmbeddingVector((0.5,))

    def retrieve(self, query: str, *, top_k: int = 10, filters=None):  # noqa: ANN001
        return []

    def score(self, query_embedding: EmbeddingVector, entries):  # noqa: ANN001
        return []

    def write(self, entry: MemoryEntry) -> None:
        raise AssertionError("not expected")

    def capabilities(self) -> dict:
        return {"supports_write": True, "supports_embedding": True}


class DeclaredOnlyBackend:
    """Provider declaring capabilities for which it exposes no mechanics."""

    def embed(self, text: str) -> EmbeddingVector:
        return EmbeddingVector((0.5,))

    def retrieve(self, query: str, *, top_k: int = 10, filters=None):  # noqa: ANN001
        return []

    def score(self, query_embedding: EmbeddingVector, entries):  # noqa: ANN001
        return []

    def write(self, entry: MemoryEntry) -> None:
        raise AssertionError("not expected")

    def capabilities(self) -> dict:
        return {
            "supports_write": True,
            "supports_delete": True,
            "supports_vector_search": True,
        }


class DeclarativeFileProvider(FilePersistentMemoryProvider):
    """FilePersistentMemoryProvider variant that *declares* its delete mechanics."""

    def capabilities(self) -> dict:
        return {
            **super().capabilities(),
            "supports_delete": True,
        }


class DeleteMechanicsWithoutDeclarationBackend:
    """Provider with ``delete_json`` mechanics but *no* ``supports_delete``
    declaration (CON-001 loud-absence shape).

    ECOS-E:14 remediated INV-E13-5 by declaring ``supports_delete`` on the
    file provider itself, so the absent-declaration case is now pinned by
    this dedicated stub instead.
    """

    def embed(self, text: str) -> EmbeddingVector:
        return EmbeddingVector((0.5,))

    def retrieve(self, query: str, *, top_k: int = 10, filters=None):  # noqa: ANN001
        return []

    def score(self, query_embedding: EmbeddingVector, entries):  # noqa: ANN001
        return []

    def write(self, entry: MemoryEntry) -> None:
        raise AssertionError("not expected")

    def delete_json(self, *, namespace: str, key: str) -> bool:
        return True

    def capabilities(self) -> dict:
        return {"supports_write": True}


class ConditionalBackend:
    """Provider declaring a machine-evaluable durability condition (Class C)."""

    def embed(self, text: str) -> EmbeddingVector:
        return EmbeddingVector((0.5,))

    def retrieve(self, query: str, *, top_k: int = 10, filters=None):  # noqa: ANN001
        return []

    def score(self, query_embedding: EmbeddingVector, entries):  # noqa: ANN001
        return []

    def write(self, entry: MemoryEntry) -> None:
        raise AssertionError("not expected")

    def capabilities(self) -> dict:
        return {
            "supports_write": True,
            "durability_conditions": ["region=eu-west"],
        }


# ── Helpers ──────────────────────────────────────────────────────────────────


def _descriptor(backend, *, provider_id: str, kind: str = "durable"):
    return describe_provider(
        backend,
        provider_id=provider_id,
        provider_kind=kind,
        provider_version="1.0.0",
    )


def _entry(entry_id: str = "mem-1") -> MemoryEntry:
    return MemoryEntry(
        id=entry_id,
        text="capability consumption probe",
        source="e13-test",
        timestamp=FROZEN_CLOCK,
    )


def _identity(correlation_id: str) -> ExecutionIdentity:
    return ExecutionIdentity(
        execution_id="exec-E13-0001",
        correlation_id=correlation_id,
        persona="analyst@1.0",
        scena="capability-runtime@1.0",
    )


def _file_registry(root, *, name: str = "file_persistent_test"):
    registry = MemoryRegistry()
    provider = FilePersistentMemoryProvider(root)
    registry.register_durable_backend(name, provider, identity_version="1.0.0")
    return registry, provider


def _assert_failure_facts(excinfo, *, code: str, severity: str = "violation") -> None:
    facts = excinfo.value.failure_facts
    assert isinstance(facts, dict)
    assert facts["code"] == code
    assert facts["severity"] == severity
    assert facts["message"]


# ── NEG — capability negotiation (E13-1) ─────────────────────────────────────


class TestNegotiation:
    def setup_method(self) -> None:
        self.negotiator = CapabilityNegotiator()
        self.full = _descriptor(FullBackend(), provider_id="full")

    def test_neg_1_required_satisfied(self):
        result = self.negotiator.negotiate(
            self.full, [CapabilityRequirement("supports_write")]
        )
        assert result.rejected is False
        assert result.satisfied is True
        assert result.required_unmet() == ()
        assert result.phases == ("discover", "match", "resolve", "fallback", "reject")

    def test_neg_1_required_unmet_fails_loudly(self):
        requirement = CapabilityRequirement("supports_replay_streaming")
        with pytest.raises(CapabilityNegotiationError) as excinfo:
            self.negotiator.negotiate(self.full, [requirement])
        _assert_failure_facts(excinfo, code="E13-NEG-001")

    def test_neg_1_required_unmet_recorded_when_not_loud(self):
        result = self.negotiator.negotiate(
            self.full,
            [CapabilityRequirement("supports_replay_streaming")],
            loud=False,
        )
        assert result.rejected is True
        assert result.satisfied is False
        unmet = result.required_unmet()
        assert len(unmet) == 1
        assert unmet[0].requirement.name == "supports_replay_streaming"
        assert "not declared" in unmet[0].reason

    def test_neg_2_preferred_unmet_recorded_not_failed(self):
        result = self.negotiator.negotiate(
            self.full,
            [
                CapabilityRequirement("supports_write"),
                CapabilityRequirement(
                    "supports_vector_search", strength=CapabilityStrength.PREFERRED
                ),
            ],
        )
        assert result.satisfied is True
        assert result.required_unmet() == ()
        preferred = [o for o in result.outcomes if o.requirement.name == "supports_vector_search"]
        assert len(preferred) == 1
        assert preferred[0].satisfied is False
        assert preferred[0].reason  # recorded as a fact, never silently dropped

    def test_neg_3_optional_unmet_recorded_not_failed(self):
        result = self.negotiator.negotiate(
            self.full,
            [
                CapabilityRequirement("supports_write"),
                CapabilityRequirement(
                    "supports_archive", strength=CapabilityStrength.OPTIONAL
                ),
            ],
        )
        assert result.satisfied is True
        optional = [o for o in result.outcomes if o.requirement.name == "supports_archive"]
        assert optional[0].satisfied is False

    def test_neg_4_declared_fallback_satisfies(self):
        projection = _descriptor(FullBackend(), provider_id="full").capabilities
        result = self.negotiator.negotiate(
            projection,
            [
                CapabilityRequirement(
                    "supports_vector_search", fallback="supports_delete"
                )
            ],
            loud=False,
        )
        assert result.satisfied is True
        fallbacks = result.fallbacks_used()
        assert len(fallbacks) == 1
        assert fallbacks[0].via_fallback is True
        assert fallbacks[0].satisfied_by == "supports_delete"
        assert "declared fallback" in fallbacks[0].reason

    def test_neg_4_ambient_fallback_does_not_exist(self):
        # The fallback key is declared by *no one*; no ambient fallback may be
        # applied — the negotiation rejects (loud when loud=True).
        requirement = CapabilityRequirement(
            "supports_vector_search", fallback="supports_exact_search"
        )
        with pytest.raises(CapabilityNegotiationError) as excinfo:
            self.negotiator.negotiate(self.full, [requirement])
        _assert_failure_facts(excinfo, code="E13-NEG-001")
        quiet = self.negotiator.negotiate(self.full, [requirement], loud=False)
        assert quiet.rejected is True
        assert quiet.fallbacks_used() == ()

    def test_neg_5_derived_property_requirement_rejected_at_construction(self):
        for name in ("replay_survivable", "supports_replay_survivable"):
            with pytest.raises(CapabilityNegotiationError) as excinfo:
                CapabilityRequirement(name)
            _assert_failure_facts(excinfo, code="E13-NEG-002")
        with pytest.raises(CapabilityNegotiationError) as excinfo:
            CapabilityRequirement("supports_write", fallback="replay_survivable")
        _assert_failure_facts(excinfo, code="E13-NEG-002")

    def test_neg_5_requirement_construction_loudness(self):
        with pytest.raises(CapabilityNegotiationError) as excinfo:
            CapabilityRequirement("   ")
        _assert_failure_facts(excinfo, code="E13-NEG-000")
        with pytest.raises(CapabilityNegotiationError) as excinfo:
            CapabilityRequirement("supports_write", fallback="supports_write")
        _assert_failure_facts(excinfo, code="E13-NEG-000")

    def test_neg_5_falsy_declaration_is_explicit_absence(self):
        read_only = _descriptor(ReadOnlyBackend(), provider_id="read-only")
        result = self.negotiator.negotiate(
            read_only, [CapabilityRequirement("supports_write")], loud=False
        )
        assert result.rejected is True
        outcome = result.required_unmet()[0]
        assert "declared falsy" in outcome.reason

    def test_neg_5_unclassified_requirement_key_surfaced_as_warning(self):
        result = self.negotiator.negotiate(
            self.full,
            [
                CapabilityRequirement("supports_write"),
                CapabilityRequirement(
                    "supports_archive", strength=CapabilityStrength.OPTIONAL
                ),
            ],
            loud=False,
        )
        warning_codes = [d["code"] for d in result.diagnostics]
        assert "E13-NEG-003" in warning_codes  # undeclared key → vocabulary review

    def test_neg_5_explain_is_inspectable(self):
        result = self.negotiator.negotiate(
            self.full,
            [CapabilityRequirement("supports_write"), CapabilityRequirement("tier")],
        )
        explanation = result.explain()
        assert explanation["provider_id"] == "full"
        assert explanation["phases"] == list(result.phases)
        assert len(explanation["outcomes"]) == 2
        assert explanation["rejected"] is False


# ── SEL — capability-aware selection (E13-2) ─────────────────────────────────


class TestSelection:
    def setup_method(self) -> None:
        self.selector = CapabilitySelector()
        self.full_a = _descriptor(FullBackend(), provider_id="alpha")
        self.full_b = _descriptor(FullBackend(), provider_id="beta")
        self.read_only = _descriptor(ReadOnlyBackend(), provider_id="read-only")

    def test_sel_1_name_primary_preferred_first(self):
        result = self.selector.select(
            [self.full_a, self.full_b],
            [CapabilityRequirement("supports_write")],
            preferred_provider="beta",
        )
        assert result.selected is not None
        assert result.selected.provider_id == "beta"

    def test_sel_1_unknown_preferred_surfaced_loudly(self):
        result = self.selector.select(
            [self.full_a],
            [CapabilityRequirement("supports_write")],
            preferred_provider="ghost",
            loud=False,
        )
        assert result.selected is not None
        assert result.selected.provider_id == "alpha"
        ghost = [e for e in result.explanations if e.provider_id == "ghost"]
        assert len(ghost) == 1
        assert ghost[0].eligible is False
        assert "not present in the candidate snapshot" in ghost[0].reason

    def test_sel_2_kind_refinement_excludes_other_kinds(self):
        ephemeral = _descriptor(FullBackend(), provider_id="eph", kind="ephemeral")
        result = self.selector.select(
            [ephemeral, self.full_a],
            [CapabilityRequirement("supports_write")],
            kind="durable",
        )
        assert result.selected is not None
        assert result.selected.provider_id == "alpha"
        mismatch = [e for e in result.explanations if e.provider_id == "eph"]
        assert mismatch[0].eligible is False
        assert "kind mismatch" in mismatch[0].reason

    def test_sel_3_capability_verified_excludes_unsuitable(self):
        result = self.selector.select(
            [self.read_only, self.full_a],
            [CapabilityRequirement("supports_write")],
        )
        assert result.selected is not None
        assert result.selected.provider_id == "alpha"
        rejected = [e for e in result.explanations if e.provider_id == "read-only"]
        assert rejected[0].eligible is True
        assert "capability requirements unmet" in rejected[0].reason
        assert rejected[0].negotiation is not None
        assert rejected[0].negotiation.rejected is True

    def test_sel_3_declared_fallback_honoured_in_selection(self):
        result = self.selector.select(
            [self.full_a],
            [
                CapabilityRequirement(
                    "supports_vector_search", fallback="supports_delete"
                )
            ],
            loud=False,
        )
        assert result.selected is not None
        assert result.selected.provider_id == "alpha"
        negotiation = result.explanations[0].negotiation
        assert negotiation is not None and negotiation.fallbacks_used()

    def test_sel_4_every_candidate_receives_an_explanation(self):
        result = self.selector.select(
            [self.read_only, self.full_b, self.full_a],
            [CapabilityRequirement("supports_write")],
            preferred_provider="beta",
        )
        ids = [e.provider_id for e in result.explanations]
        # preferred first, then deterministic sorted order; every candidate present.
        assert ids == ["beta", "alpha", "read-only"]
        selected = [e for e in result.explanations if e.selected]
        assert len(selected) == 1
        assert selected[0].provider_id == "beta"
        assert result.explain()["selection_model"] == (
            "name-primary/kind-refined/capability-verified"
        )

    def test_sel_5_no_satisfying_candidate_fails_loudly(self):
        with pytest.raises(CapabilitySelectionError) as excinfo:
            CapabilitySelector().select(
                [self.read_only], [CapabilityRequirement("supports_write")]
            )
        _assert_failure_facts(excinfo, code="E13-SEL-001")
        explanations = excinfo.value.failure_facts["details"]["explanations"]
        assert len(explanations) == 1

    def test_sel_5_no_capability_driven_discovery(self):
        # An empty explicit snapshot yields no candidate — the selector never
        # discovers providers by capability (ECOS-E:9 selection model).
        result = CapabilitySelector().select(
            [], [CapabilityRequirement("supports_write")], loud=False
        )
        assert result.selected is None
        assert result.explanations == ()

    def test_sel_5_selection_is_deterministic(self):
        requirements = [CapabilityRequirement("supports_write")]
        first = self.selector.select(
            [self.full_b, self.full_a], requirements, loud=False
        ).selected
        second = self.selector.select(
            [self.full_a, self.full_b], requirements, loud=False
        ).selected
        assert first is not None and second is not None
        assert first.provider_id == second.provider_id == "alpha"


# ── RES — provider resolution (E13-3) ────────────────────────────────────────


class TestProviderResolution:
    def setup_method(self) -> None:
        self.registry = MemoryRegistry()
        self.registry.register_durable_backend("cap-full", FullBackend(), identity_version="1.0.0")
        self.registry.register_ephemeral_backend("cap-readonly", ReadOnlyBackend(), identity_version="1.0.0")
        self.resolver = ProviderResolver(self.registry)

    def test_res_1_unknown_provider_fails_loudly(self):
        with pytest.raises(Exception) as excinfo:
            self.resolver.resolve("no-such-provider")
        _assert_failure_facts(excinfo, code="E13-RES-001")

    def test_res_2_provider_identity_honoured(self):
        resolution = self.resolver.resolve("cap-full")
        assert resolution.provider_id == "cap-full"
        assert resolution.adapter.capabilities()["supports_write"] is True
        assert resolution.descriptor.provider_kind == "durable"

    def test_res_2_kind_mismatch_fails_loudly(self):
        with pytest.raises(Exception) as excinfo:
            self.resolver.resolve("cap-full", kind="vector")
        _assert_failure_facts(excinfo, code="E13-RES-002")
        ok = self.resolver.resolve("cap-full", kind="durable")
        assert ok.descriptor.provider_kind == "durable"

    def test_res_3_capability_requirements_verified(self):
        resolution = self.resolver.resolve(
            "cap-full",
            requirements=[
                CapabilityRequirement("supports_write"),
                CapabilityRequirement("supports_delete"),
            ],
        )
        assert resolution.negotiation is not None
        assert resolution.negotiation.satisfied is True

    def test_res_3_unmet_capability_requirements_fail_loudly(self):
        with pytest.raises(CapabilityNegotiationError) as excinfo:
            self.resolver.resolve(
                "cap-full",
                requirements=[CapabilityRequirement("supports_replay_streaming")],
            )
        _assert_failure_facts(excinfo, code="E13-NEG-001")

    def test_res_3_condition_requirements_satisfied(self):
        resolution = self.resolver.resolve(
            "cap-full",
            condition_requirements=[
                ConditionRequirement(
                    CapabilityConditionKind.CONFIGURATION, "region=eu-west"
                )
            ],
            condition_facts=ConditionFacts(configuration={"region": "eu-west"}),
        )
        assert resolution.conditions is not None
        assert resolution.conditions.satisfied is True

    def test_res_3_condition_requirements_unsatisfied_fail_loudly(self):
        with pytest.raises(Exception) as excinfo:
            self.resolver.resolve(
                "cap-full",
                condition_requirements=[
                    ConditionRequirement(
                        CapabilityConditionKind.DEPLOYMENT, "region=us-east"
                    )
                ],
                condition_facts=ConditionFacts(deployment={"region": "eu-west"}),
            )
        _assert_failure_facts(excinfo, code="E13-CND-001")

    def test_res_4_resolution_diagnostics_inspectable(self):
        resolution = self.resolver.resolve(
            "cap-full",
            requirements=[
                CapabilityRequirement("supports_write"),
                CapabilityRequirement("tier"),
                CapabilityRequirement(
                    "supports_archive", strength=CapabilityStrength.OPTIONAL
                ),
            ],
        )
        explanation = resolution.explain()
        assert explanation["provider_id"] == "cap-full"
        assert explanation["provider_kind"] == "durable"
        assert explanation["provider_version"] == "1.0.0"
        assert explanation["negotiation"] is not None
        assert explanation["resolution_model"] == (
            "name-primary/kind-refined/capability-verified"
        )
        warning_codes = [d["code"] for d in explanation["diagnostics"]]
        assert "E13-NEG-003" in warning_codes

    def test_res_5_continuity_fact_auto_population(self):
        root = tmp_root()
        registry, _provider = _file_registry(root)
        resolver = ProviderResolver(registry)
        resolution = resolver.resolve(
            "file_persistent_test",
            condition_requirements=[
                ConditionRequirement(
                    CapabilityConditionKind.CONTINUITY,
                    "continuity_class=restart-survivable",
                )
            ],
        )
        assert resolution.conditions is not None
        assert resolution.descriptor.continuity is not None
        assert resolution.descriptor.continuity.continuity_class is (
            MemoryContinuityClass.RESTART_SURVIVABLE
        )
        continuity_outcomes = [
            o
            for o in resolution.conditions.outcomes
            if o.kind is CapabilityConditionKind.CONTINUITY
        ]
        assert continuity_outcomes
        assert all(o.state is ConditionState.SATISFIED for o in continuity_outcomes)

    def test_res_5_provider_declared_evaluable_condition_surfaced_not_adjudicated(self):
        # The provider declares a machine-evaluable durability condition that
        # is UNSATISFIED under default facts; the resolver surfaces a loud
        # *warning* diagnostic and resolves anyway — adjudicating a provider's
        # own declared conditions is a compliance/admissibility act this
        # tranche does not own (E:13 explicit non-scope).
        registry = MemoryRegistry()
        registry.register_durable_backend("conditional", ConditionalBackend(), identity_version="1.0.0")
        resolution = ProviderResolver(registry).resolve("conditional")
        assert resolution.conditions is not None
        unsatisfied = resolution.conditions.unsatisfied()
        assert len(unsatisfied) == 1
        assert unsatisfied[0].kind is CapabilityConditionKind.DURABILITY
        warning = [d for d in resolution.diagnostics if d["code"] == "E13-RES-005"]
        assert warning and warning[0]["severity"] == "warning"

    def test_res_5_provider_declared_prose_condition_unevaluable_not_adjudicated(self):
        # The file provider declares prose durability conditions; they are
        # UNEVALUABLE under the controlled grammar, surfaced loudly (E13-CND-002)
        # and never guessed at or used to reject resolution.
        root = tmp_root()
        registry, _provider = _file_registry(root)
        resolution = ProviderResolver(registry).resolve("file_persistent_test")
        assert resolution.conditions is not None
        unevaluable = resolution.conditions.unevaluable()
        assert len(unevaluable) >= 1
        assert any(o.kind is CapabilityConditionKind.DURABILITY for o in unevaluable)
        codes = [d["code"] for d in resolution.conditions.diagnostics]
        assert "E13-CND-002" in codes


def tmp_root() -> str:
    """A unique throwaway root for file-provider instances inside tests."""
    import tempfile

    return tempfile.mkdtemp(prefix="e13-")


# ── COND — condition evaluation (E13-5) ──────────────────────────────────────


class TestConditionEvaluation:
    def setup_method(self) -> None:
        self.evaluator = ConditionEvaluator()

    def test_cond_1_equality(self):
        result = self.evaluator.evaluate(
            [(CapabilityConditionKind.CONFIGURATION, "region=eu-west")],
            ConditionFacts(configuration={"region": "eu-west"}),
        )
        assert result.satisfied is True

    def test_cond_1_inequality(self):
        result = self.evaluator.evaluate(
            [(CapabilityConditionKind.CONFIGURATION, "region!=us-east")],
            ConditionFacts(configuration={"region": "eu-west"}),
        )
        assert result.satisfied is True
        unsatisfied = self.evaluator.evaluate(
            [(CapabilityConditionKind.CONFIGURATION, "region!=eu-west")],
            ConditionFacts(configuration={"region": "eu-west"}),
        )
        assert unsatisfied.satisfied is False

    def test_cond_1_presence(self):
        result = self.evaluator.evaluate(
            [(CapabilityConditionKind.DEPLOYMENT, "cluster")],
            ConditionFacts(deployment={"cluster": "eu-west-1"}),
        )
        assert result.satisfied is True
        absent = self.evaluator.evaluate(
            [(CapabilityConditionKind.DEPLOYMENT, "cluster")],
            ConditionFacts(deployment={}),
        )
        assert absent.satisfied is False

    def test_cond_1_absence(self):
        result = self.evaluator.evaluate(
            [(CapabilityConditionKind.DEPLOYMENT, "!legacy_cluster")],
            ConditionFacts(deployment={"cluster": "eu-west-1"}),
        )
        assert result.satisfied is True
        violated = self.evaluator.evaluate(
            [(CapabilityConditionKind.DEPLOYMENT, "!legacy_cluster")],
            ConditionFacts(deployment={"legacy_cluster": "old"}),
        )
        assert violated.satisfied is False

    def test_cond_2_configuration_and_deployment_kinds_evaluated(self):
        result = self.evaluator.evaluate(
            [
                (CapabilityConditionKind.CONFIGURATION, "mode=strict"),
                (CapabilityConditionKind.DEPLOYMENT, "env=prod"),
            ],
            ConditionFacts(
                configuration={"mode": "Strict"},
                deployment={"env": " prod "},
            ),
        )
        assert result.satisfied is True

    def test_cond_3_boolean_normalisation(self):
        assert (
            self.evaluator.evaluate(
                [(CapabilityConditionKind.CONFIGURATION, "pinned=true")],
                ConditionFacts(configuration={"pinned": True}),
            ).satisfied
            is True
        )
        assert (
            self.evaluator.evaluate(
                [(CapabilityConditionKind.CONFIGURATION, "pinned=false")],
                ConditionFacts(configuration={"pinned": True}),
            ).satisfied
            is False
        )

    def test_cond_4_continuity_conditions_evaluated(self):
        result = self.evaluator.evaluate(
            [
                (CapabilityConditionKind.CONTINUITY, "continuity_class=permanent"),
                (CapabilityConditionKind.DURABILITY, "!cross_region_replication"),
            ],
            ConditionFacts(continuity={"continuity_class": "permanent"}),
        )
        assert result.satisfied is True

    def test_cond_5_prose_is_unevaluable_and_surfaced_loudly(self):
        prose = (
            "state survives process termination within the same test root "
            "directory; no deployment durability is claimed"
        )
        result = self.evaluator.evaluate(
            [(CapabilityConditionKind.DURABILITY, prose)],
            ConditionFacts(durability={}),
        )
        assert result.satisfied is False
        unevaluable = result.unevaluable()
        assert len(unevaluable) == 1
        assert unevaluable[0].state is ConditionState.UNEVALUABLE
        assert result.diagnostics  # loud, never guessed

    def test_cond_5_require_fails_loudly(self):
        with pytest.raises(Exception) as excinfo:
            self.evaluator.require(
                [
                    ConditionRequirement(
                        CapabilityConditionKind.CONFIGURATION, "region=eu-west"
                    )
                ],
                ConditionFacts(configuration={"region": "us-east"}),
            )
        _assert_failure_facts(excinfo, code="E13-CND-001")
        with pytest.raises(Exception) as excinfo:
            self.evaluator.require(
                [
                    ConditionRequirement(
                        CapabilityConditionKind.DURABILITY,
                        "free prose is not a condition",
                    )
                ],
                ConditionFacts(),
            )
        _assert_failure_facts(excinfo, code="E13-CND-001")


# ── CON — capability consumption (E13-4) ─────────────────────────────────────


class TestCapabilityConsumption:
    def test_con_1_write_embedding_retrieval_consumed(self):
        backend = FullBackend()
        pipeline = CapabilityConsumptionPipeline(backend, provider_id="full")
        facts = pipeline.consume_write(_entry())
        assert facts.capability == "supports_write"
        assert facts.capability_class == CapabilityClass.BEHAVIOURAL.value
        assert facts.outcome == "entry 'mem-1' written"
        assert facts.to_dict()["fact_class"] == "facts-not-verdicts"

        embedded = pipeline.consume_embedding("hello")
        assert embedded.capability == "supports_embedding"
        assert isinstance(embedded.result, EmbeddingVector)

        retrieval = pipeline.consume_retrieval("query", top_k=3)
        assert retrieval.capability == "supports_retrieval"

        filtered = pipeline.consume_retrieval("query", filters={"namespace": "ns"})
        assert filtered.capability == "supports_filters"

    def test_con_1_absent_declaration_fails_loudly(self):
        # A provider with delete mechanics but *no* supports_delete
        # declaration — consuming delete must fail loudly, never silently
        # no-op (INV-9-12; ADR-0114 Determination 5).  (The file provider
        # itself now declares supports_delete — INV-E13-5 remediated by
        # ECOS-E:14 — so this stub carries the absent-declaration case.)
        provider = DeleteMechanicsWithoutDeclarationBackend()
        pipeline = CapabilityConsumptionPipeline(provider, provider_id="undeclared-delete")
        with pytest.raises(CapabilityConsumptionError) as excinfo:
            pipeline.consume_delete(namespace="ns", key="k")
        _assert_failure_facts(excinfo, code="E13-CON-001")
        assert excinfo.value.failure_facts["details"]["capability"] == "supports_delete"

    def test_con_1_falsy_declaration_is_explicit_absence(self):
        provider = FilePersistentMemoryProvider(tmp_root())
        pipeline = CapabilityConsumptionPipeline(provider, provider_id="file")
        with pytest.raises(CapabilityConsumptionError) as excinfo:
            pipeline.consume_vector_search(namespace="ns", query="q")
        _assert_failure_facts(excinfo, code="E13-CON-001")
        assert excinfo.value.failure_facts["details"]["declared_value"] is False

    def test_con_2_declared_without_mechanics_conflict(self):
        pipeline = CapabilityConsumptionPipeline(
            DeclaredOnlyBackend(), provider_id="declared-only"
        )
        with pytest.raises(CapabilityConsumptionError) as excinfo:
            pipeline.consume_delete(namespace="ns", key="k")
        _assert_failure_facts(excinfo, code="E13-CON-002")
        with pytest.raises(CapabilityConsumptionError) as excinfo:
            pipeline.consume_vector_search(namespace="ns", query="q")
        _assert_failure_facts(excinfo, code="E13-CON-002")

    def test_con_3_filters_without_declaration_fail_loudly(self):
        pipeline = CapabilityConsumptionPipeline(
            NoFiltersBackend(), provider_id="no-filters"
        )
        with pytest.raises(CapabilityConsumptionError) as excinfo:
            pipeline.consume_retrieval("query", filters={"namespace": "ns"})
        _assert_failure_facts(excinfo, code="E13-CON-003")
        # Unfiltered retrieval remains consumable.
        facts = pipeline.consume_retrieval("query")
        assert facts.capability == "supports_retrieval"

    def test_con_3_delete_success_explicit_and_observable(self):
        root = tmp_root()
        provider = DeclarativeFileProvider(root)
        assert_backend_conformance(provider)
        provider.write_json(namespace="ns", key="k", value={"a": 1})
        pipeline = CapabilityConsumptionPipeline(provider, provider_id="file-delete")
        facts = pipeline.consume_delete(namespace="ns", key="k")
        assert facts.capability == "supports_delete"
        assert facts.result is True
        assert "deleted=True" in facts.outcome
        assert provider.read_json(namespace="ns", key="k") is None
        # A second delete reports the explicit, observable false outcome.
        absent = pipeline.consume_delete(namespace="ns", key="k")
        assert absent.result is False

    def test_con_4_replay_support_never_consumed(self):
        pipeline = CapabilityConsumptionPipeline(FullBackend(), provider_id="full")
        with pytest.raises(CapabilityConsumptionError) as excinfo:
            pipeline.consume_replay_support()
        _assert_failure_facts(excinfo, code="E13-CON-004")
        assert "boundary-owned" in excinfo.value.failure_facts["message"]

    def test_con_5_future_capability_consumption(self):
        backend = FullBackend()
        pipeline = CapabilityConsumptionPipeline(backend, provider_id="full")
        facts = pipeline.consume_operation("tier", "capabilities")
        assert facts.operation == "operation:capabilities"
        assert facts.capability == "tier"
        assert facts.result["supports_write"] is True
        with pytest.raises(CapabilityConsumptionError) as excinfo:
            pipeline.consume_operation("supports_export", "export_all")
        _assert_failure_facts(excinfo, code="E13-CON-001")

    def test_con_5_descriptor_exposed_for_inspection(self):
        descriptor = _descriptor(FullBackend(), provider_id="full")
        pipeline = CapabilityConsumptionPipeline(
            FullBackend(), provider_id="full", descriptor=descriptor
        )
        assert pipeline.descriptor is descriptor


# ── FAIL — explicit failure model (E13-7) ────────────────────────────────────


class TestExplicitFailureModel:
    def test_fail_1_negotiation_failures_are_loud_and_diagnostic(self):
        with pytest.raises(CapabilityNegotiationError) as excinfo:
            CapabilityNegotiator().negotiate(
                _descriptor(ReadOnlyBackend(), provider_id="ro"),
                [CapabilityRequirement("supports_write")],
            )
        _assert_failure_facts(excinfo, code="E13-NEG-001")

    def test_fail_2_condition_failures_are_loud_and_diagnostic(self):
        with pytest.raises(Exception) as excinfo:
            ConditionEvaluator().require(
                [ConditionRequirement(CapabilityConditionKind.DEPLOYMENT, "env=prod")],
                ConditionFacts(deployment={"env": "dev"}),
            )
        _assert_failure_facts(excinfo, code="E13-CND-001")

    def test_fail_3_capability_failures_are_loud_and_diagnostic(self):
        # (INV-E13-5 was remediated by ECOS-E:14 — the file provider now
        # declares supports_delete — so the undeclared shape uses a stub.)
        pipeline = CapabilityConsumptionPipeline(
            DeleteMechanicsWithoutDeclarationBackend(),
            provider_id="undeclared-delete",
        )
        with pytest.raises(CapabilityConsumptionError) as excinfo:
            pipeline.consume_delete(namespace="ns", key="k")
        _assert_failure_facts(excinfo, code="E13-CON-001")

    def test_fail_4_selection_and_resolution_diagnostics_carry_explanations(self):
        read_only = _descriptor(ReadOnlyBackend(), provider_id="ro")
        with pytest.raises(CapabilitySelectionError) as sel_exc:
            CapabilitySelector().select([read_only], [CapabilityRequirement("supports_write")])
        facts = sel_exc.value.failure_facts
        assert facts["details"]["explanations"][0]["negotiation"] is not None

        registry = MemoryRegistry()
        with pytest.raises(CapabilityRuntimeError) as res_exc:
            ProviderResolver(registry).resolve("missing")
        _assert_failure_facts(res_exc, code="E13-RES-001")
        assert res_exc.value.failure_facts["details"] == {"provider_id": "missing"}

    def test_fail_5_silent_degradation_prehibited_everywhere(self):
        # Filters are never silently discarded …
        pipeline = CapabilityConsumptionPipeline(
            NoFiltersBackend(), provider_id="no-filters"
        )
        with pytest.raises(CapabilityConsumptionError):
            pipeline.consume_retrieval("q", filters={"namespace": "ns"})
        # … undeclared deletes never silently no-op …
        with pytest.raises(CapabilityConsumptionError):
            CapabilityConsumptionPipeline(
                DeleteMechanicsWithoutDeclarationBackend(),
                provider_id="undeclared-delete",
            ).consume_delete(namespace="ns", key="k")
        # … and derived replay support is never silently consumed.
        with pytest.raises(CapabilityConsumptionError):
            CapabilityConsumptionPipeline(
                FullBackend(), provider_id="full"
            ).consume_replay_support()


# ── INT — runtime integration + special assessment (E13-6) ───────────────────


class TestRuntimeIntegration:
    def test_int_1_capability_chain_inspectable(self):
        root = tmp_root()
        registry, _provider = _file_registry(root)
        runtime = CapabilityAwareMemoryRuntime(
            registry, boundary=MemoryBoundary(clock=lambda: FROZEN_CLOCK)
        )
        chain = runtime.capability_chain(
            "file_persistent_test",
            requirements=[CapabilityRequirement("supports_write")],
        )
        assert chain["chain"] == [
            "capability-declaration",
            "capability-projection",
            "capability-selection",
            "provider-resolution",
            "condition-evaluation",
            "capability-consumption",
            "runtime-behaviour",
        ]
        assert chain["declaration"]["supports_write"] is True
        assert chain["selection"]["selected"] == "file_persistent_test"
        assert chain["resolution"]["provider_id"] == "file_persistent_test"
        assert "consumption_surface" in chain

    def test_int_2_projection_catalogue_read_only(self):
        root = tmp_root()
        registry, _provider = _file_registry(root)
        runtime = CapabilityAwareMemoryRuntime(registry)
        catalogue = runtime.project_catalogue()
        assert [d.provider_id for d in catalogue.descriptors] == ["file_persistent_test"]
        descriptor = runtime.descriptor_for("file_persistent_test")
        assert descriptor.provider_kind == "durable"

    def test_int_3_persist_routes_through_resolution_and_consumption(self):
        root = tmp_root()
        registry, _provider = _file_registry(root)
        runtime = CapabilityAwareMemoryRuntime(
            registry, boundary=MemoryBoundary(clock=lambda: FROZEN_CLOCK)
        )
        identity = _identity("corr-e13-persist")
        result = runtime.persist(
            "file_persistent_test",
            MemoryWriteEntry(text="capability-aware persistence"),
            identity,
            entry_id="memory:1",
            requirements=[CapabilityRequirement("supports_write")],
            replay_sequence=1,
            continuity_class=MemoryContinuityClass.RESTART_SURVIVABLE,
        )
        assert result["resolution"]["provider_id"] == "file_persistent_test"
        assert result["consumption"]["capability"] == "supports_write"
        assert result["persistence"]["lifecycle_state"] == "persistent"
        assert result["persistence"]["execution_id"] == "exec-E13-0001"

        # Unmet required capabilities fail persistence loudly.
        with pytest.raises(CapabilityNegotiationError):
            runtime.persist(
                "file_persistent_test",
                MemoryWriteEntry(text="must fail"),
                identity,
                entry_id="memory:2",
                requirements=[CapabilityRequirement("supports_replay_streaming")],
            )

    def test_int_4_recover_and_replay_under_capability_aware_selection(self):
        root = tmp_root()
        correlation_id = "corr-e13-replay"
        registry_a, _provider_a = _file_registry(root)
        runtime_a = CapabilityAwareMemoryRuntime(
            registry_a, boundary=MemoryBoundary(clock=lambda: FROZEN_CLOCK)
        )
        identity = _identity(correlation_id)
        for seq, text in enumerate(
            ["observed: prefers concise answers", "observed: region eu-west"], start=1
        ):
            runtime_a.persist(
                "file_persistent_test",
                MemoryWriteEntry(text=text),
                identity,
                entry_id=f"memory:{seq}",
                replay_sequence=seq,
                continuity_class=MemoryContinuityClass.RESTART_SURVIVABLE,
            )

        # Process termination: discard all Execution A objects.
        del runtime_a, registry_a

        # Process recreated from persisted state only.
        registry_b, _provider_b = _file_registry(root)
        runtime_b = CapabilityAwareMemoryRuntime(
            registry_b, boundary=MemoryBoundary(clock=lambda: FROZEN_CLOCK_LATER)
        )
        recovered = runtime_b.recover("file_persistent_test")
        assert recovered["recovery"]["recovered"] == 2
        assert recovered["recovery"]["rejected"] == 0
        assert len(recovered["records"]) == 2

        replayed = runtime_b.replay("file_persistent_test", correlation_id=correlation_id)
        assert replayed["identity_continuous"] is True
        assert replayed["validation"]["correlation_id_match"] is True
        assert replayed["consumption"]["capability"] == "supports_retrieval"

    def test_int_5_special_assessment_replay_capability_validation(self):
        """The commission's principal E:13 sequence: capability-aware runtime
        selection must not invalidate the E:11 outcomes (persist → recover →
        replay → identity continuity) — and the capability chain is exercised
        end to end through the dedicated file-based persistent test provider.
        """
        root = tmp_root()
        correlation_id = "corr-e13-special"

        registry_a, _ = _file_registry(root)
        runtime_a = CapabilityAwareMemoryRuntime(
            registry_a, boundary=MemoryBoundary(clock=lambda: FROZEN_CLOCK)
        )
        resolution = runtime_a.resolve(
            "file_persistent_test",
            kind="durable",
            requirements=[CapabilityRequirement("supports_write")],
            condition_requirements=[
                ConditionRequirement(
                    CapabilityConditionKind.CONTINUITY,
                    "continuity_class=restart-survivable",
                )
            ],
        )
        assert resolution.negotiation is not None
        assert resolution.negotiation.satisfied is True
        assert resolution.conditions is not None
        continuity_outcomes = [
            o
            for o in resolution.conditions.outcomes
            if o.kind is CapabilityConditionKind.CONTINUITY
        ]
        assert continuity_outcomes
        assert all(o.state is ConditionState.SATISFIED for o in continuity_outcomes)
        identity = _identity(correlation_id)
        for seq, text in enumerate(
            ["A: fact one", "A: fact two", "A: fact three"], start=1
        ):
            runtime_a.persist(
                "file_persistent_test",
                MemoryWriteEntry(text=text),
                identity,
                entry_id=f"memory:{seq}",
                replay_sequence=seq,
                continuity_class=MemoryContinuityClass.RESTART_SURVIVABLE,
            )
        del runtime_a, registry_a, resolution

        registry_b, provider_b = _file_registry(root)
        runtime_b = CapabilityAwareMemoryRuntime(
            registry_b, boundary=MemoryBoundary(clock=lambda: FROZEN_CLOCK_LATER)
        )
        # The full executable chain is inspectable in the recreated process.
        chain = runtime_b.capability_chain(
            "file_persistent_test",
            requirements=[CapabilityRequirement("supports_write")],
            condition_requirements=[
                ConditionRequirement(
                    CapabilityConditionKind.CONTINUITY,
                    "continuity_class=restart-survivable",
                )
            ],
        )
        assert chain["declaration"]["continuity_class"] == "restart-survivable"

        replayed = runtime_b.replay("file_persistent_test", correlation_id=correlation_id)
        assert replayed["identity_continuous"] is True
        assert replayed["plan"]["correlation_id"] == correlation_id
        assert replayed["plan"]["selected_ids"] == [
            "memory:1",
            "memory:2",
            "memory:3",
        ]
        assert replayed["validation"]["execution_id_match"] is True
        # The human-inspectable store underpins the demonstration.
        assert provider_b.store_path().exists()

    def test_int_5_runtime_surfaces_available(self):
        root = tmp_root()
        registry, _ = _file_registry(root)
        runtime = CapabilityAwareMemoryRuntime(registry)
        selection = runtime.select([CapabilityRequirement("supports_write")])
        assert selection.selected is not None
        assert selection.selected.provider_id == "file_persistent_test"
        pipeline = runtime.consumption_pipeline("file_persistent_test")
        assert pipeline.descriptor.provider_id == "file_persistent_test"
        with pytest.raises(Exception) as excinfo:
            runtime.descriptor_for("missing")
        _assert_failure_facts(excinfo, code="E13-RES-001")
