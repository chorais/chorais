"""ECOS-CORE Stratum 2 — dark validation for the ADR-0102 capability/trait
architecture and the ADR-0103 resource architecture.

Dark tests prove the architecture fails safely and predictably when its
normative boundaries are attacked: unattributed declarations, implicit
capability injection, free-form vocabulary, identity collapse, declared/observed
collapse, ungoverned transport postures, and stage-boundary leakage.
"""

from __future__ import annotations

import pytest

from chorais.execution.capability_contract import (
    CAPABILITY_METADATA_KEY,
    CapabilityDeclaration,
    CapabilityDeclarationError,
    CapabilityHydrationError,
    CapabilityProvenanceError,
    CapabilityVocabularyError,
    hydrate_capability_declarations,
    parse_manifest_capability_declarations,
    register_extensible_capability,
)
from chorais.execution.capability_matching import (
    CapabilityMatchingBoundaryError,
    CapabilityMatchingEngine,
    CapabilityRequirement,
)
from chorais.execution.plugin_manifest_contract import PluginManifest
from chorais.execution.resource_contract import (
    DeclaredObservedCollapseError,
    EvaluationTopology,
    FilterResult,
    FreshnessStatus,
    Observation,
    ObservationSource,
    ObservationState,
    ObservationTransportIntegrityError,
    Resource,
    ResourceFilter,
    ResourceFilteringBoundaryError,
    ResourceObservationError,
    ResourceRequirement,
    ResourceStateError,
    SurfaceClass,
    assert_declared_not_observed,
    assert_federated_not_current,
    assert_observation_transport_governed,
    evaluate_freshness,
)


def _manifest(**declarations) -> PluginManifest:
    return PluginManifest(
        name="vector-plugin",
        version="1.2.0",
        namespace="plugins",
        declarations=dict(declarations),
    )


# ---------------------------------------------------------------------------
# DT-0102 — capability architecture dark paths
# ---------------------------------------------------------------------------


def test_dt_0102_01_implementation_named_capability_fails_loudly():
    # NR-1: an implementation reference can never masquerade as a capability.
    with pytest.raises(CapabilityVocabularyError):
        CapabilityDeclaration(capability="qdrant", source="vector-plugin@1.2.0")
    manifest = _manifest(capabilities=["qdrant"])
    with pytest.raises(CapabilityVocabularyError):
        parse_manifest_capability_declarations(manifest)


def test_dt_0102_02_unattributed_declaration_fails_admissibility():
    # NR-4: declarations without attributable source are rejected, never defaulted.
    with pytest.raises(CapabilityProvenanceError):
        CapabilityDeclaration(capability="vector-storage", source="")
    with pytest.raises(CapabilityProvenanceError):
        CapabilityDeclaration(capability="vector-storage", source="   ")


def test_dt_0102_03_implicit_capability_injection_fails_hydration():
    # NR-7: hydration creates no capabilities beyond the declared set.
    manifest = _manifest(capabilities=["vector-storage"])
    metadata = hydrate_capability_declarations(manifest, {})
    # structural attack: a post-hydration injected capability is detected
    poisoned = dict(metadata)
    poisoned[CAPABILITY_METADATA_KEY] = metadata[CAPABILITY_METADATA_KEY] + (
        {"capability": "tool-invocation", "source": "runtime-injection", "declared_traits": []},
    )
    with pytest.raises(CapabilityHydrationError) as excinfo:
        from chorais.execution.capability_contract import assert_no_implicit_capabilities

        assert_no_implicit_capabilities(("vector-storage",), poisoned)
    assert "NR-7" in str(excinfo.value)
    # re-hydration onto metadata already carrying capabilities is refused
    with pytest.raises(CapabilityHydrationError):
        hydrate_capability_declarations(_manifest(capabilities=["text-embedding"]), metadata)


def test_dt_0102_04_free_form_vocabulary_rejected_even_when_registered_later():
    # §7.2: names SHALL NOT become uncontrolled free-form strings.
    with pytest.raises(CapabilityVocabularyError):
        CapabilityDeclaration(capability="totally-made-up-capability", source="x@1")
    # registration legitimises exactly the registered name — not variants
    register_extensible_capability("approved-extensible")
    CapabilityDeclaration(capability="approved-extensible", source="x@1")
    with pytest.raises(CapabilityVocabularyError):
        CapabilityDeclaration(capability="approved-extensible-extra", source="x@1")


def test_dt_0102_05_malformed_declaration_payloads_fail_loudly():
    with pytest.raises(CapabilityDeclarationError):
        parse_manifest_capability_declarations(
            _manifest(capabilities="not-a-list")
        )
    with pytest.raises(CapabilityDeclarationError):
        parse_manifest_capability_declarations(_manifest(capabilities=[{"description": "no name"}]))
    with pytest.raises(CapabilityDeclarationError):
        parse_manifest_capability_declarations(_manifest(capabilities=[{"name": "", "x": 1}]))


def test_dt_0102_06_matching_boundary_leakage_is_impossible():
    # NR-6/BC-2: the engine carries no downstream-stage API surface.
    engine = CapabilityMatchingEngine()
    with pytest.raises(Exception):
        engine.select  # noqa: B018 — attribute must not exist
    del engine
    engine2 = CapabilityMatchingEngine()
    api = {name for name in dir(engine2) if not name.startswith("_")}
    assert not api & {"select", "resolve", "admit", "execute", "schedule", "score", "rank"}
    # a doctored terminus cannot be smuggled through the result carrier
    with pytest.raises(CapabilityMatchingBoundaryError):
        from chorais.execution.capability_matching import MatchingResult

        MatchingResult(
            requirement_capability="vector-storage",
            candidate_possibilities=(),
            stage_terminus="admission",
        )


# ---------------------------------------------------------------------------
# DT-0103 — resource architecture dark paths
# ---------------------------------------------------------------------------


_SOURCE = ObservationSource(kind="node-probe", node="node-a")


def test_dt_0103_01_unattributed_value_cannot_become_observed():
    # NR-2: a value without an underlying observation cannot be represented as
    # Observed — assumed state is rejected or surfaces as Unknown.
    with pytest.raises(ResourceStateError):
        Resource(
            name="vram_free_bytes",
            surface_class=SurfaceClass.MEASUREMENT,
            state=ObservationState.OBSERVED,
        )
    # an observation without source attribution cannot be constructed
    with pytest.raises(ResourceObservationError):
        Observation(value=10.0, time=1000.0, surface_class=SurfaceClass.MEASUREMENT, source=None)
    # the assumed path is explicit: UNKNOWN, never OBSERVED
    assumed = Resource(
        name="vram_free_bytes",
        surface_class=SurfaceClass.MEASUREMENT,
        state=ObservationState.UNKNOWN,
    )
    assert assumed.state is ObservationState.UNKNOWN
    with pytest.raises(ResourceStateError):
        assumed.observed_value()


def test_dt_0103_02_state_collapse_attacks_fail():
    # §7.3: Unknown cannot carry an observation; Unavailable requires one.
    with pytest.raises(ResourceStateError):
        Resource(
            name="vram_free_bytes",
            surface_class=SurfaceClass.MEASUREMENT,
            state=ObservationState.UNKNOWN,
            observation=Observation(
                value=1.0, time=1000.0, surface_class=SurfaceClass.MEASUREMENT, source=_SOURCE
            ),
        )
    with pytest.raises(ResourceStateError):
        Resource(
            name="node-a-reachable",
            surface_class=SurfaceClass.AVAILABILITY,
            state=ObservationState.UNAVAILABLE,
        )
    # an availability observation cannot underwrite Unavailable on a
    # measurement surface (surface classes never merged, §7.4)
    with pytest.raises(ResourceStateError):
        Resource(
            name="vram_free_bytes",
            surface_class=SurfaceClass.MEASUREMENT,
            state=ObservationState.UNAVAILABLE,
            observation=Observation(
                value=False, time=1000.0, surface_class=SurfaceClass.AVAILABILITY, source=_SOURCE
            ),
        )


def test_dt_0103_03_staleness_is_recorded_not_invalidity():
    resource = Resource(
        name="vram_free_bytes",
        surface_class=SurfaceClass.MEASUREMENT,
        state=ObservationState.OBSERVED,
        observation=Observation(
            value=5.0, time=0.0, surface_class=SurfaceClass.MEASUREMENT, source=_SOURCE
        ),
    )
    assert evaluate_freshness(resource, now=10**9, max_age_seconds=1.0) is FreshnessStatus.STALE
    # §10.3: stale value remains retrievable — no auto-invalidation
    assert resource.observed_value() == 5.0


def test_dt_0103_04_declared_grammar_block_never_becomes_observed():
    # §8.4: the declared resources block is grammar-side (ADR-0106) and never
    # convertible into observed Resources.
    declared_block = {"gpu": {"count": 2}, "memory_gb": 64}
    with pytest.raises(DeclaredObservedCollapseError) as excinfo:
        assert_declared_not_observed(declared_block)
    assert "ADR-0106" in str(excinfo.value)


def test_dt_0103_05_ungoverned_transport_posture_rejected():
    # §11.6/NR-8: verify_signatures=False without an explicit governance record
    # is exactly the estate posture the boundary forbids inheriting.
    with pytest.raises(ObservationTransportIntegrityError) as excinfo:
        assert_observation_transport_governed({"verify_signatures": False})
    assert "ADR-0105" in str(excinfo.value)
    # with an explicit governance record, the posture is admitted as governed
    assert_observation_transport_governed(
        {"verify_signatures": False, "governance_record": "AD-ECOS-CORE-0105-TRANSPORT-01"}
    )
    # signature-verifying transports need no governance record
    assert_observation_transport_governed({"verify_signatures": True})


def test_dt_0103_06_filtering_boundary_leakage_is_impossible():
    flt = ResourceFilter()
    api = {name for name in dir(flt) if not name.startswith("_")}
    assert not api & {"select", "resolve", "admit", "execute", "schedule", "score", "rank"}
    flt.assert_stage_boundary()  # legitimate call passes
    # doctored stage carrier rejected
    with pytest.raises(ResourceFilteringBoundaryError):
        FilterResult(
            requirement_attribute="vram_free_bytes",
            remaining_possibilities=(),
            stage="admission",
        )
    # malformed requirements fail loudly before filtering
    with pytest.raises(ResourceObservationError):
        ResourceRequirement(attribute="vram_free_bytes", operator="~>", value=1)
    with pytest.raises(ResourceObservationError):
        ResourceRequirement(attribute="vram_free_bytes", operator=">=", value="24GB")


def test_dt_0103_07_federated_data_never_current():
    # §11.5 golden posture: federated data is Most Recently Known State.
    resource = Resource(
        name="vram_free_bytes",
        surface_class=SurfaceClass.MEASUREMENT,
        state=ObservationState.OBSERVED,
        observation=Observation(
            value=1.0, time=1000.0, surface_class=SurfaceClass.MEASUREMENT, source=_SOURCE
        ),
        freshness=FreshnessStatus.CURRENT,
    )
    with pytest.raises(ResourceStateError):
        assert_federated_not_current(resource, EvaluationTopology.FEDERATED)
    # locally evaluated freshness of CURRENT is legitimate
    assert_federated_not_current(resource, EvaluationTopology.LOCAL_JIT)


def test_dt_0103_08_matching_never_mints_identity_and_rejects_malformed_inputs():
    # §14A/RA-5/RA-6: matching consumes identities verbatim — it never mints one.
    engine = CapabilityMatchingEngine()
    provider = {
        "registry_object_identity": "registry.a@1.0.0",
        CAPABILITY_METADATA_KEY: (
            {"capability": "vector-storage", "source": "x@1", "declared_traits": []},
        ),
    }
    result = engine.match(CapabilityRequirement(capability="vector-storage"), [provider])
    assert result.candidate_possibilities[0].registry_object_identity == "registry.a@1.0.0"
    # a doctored identity on the possibility carrier is rejected at construction
    with pytest.raises(CapabilityMatchingBoundaryError):
        from chorais.execution.capability_matching import CandidatePossibility

        CandidatePossibility(registry_object_identity="", provided_capability="vector-storage")
    # malformed registry-object inputs fail loudly rather than silently passing
    with pytest.raises(CapabilityDeclarationError):
        engine.match(CapabilityRequirement(capability="vector-storage"), ["not-a-mapping"])
    # requirements naming unresolvable vocabulary fail loudly (no silent default)
    with pytest.raises(CapabilityVocabularyError):
        engine.match(CapabilityRequirement(capability="no-such-capability"), [provider])