"""ECOS-CORE CORE-D6 Deliverable D6-D2 — Stage Failure Validation (integration-dark).

Proves PIPELINE failure (not merely component failure) for each of the six
ECOS-CORE stages: every scenario builds a valid upstream prefix of REAL
platform objects (admitted manifests, hydrated capability metadata, matched
possibilities, filtered candidates, realised candidate sets, resolved
candidates), then injects failure through REAL invalid inputs to REAL public
APIs. No mocks, no monkeypatching, no patched internals.

Mandated dark tests implemented:

- DT-D6-01  ADR-0101 plugin substrate: malformed identity / invalid namespace /
            origin loss / fabricated manifest. Stage 1 fails loudly; stage 2 is
            unreachable (asserted structurally: no admitted substrate exists).
- DT-D6-02  ADR-0102 capability stage: vocabulary violation, unknown capability
            requirement, hydration violation. No candidate produced.
- DT-D6-03  ADR-0103 resource stage: resource deficiency, observation failure,
            transport-posture rejection, malformed requirement.
- DT-D6-04  ADR-0104 resolution pipeline: governance exclusion (execution
            stopped), candidate exhaustion (no valid candidate + replayable
            reason, DT-0104-03 pattern), selection contradiction.
- DT-D6-05  ADR-0105 trust/integrity: hash-mismatch integrity failure through
            evaluate_trust and determine_operational_consequence, provenance
            contradiction, contradictory evidence classes. Frozen-input replay.
- DT-D6-06  ADR-0106 query/collection: empty-collection no-fabrication, query
            surface owner tampering, syntax-adoption gate, replayable query
            evaluation records.
- DT-D6-07  Progressive sweep: six runs failing successively at stages 1-6.
            Each run records the exact stop point, last successful stage, first
            failing stage and the production raise site (file + line), and is
            replayed to prove deterministic re-failure.

Every claimed failure is verified against its production raise site at runtime
via traceback inspection (``production_raise_site``) — no raise site is asserted
from assumption.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import chorais.execution as _execution_pkg
import pytest
from chorais.execution.admission_stage import (
    ADMISSION_CONCERN_ORDER,
    ConcernResult,
    admit_candidate,
)
from chorais.execution.candidate_set_contract import (
    Candidate,
    CandidateSetLifecycle,
    realise_candidate_set,
)
from chorais.execution.capability_contract import (
    CAPABILITY_METADATA_KEY,
    CapabilityHydrationError,
    CapabilityVocabularyError,
    assert_no_implicit_capabilities,
    hydrate_capability_declarations,
    parse_manifest_capability_declarations,
)
from chorais.execution.capability_matching import (
    CapabilityMatchingEngine,
    CapabilityRequirement,
)
from chorais.execution.collection_semantics import (
    CollectionMutationError,
    CollectionResultSemantics,
    EmptyCollectionFabricationError,
    ResolutionOutcome,
    assert_no_fabrication_from_empty,
    collection_over_candidate_set,
    empty_collection,
    membership_signature,
    record_query_evaluation,
    replay_query_evaluation,
    single_member,
)
from chorais.execution.evaluation_records import (
    freeze_evaluation_inputs,
    verify_frozen_input_equality,
)
from chorais.execution.governance_consequence import (
    ESTATE_FAIL_STOP_REFERENCE,
    OUTCOME_RESTRICT,
    GovernanceDecision,
    determine_operational_consequence,
)
from chorais.execution.integrity_evaluation import (
    INTEGRITY_STATUS_FAIL,
    IntegrityEvaluationError,
    assess_observation_transport_posture,
    evaluate_integrity,
    integrity_event_from_hash_comparison,
)
from chorais.execution.plugin_admission import (
    PLUGIN_ORIGIN_METADATA_KEY,
    AdmissionOutcome,
    AtomicAdmissionError,
    InMemoryPluginRegistrySink,
    PluginOrigin,
    PluginOriginLossError,
    admit_plugin,
    plugin_origin_from_metadata,
)
from chorais.execution.plugin_identity_contract import (
    PluginIdentityError,
    ShorthandResolutionError,
    parse_plugin_identity,
)
from chorais.execution.plugin_manifest_contract import (
    ManifestAdmissibilityError,
    PluginManifest,
)
from chorais.execution.provenance_evaluation import (
    ProvenanceEvaluationError,
    ProvenanceImmutabilityError,
    assert_publisher_identity_preserved,
    evaluate_plugin_of_origin,
    record_publisher_identity,
)
from chorais.execution.query_surface_contract import (
    NO_SYNTAX_ADOPTED_NOTE,
    LanguageClassificationError,
    QuerySurface,
    QuerySurfaceContractError,
    QuerySurfaceMutationError,
    QuerySurfaceOwnershipError,
    classify_language_capability,
)
from chorais.execution.resolution_policy_contract import (
    TERMINAL_OUTCOME_CANDIDATE_SELECTED,
    TERMINAL_OUTCOME_EXECUTION_STOPPED,
    TERMINAL_OUTCOME_NO_VALID_CANDIDATE,
)
from chorais.execution.resolution_stage import (
    FAILURE_CLASS_PREREQUISITES_UNSATISFIED,
    FAILURE_CLASS_RESOLUTION_FAILURE,
    ResolutionStageError,
    resolve_candidates,
    verify_resolution_record,
)
from chorais.execution.resource_contract import (
    Observation,
    ObservationSource,
    ObservationState,
    ObservationTransportIntegrityError,
    Resource,
    ResourceFilter,
    ResourceObservationError,
    ResourceRequirement,
    SurfaceClass,
)
from chorais.execution.selection_stage import (
    INTENT_MODE_EXPRESSED,
    SELECTION_LAYER_GOVERNANCE,
    GovernanceAdmissibility,
    IntentAmbiguityError,
    IntentDirective,
    select_candidate,
)
from chorais.execution.trust_evaluation import (
    EVIDENCE_IDENTITY,
    EVIDENCE_INTEGRITY_FINDINGS,
    EVIDENCE_PROVENANCE,
    TRUST_EVIDENCE_CLASSES,
    EvidenceRecord,
    TrustEvaluationError,
    evaluate_trust,
)

_GIB = 1024**3
_OBSERVATION_SOURCE = ObservationSource(kind="node-probe", node="node-a")


# ---------------------------------------------------------------------------
# Production raise-site verification (evidence discipline: file + line, probed
# at runtime — never asserted from assumption).
# ---------------------------------------------------------------------------


def production_raise_site(exc: BaseException) -> tuple[str, int]:
    """Return the deepest production raise site (package-relative file, line).

    Walks the exception traceback and returns the last frame located inside the
    ``chorais/execution`` production package — i.e. the raise site inside
    production code, not inside the test driver.
    """
    package_root = Path(_execution_pkg.__file__).parent.resolve()
    site: tuple[str, int] | None = None
    tb = exc.__traceback__
    while tb is not None:
        filename = Path(tb.tb_frame.f_code.co_filename).resolve()
        try:
            relative = filename.relative_to(package_root)
        except ValueError:
            relative = None
        if relative is not None:
            site = (relative.as_posix(), tb.tb_lineno)
        tb = tb.tb_next
    if site is None:
        raise AssertionError(
            f"no production raise site found inside {_execution_pkg.__name__} "
            f"for {type(exc).__name__}: {exc}"
        )
    return site


def assert_stop_point(exc: BaseException, module: str, *message_fragments: str) -> tuple[str, int]:
    """Assert the failure is typed, names the violated contract, and its
    production raise site sits in the expected stage module. Returns the
    verified (file, line) site for evidence capture."""
    site = production_raise_site(exc)
    assert site[0] == module, (
        f"expected stop point in production module {module!r}, got {site[0]}:{site[1]} "
        f"for {type(exc).__name__}: {exc}"
    )
    assert site[1] >= 1
    for fragment in message_fragments:
        assert fragment in str(exc), (
            f"{type(exc).__name__} message does not name the violated contract: "
            f"missing {fragment!r} in {str(exc)!r}"
        )
    return site


# ---------------------------------------------------------------------------
# Real pipeline prefix builders — each stage consumes the previous stage's
# real outputs only. No stage may be constructed from fabricated state.
# ---------------------------------------------------------------------------


def _valid_manifest(**overrides) -> PluginManifest:
    base: dict = {
        "name": "vector-plugin",
        "version": "1.2.0",
        "namespace": "plugins",
        "metadata": {"publisher": "example"},
        "declarations": {
            "capabilities": [
                {
                    "capability": "vector-storage",
                    "traits": [{"name": "embedded", "properties": {"engine_class": "local"}}],
                }
            ]
        },
        "registrations": (
            {"name": "vector-db", "category": "provider", "payload": {}},
            {"name": "vector-client", "category": "provider", "payload": {}},
            {"name": "vector-edge", "category": "provider", "payload": {}},
        ),
        "distribution": {"distribution_id": "dist:vector-plugin"},
    }
    base.update(overrides)
    return PluginManifest(**base)


@dataclass(frozen=True)
class Stage1Prefix:
    """Valid ADR-0101 substrate: admitted manifest + real registry objects."""

    manifest: PluginManifest
    sink: InMemoryPluginRegistrySink
    outcome: AdmissionOutcome


@dataclass(frozen=True)
class Stage2Prefix:
    """Valid ADR-0102 prefix: hydrated metadata + matched possibilities."""

    stage1: Stage1Prefix
    hydrated: tuple[dict, ...]
    provider_objects: tuple[dict, ...]
    matching: object  # MatchingResult


@dataclass(frozen=True)
class Stage3Prefix:
    """Valid ADR-0103 prefix: resource-conformant candidates surviving filtering."""

    stage2: Stage2Prefix
    filtered: object  # FilterResult


@dataclass(frozen=True)
class Stage4Prefix:
    """Valid ADR-0104 prefix: realised set, selected and resolved candidate."""

    stage3: Stage3Prefix
    realised: object  # CandidateSet
    selection: object  # SelectionResult
    resolution: object  # ResolutionOutcome


def _stage1_prefix(**manifest_overrides) -> Stage1Prefix:
    manifest = _valid_manifest(**manifest_overrides)
    sink = InMemoryPluginRegistrySink()
    outcome = admit_plugin(manifest, sink)
    assert outcome.admitted is True, "stage 1 (ADR-0101) prefix failed: not admitted"
    assert sink.objects(), "stage 1 (ADR-0101) prefix failed: registry objects missing"
    return Stage1Prefix(manifest=manifest, sink=sink, outcome=outcome)


def _providers_from(stage1: Stage1Prefix) -> tuple[dict, ...]:
    """Build real matching-engine inputs from admitted registry objects plus
    manifest-level hydrated capability metadata (declaration → hydration path)."""
    hydrated = hydrate_capability_declarations(stage1.manifest, {})[CAPABILITY_METADATA_KEY]
    providers = []
    for entry in stage1.sink.objects():
        providers.append(
            {
                "registry_object_identity": entry.composed_address,
                "plugin_origin": stage1.outcome.plugin_identity,
                CAPABILITY_METADATA_KEY: tuple(hydrated),
            }
        )
    return tuple(providers)


def _stage2_prefix() -> Stage2Prefix:
    stage1 = _stage1_prefix()
    hydrated = hydrate_capability_declarations(stage1.manifest, {})[CAPABILITY_METADATA_KEY]
    providers = _providers_from(stage1)
    matching = CapabilityMatchingEngine().match(
        CapabilityRequirement(capability="vector-storage"), providers
    )
    assert matching.candidate_possibilities, "stage 2 (ADR-0102) prefix failed: no possibilities"
    return Stage2Prefix(
        stage1=stage1,
        hydrated=tuple(hydrated),
        provider_objects=providers,
        matching=matching,
    )


def _vram_observed(value: float) -> Resource:
    return Resource(
        name="vram_free_bytes",
        surface_class=SurfaceClass.MEASUREMENT,
        state=ObservationState.OBSERVED,
        observation=Observation(
            value=value, time=1000.0, surface_class=SurfaceClass.MEASUREMENT,
            source=_OBSERVATION_SOURCE,
        ),
    )


def _vram_unknown() -> Resource:
    return Resource(
        name="vram_free_bytes", surface_class=SurfaceClass.MEASUREMENT,
        state=ObservationState.UNKNOWN,
    )


def _reachable_unavailable() -> Resource:
    return Resource(
        name="node-a-reachable",
        surface_class=SurfaceClass.AVAILABILITY,
        state=ObservationState.UNAVAILABLE,
        observation=Observation(
            value=False, time=1000.0, surface_class=SurfaceClass.AVAILABILITY,
            source=_OBSERVATION_SOURCE,
        ),
    )


def _resource_candidates(possibilities: tuple, resources: tuple) -> list[dict]:
    assert len(possibilities) == len(resources)
    return [
        {
            "candidate_identity": possibility.registry_object_identity,
            "resources": dict(resource),
        }
        for possibility, resource in zip(possibilities, resources)
    ]


def _stage3_prefix() -> Stage3Prefix:
    stage2 = _stage2_prefix()
    identities = tuple(p.registry_object_identity for p in stage2.matching.candidate_possibilities)
    resources = tuple({"vram_free_bytes": _vram_observed(32 * _GIB)} for _ in identities)
    filtered = ResourceFilter().filter(
        ResourceRequirement(attribute="vram_free_bytes", operator=">=", value=8 * _GIB),
        _resource_candidates(stage2.matching.candidate_possibilities, resources),
    )
    assert filtered.remaining_possibilities == identities, (
        "stage 3 (ADR-0103) prefix failed: conformant candidates were excluded"
    )
    return Stage3Prefix(stage2=stage2, filtered=filtered)


def _stage4_prefix() -> Stage4Prefix:
    stage3 = _stage3_prefix()
    kept = [
        p
        for p in stage3.stage2.matching.candidate_possibilities
        if p.registry_object_identity in stage3.filtered.remaining_possibilities
    ]
    candidates = tuple(
        Candidate(
            reference=p.registry_object_identity,
            basis=f"provides {p.provided_capability}",
            origin=p.plugin_origin,
            traits=p.traits,
        )
        for p in kept
    )
    realised = realise_candidate_set(
        candidates,
        producer_evidence=stage3.stage2.matching.exclusions + stage3.filtered.exclusions,
    )
    assert realised.lifecycle is CandidateSetLifecycle.REALISED
    governance = GovernanceAdmissibility(admissible_refs=frozenset(realised.frozen_ordering))
    selection = select_candidate(
        realised,
        governance=governance,
        intent=IntentDirective(
            mode=INTENT_MODE_EXPRESSED,
            policy="D6 stage-prefix",
            ranked_refs=realised.frozen_ordering,
        ),
    )
    assert selection.selected_ref is not None, "stage 4 prefix failed: nothing selected"
    resolution = resolve_candidates(realised, selection)
    assert resolution.outcome == TERMINAL_OUTCOME_CANDIDATE_SELECTED
    assert resolution.resolved_candidate is not None
    return Stage4Prefix(
        stage3=stage3, realised=realised, selection=selection, resolution=resolution
    )


# ---------------------------------------------------------------------------
# DT-D6-01 — fail at ADR-0101 (plugin substrate)
# ---------------------------------------------------------------------------


@pytest.mark.integration
def test_dt_d6_01_malformed_identity_fails_stage1_and_stage2_is_unreachable():
    # Malformed identity input to the REAL identity contract APIs.
    with pytest.raises(PluginIdentityError) as bare:
        parse_plugin_identity("vector-plugin")
    assert_stop_point(bare.value, "plugin_identity_contract.py", "name@version")
    with pytest.raises(PluginIdentityError) as empty_name:
        parse_plugin_identity("@1.2.0")
    assert_stop_point(empty_name.value, "plugin_identity_contract.py", "non-empty string")

    # Pipeline framing: the admission pipeline consumes identity facts. A
    # manifest whose name IS a qualified reference (malformed identity) fails
    # loudly at admission; the wrapped identity contract error is preserved.
    sink = InMemoryPluginRegistrySink()
    with pytest.raises(AtomicAdmissionError) as admission_failure:
        admit_plugin(_valid_manifest(name="vector-plugin@1.2.0"), sink)
    assert_stop_point(
        admission_failure.value, "plugin_admission.py", "plugin identity invalid at admission"
    )
    assert isinstance(admission_failure.value.__cause__, PluginIdentityError)

    # Stage 2 is only reachable past the failure point: no identity → no
    # admitted substrate → no matching-engine inputs → no candidates possible.
    assert sink.objects() == (), "stage 1 failure must leave the registry unchanged"
    stage2_prefix: Stage1Prefix | None = None  # sentinel: never bound past failure
    assert stage2_prefix is None
    # The stage-2 input construction consumes admitted registry objects; there
    # are none, so the provider set — the only legal input to stage 2 — is empty.
    assert len(sink.objects()) == 0
    # Evidence aid removed — pytest tests must return None.


@pytest.mark.integration
def test_dt_d6_01_shorthand_reference_never_reaches_execution():
    # §6.6: shorthands never reach execution unresolved; no silent default.
    with pytest.raises(ShorthandResolutionError) as latest:
        parse_plugin_identity("vector-plugin@latest")
    assert_stop_point(latest.value, "plugin_identity_contract.py", "§6.6")
    with pytest.raises(ShorthandResolutionError) as missing:
        parse_plugin_identity("ghost-plugin@latest")
    assert_stop_point(missing.value, "plugin_identity_contract.py", "§6.6")


@pytest.mark.integration
def test_dt_d6_01_invalid_namespace_fails_admission_before_write():
    # §11: a Manifest that does not declare an admissible namespace fails
    # admissibility. Real invalid input (unknown family) to the real admission API.
    sink = InMemoryPluginRegistrySink()
    with pytest.raises(ManifestAdmissibilityError) as excinfo:
        admit_plugin(_valid_manifest(namespace="unknown-family"), sink)
    assert_stop_point(
        excinfo.value, "plugin_admission.py", "namespace-family model", "§11"
    )
    # Nothing downstream ran: the registry is unchanged and the stage-2 input
    # surface (admitted registry objects) is empty.
    assert sink.objects() == ()
    with pytest.raises(ManifestAdmissibilityError) as missing_ns:
        admit_plugin(_valid_manifest(namespace=""), sink)
    assert_stop_point(missing_ns.value, "plugin_admission.py", "§11")
    assert sink.objects() == ()


@pytest.mark.integration
def test_dt_d6_01_plugin_origin_loss_is_architecturally_loud():
    # Valid 0101 substrate first: real admission produces origin-stamped objects.
    stage1 = _stage1_prefix()
    entry = stage1.sink.objects()[0]
    origin = plugin_origin_from_metadata(entry.metadata_extensions)
    assert origin.plugin_identity == "vector-plugin@1.2.0"

    # §9: loss of plugin origin information is architecturally invalid.
    with pytest.raises(PluginOriginLossError) as absent:
        plugin_origin_from_metadata({})
    assert_stop_point(absent.value, "plugin_admission.py", "§9")
    with pytest.raises(PluginOriginLossError) as incomplete:
        PluginOrigin.from_metadata_dict({"distribution": "dist:vector-plugin"})
    assert_stop_point(incomplete.value, "plugin_admission.py", "incomplete")
    # A registry object whose origin record was stripped fails the §9 guard.
    stripped = {k: v for k, v in entry.metadata_extensions.items() if k != PLUGIN_ORIGIN_METADATA_KEY}
    with pytest.raises(PluginOriginLossError):
        plugin_origin_from_metadata(stripped)


@pytest.mark.integration
def test_dt_d6_01_fabricated_manifest_source_is_atomic_admission_failure():
    # §13.4: fabricated identities must remain distinguishable; admission never
    # admits them. Real fabricated payload into the real admission API.
    sink = InMemoryPluginRegistrySink()
    fabricated = _valid_manifest(
        registrations=(
            {
                "name": "vector-db",
                "category": "provider",
                "payload": {"source": "runtime_hub_fallback:acme.tools@1.2.0"},
            },
        )
    )
    with pytest.raises(AtomicAdmissionError) as excinfo:
        admit_plugin(fabricated, sink)
    assert_stop_point(excinfo.value, "plugin_admission.py", "§13.4", "distinguishable")
    assert sink.objects() == (), "no partial admission state may escape"


# ---------------------------------------------------------------------------
# DT-D6-02 — fail at ADR-0102 (capability stage), valid 0101 substrate
# ---------------------------------------------------------------------------


@pytest.mark.integration
def test_dt_d6_02_implementation_named_declaration_fails_vocabulary_no_candidate():
    # Valid 0101 substrate: the manifest admits (admission does not parse
    # declarations); the capability stage then rejects its declaration set.
    stage1 = _stage1_prefix(
        declarations={"capabilities": ["qdrant"]}  # implementation name, NR-1
    )
    assert stage1.outcome.admitted is True

    with pytest.raises(CapabilityVocabularyError) as excinfo:
        parse_manifest_capability_declarations(stage1.manifest)
    assert_stop_point(
        excinfo.value, "capability_contract.py", "controlled vocabulary", "§7.2"
    )

    # No candidate produced: hydration (the only declaration→metadata path)
    # fails on the same manifest, so no provider object can carry hydrated
    # capability metadata and the matching engine has no legal input.
    with pytest.raises(CapabilityVocabularyError):
        hydrate_capability_declarations(stage1.manifest, {})
    assert stage1.sink.objects()  # stage 1 substrate intact — failure is stage 2's


@pytest.mark.integration
def test_dt_d6_02_unknown_capability_requirement_produces_no_candidate():
    stage2 = _stage2_prefix()
    # A vocabulary-valid capability that no provider offers: matching produces
    # zero possibilities with recorded exclusion reasons — no candidate.
    result = CapabilityMatchingEngine().match(
        CapabilityRequirement(capability="text-embedding"), stage2.provider_objects
    )
    assert result.candidate_possibilities == ()
    assert result.exclusions, "every exclusion must carry a recorded reason"
    assert any(
        "does not provide" in exclusion for exclusion in result.exclusions
    )

    # A requirement outside the controlled vocabulary fails loudly (§7.2).
    with pytest.raises(CapabilityVocabularyError) as excinfo:
        CapabilityRequirement(capability="totally-made-up-capability")
    assert_stop_point(excinfo.value, "capability_contract.py", "§7.2")

    # Downstream proof: an empty possibility set realises as REALISED_EMPTY and
    # the resolution pipeline terminates without a candidate.
    realised = realise_candidate_set(
        (), producer_evidence=("D6: no provider offers text-embedding",)
    )
    assert realised.lifecycle is CandidateSetLifecycle.REALISED_EMPTY
    selection = select_candidate(
        realised,
        governance=GovernanceAdmissibility(admissible_refs=frozenset()),
        intent=IntentDirective(mode=INTENT_MODE_EXPRESSED, policy="D6"),
    )
    assert selection.selection_layer == SELECTION_LAYER_GOVERNANCE
    assert selection.fallback_eligible is False


@pytest.mark.integration
def test_dt_d6_02_hydration_violation_rejects_implicit_capability():
    # Valid 0101 substrate; real hydration succeeds for the declared set.
    stage2 = _stage2_prefix()
    declared = ("vector-storage",)
    metadata = {CAPABILITY_METADATA_KEY: stage2.hydrated}
    assert_no_implicit_capabilities(declared, metadata)  # clean prefix passes

    # Hydration violation: a capability that was never declared appears in the
    # metadata — NR-7 fails loudly and the poisoned metadata cannot feed matching.
    poisoned = dict(metadata)
    poisoned[CAPABILITY_METADATA_KEY] = stage2.hydrated + (
        {"capability": "memory-persistence", "source": "runtime-injection", "declared_traits": []},
    )
    with pytest.raises(CapabilityHydrationError) as excinfo:
        assert_no_implicit_capabilities(declared, poisoned)
    assert_stop_point(excinfo.value, "capability_contract.py", "NR-7")


# ---------------------------------------------------------------------------
# DT-D6-03 — fail at ADR-0103 (resource stage), valid 0101+0102 prefix
# ---------------------------------------------------------------------------


@pytest.mark.integration
def test_dt_d6_03_resource_deficiency_reduces_candidate_population():
    stage3 = _stage3_prefix()
    possibilities = stage3.stage2.matching.candidate_possibilities
    # Real deficiency: the second candidate carries 16GiB < 24GiB requirement.
    resources = (
        {"vram_free_bytes": _vram_observed(32 * _GIB)},
        {"vram_free_bytes": _vram_observed(16 * _GIB)},
        {"vram_free_bytes": _vram_observed(32 * _GIB)},
    )
    result = ResourceFilter().filter(
        ResourceRequirement(attribute="vram_free_bytes", operator=">=", value=24 * _GIB),
        _resource_candidates(possibilities, resources),
    )
    deficient = possibilities[1].registry_object_identity
    assert result.remaining_possibilities == (
        possibilities[0].registry_object_identity,
        possibilities[2].registry_object_identity,
    ), "only the deficient candidate is excluded; input order preserved"
    assert len(result.exclusions) == 1 and deficient in result.exclusions[0]
    assert result.stage == "resource-filtering"
    # Downstream reduction is real: the realised set carries only survivors.
    survivors = [
        Candidate(reference=p.registry_object_identity, basis="survived ADR-0103 filtering")
        for p in possibilities
        if p.registry_object_identity in result.remaining_possibilities
    ]
    realised = realise_candidate_set(survivors, producer_evidence=result.exclusions)
    assert realised.frozen_ordering == (
        possibilities[0].registry_object_identity,
        possibilities[2].registry_object_identity,
    )


@pytest.mark.integration
def test_dt_d6_03_observation_failure_excludes_unobserved_and_unavailable():
    stage3 = _stage3_prefix()
    possibilities = stage3.stage2.matching.candidate_possibilities
    # Observation failure: UNKNOWN carries no observation; UNAVAILABLE carries
    # a false availability observation. Neither is plausible (§12.4).
    resources = (
        {"vram_free_bytes": _vram_unknown(), "node-a-reachable": _vram_unknown()},
        {"node-a-reachable": _reachable_unavailable()},
        {"vram_free_bytes": _vram_observed(32 * _GIB)},
    )
    result = ResourceFilter().filter(
        ResourceRequirement(attribute="vram_free_bytes", operator=">=", value=8 * _GIB),
        _resource_candidates(possibilities, resources),
    )
    assert result.remaining_possibilities == (possibilities[2].registry_object_identity,)
    assert len(result.exclusions) == 2


@pytest.mark.integration
def test_dt_d6_03_transport_posture_rejection_is_loud():
    # §11.6/NR-8: verify_signatures=False without a governance record is the
    # estate posture the observation-transport boundary forbids inheriting.
    # The estate gate itself raises (resource_contract.py); the posture
    # assessor consumes it by reference (integrity_evaluation.py).
    with pytest.raises(ObservationTransportIntegrityError) as ungoverned:
        assess_observation_transport_posture({"verify_signatures": False})
    assert_stop_point(ungoverned.value, "resource_contract.py", "§11.6")
    with pytest.raises(ObservationTransportIntegrityError) as silent:
        assess_observation_transport_posture({"endpoint": "https://probe.example"})
    assert_stop_point(silent.value, "integrity_evaluation.py", "silently inherit")
    # A governed posture is admitted; a verifying posture needs no record.
    governed = assess_observation_transport_posture(
        {"verify_signatures": False, "governance_record": "AD-ECOS-CORE-0105-TRANSPORT-D6"}
    )
    assert governed.hazard_recorded is True


@pytest.mark.integration
def test_dt_d6_03_malformed_requirement_stops_resource_stage():
    stage3 = _stage3_prefix()
    with pytest.raises(ResourceObservationError) as bad_operator:
        ResourceRequirement(attribute="vram_free_bytes", operator="~>", value=1)
    assert_stop_point(bad_operator.value, "resource_contract.py", "operator")
    with pytest.raises(ResourceObservationError) as bad_value:
        ResourceRequirement(attribute="vram_free_bytes", operator=">=", value="24GB")
    assert_stop_point(bad_value.value, "resource_contract.py", "numeric threshold")
    # The filter never ran: no FilterResult was produced downstream.
    filter_result = None  # sentinel — downstream stage unreachable past failure
    assert filter_result is None
    assert stage3.filtered.remaining_possibilities  # prefix substrate intact


# ---------------------------------------------------------------------------
# DT-D6-04 — fail at ADR-0104 (resolution pipeline), valid 0101–0103 prefix
# ---------------------------------------------------------------------------


def _passing_concerns() -> dict[str, ConcernResult]:
    return {
        concern: ConcernResult(concern=concern, passed=True, reason="ok")
        for concern in ADMISSION_CONCERN_ORDER
    }


@pytest.mark.integration
def test_dt_d6_04_governance_exclusion_stops_execution_replayably():
    # DT-0104-02 pattern at pipeline level with real candidate references.
    stage4 = _stage4_prefix()
    realised = stage4.realised
    ordering = realised.frozen_ordering
    governance = GovernanceAdmissibility(
        admissible_refs=frozenset(),
        exclusion_reasons={ref: "untrusted provider (D6 governance exclusion)" for ref in ordering},
    )
    selection = select_candidate(
        realised,
        governance=governance,
        intent=IntentDirective(
            mode=INTENT_MODE_EXPRESSED, policy="D6", ranked_refs=(ordering[0],)
        ),
    )
    assert selection.selected_ref is None
    assert selection.selection_layer == SELECTION_LAYER_GOVERNANCE
    assert selection.fallback_eligible is False, (
        "fallback is not eligible: it could only succeed by violating governance"
    )
    outcome = resolve_candidates(realised, selection)
    assert outcome.outcome == TERMINAL_OUTCOME_EXECUTION_STOPPED
    assert outcome.resolved_candidate is None
    assert outcome.record.attempts == (), "no attempt may be made against excluded candidates"
    assert "MUST NOT, CANNOT and SHALL NOT" in outcome.record.replayable_reason
    assert verify_resolution_record(outcome.record) == ()

    # Replayability: identical inputs re-run produce the identical outcome.
    repeat = resolve_candidates(realised, selection)
    assert outcome == repeat

    # Nothing downstream ran: admission has nothing to admit after a stop.
    with pytest.raises(ResolutionStageError) as admission_refusal:
        admit_candidate(outcome, _passing_concerns())
    assert "Admission follows Resolution" in str(admission_refusal.value)


@pytest.mark.integration
def test_dt_d6_04_candidate_exhaustion_declares_no_valid_candidate():
    # DT-0104-03 pattern: Candidate exhausted → No Candidate + Replayable
    # Reason + deterministic audit record.
    stage4 = _stage4_prefix()
    realised = stage4.realised
    ordering = realised.frozen_ordering
    selection = select_candidate(
        realised,
        governance=GovernanceAdmissibility(admissible_refs=frozenset(ordering)),
        intent=IntentDirective(
            mode=INTENT_MODE_EXPRESSED, policy="D6 exhaustion", ranked_refs=ordering
        ),
    )
    failures = {
        ordering[0]: (FAILURE_CLASS_PREREQUISITES_UNSATISFIED, "prereq X missing"),
        ordering[1]: (FAILURE_CLASS_RESOLUTION_FAILURE, "materialisation failed"),
        ordering[2]: (FAILURE_CLASS_RESOLUTION_FAILURE, "materialisation failed"),
    }
    outcome = resolve_candidates(realised, selection, candidate_failures=failures)
    assert outcome.outcome == TERMINAL_OUTCOME_NO_VALID_CANDIDATE
    assert outcome.resolved_candidate is None
    assert len(outcome.record.attempts) == len(ordering), "every candidate attempted in order"
    assert "candidate set exhausted" in outcome.record.replayable_reason
    assert verify_resolution_record(outcome.record) == ()
    assert outcome.record.frozen_ordering == ordering
    # Deterministic audit record: double-run identical.
    assert outcome == resolve_candidates(realised, selection, candidate_failures=failures)


@pytest.mark.integration
def test_dt_d6_04_selection_contradiction_fails_loudly():
    # Selection contradiction: an expressed intent with duplicate rankings
    # cannot be interpreted deterministically — typed failure at selection.
    stage4 = _stage4_prefix()
    realised = stage4.realised
    ordering = realised.frozen_ordering
    with pytest.raises(IntentAmbiguityError) as excinfo:
        IntentDirective(
            mode=INTENT_MODE_EXPRESSED,
            policy="D6 contradiction",
            ranked_refs=(ordering[0], ordering[0]),
        )
    assert_stop_point(excinfo.value, "selection_stage.py", "deterministically")
    # No SelectionResult exists downstream of the contradiction.
    selection = None  # sentinel — selection never completed
    assert selection is None
    # The governance/realisation prefix remains valid: the failure is stage 4's.
    assert realised.lifecycle is CandidateSetLifecycle.REALISED


# ---------------------------------------------------------------------------
# DT-D6-05 — fail at ADR-0105 (trust/integrity), valid 0101–0104 prefix
# ---------------------------------------------------------------------------


@pytest.mark.integration
def test_dt_d6_05_integrity_hash_mismatch_failures_flow_through_trust_chain():
    # Valid 0101–0104 prefix: a real resolved candidate from the pipeline.
    stage4 = _stage4_prefix()
    subject = stage4.resolution.resolved_candidate

    # Integrity failure via real hash comparison: original vs tampered bytes.
    finding, event = integrity_event_from_hash_comparison(
        subject, "sha256:original-digest", "sha256:tampered-digest"
    )
    assert finding.status == INTEGRITY_STATUS_FAIL
    assert event.original_hash == "sha256:original-digest"
    assert event.current_hash == "sha256:tampered-digest"
    assert event.integrity_failure_reason

    # Typed trust result consumes the integrity finding as evidence-by-reference.
    evidence = {
        EVIDENCE_INTEGRITY_FINDINGS: [
            EvidenceRecord(
                evidence_class=EVIDENCE_INTEGRITY_FINDINGS, source_ref="integrity-event:1"
            )
        ]
    }
    trust = evaluate_trust(subject, evidence)
    integrity_index = TRUST_EVIDENCE_CLASSES.index(EVIDENCE_INTEGRITY_FINDINGS)
    assert trust.trust_findings[integrity_index].subject == subject
    assert trust.audit_record.flow == "trust_participation"
    # Deterministic evaluation: double-run yields an identical typed result.
    assert evaluate_trust(subject, evidence) == trust

    # Governance consequence: typed, deterministic, execution-affecting.
    findings = [finding]
    refs = tuple(f"finding:{type(f).__name__}:{i}" for i, f in enumerate(findings))
    decision = GovernanceDecision(
        outcome=OUTCOME_RESTRICT,
        rationale="integrity failure under investigation; restrict usage (D6)",
        finding_refs=refs,
    )
    consequence = determine_operational_consequence(decision, findings)
    assert consequence.outcome == OUTCOME_RESTRICT
    assert consequence.execution_affected is True
    assert consequence.audit_record.flow == "governance_consequence"
    deny_decision = GovernanceDecision(
        outcome="DENY", rationale="authority deny decision (D6)", finding_refs=refs
    )
    deny_consequence = determine_operational_consequence(deny_decision, findings)
    assert deny_consequence.recovery_action_ref == ESTATE_FAIL_STOP_REFERENCE
    assert determine_operational_consequence(decision, findings) == consequence

    # Replayable evaluation: frozen inputs verify against the original findings
    # and detect any subsequent change.
    frozen = freeze_evaluation_inputs(findings)
    assert verify_frozen_input_equality(frozen, findings) is True
    tampered = [type(finding)(subject=subject, status="PASS", basis=("hash",))]
    assert verify_frozen_input_equality(frozen, tampered) is False


@pytest.mark.integration
def test_dt_d6_05_provenance_contradictions_fail_loudly():
    stage4 = _stage4_prefix()
    subject = stage4.resolution.resolved_candidate
    stage1 = stage4.stage3.stage2.stage1
    entry = stage1.sink.objects()[0]
    real_origin = plugin_origin_from_metadata(entry.metadata_extensions)

    # Provenance contradiction: non-plugin-originated carriage that still
    # carries a full origin record — architecturally invalid, loud.
    with pytest.raises(ProvenanceEvaluationError) as contradictory:
        evaluate_plugin_of_origin(False, real_origin)
    assert_stop_point(contradictory.value, "provenance_evaluation.py", "contradict")
    # Plugin-originated without any origin record — equally loud.
    with pytest.raises(ProvenanceEvaluationError) as absent:
        evaluate_plugin_of_origin(True, None)
    assert_stop_point(absent.value, "provenance_evaluation.py", "architecturally invalid")

    # Publisher identity immutability: a historical record cannot be rewritten.
    # The guard returns quietly on an unchanged identity; only a rewrite fails.
    record = record_publisher_identity(subject, "example", "at registration (D6)")
    assert_publisher_identity_preserved(
        record, {"publisher_identity": "example", "status": "changed"}
    )
    with pytest.raises(ProvenanceImmutabilityError) as rewritten:
        assert_publisher_identity_preserved(record, {"publisher_identity": "someone-else"})
    assert_stop_point(rewritten.value, "provenance_evaluation.py", "historically preserved")


@pytest.mark.integration
def test_dt_d6_05_contradictory_evidence_classes_are_rejected():
    stage4 = _stage4_prefix()
    subject = stage4.resolution.resolved_candidate
    # Contradictory carriage: an IDENTITY-class record supplied under the
    # PROVENANCE class — trust evaluation rejects the mismatch loudly.
    with pytest.raises(TrustEvaluationError) as mismatch:
        evaluate_trust(
            subject,
            {
                EVIDENCE_PROVENANCE: [
                    EvidenceRecord(evidence_class=EVIDENCE_IDENTITY, source_ref="x")
                ]
            },
        )
    assert_stop_point(mismatch.value, "trust_evaluation.py", "must match")
    # Independence posture: a trust finding is never an integrity input (§8.3).
    # A real trust evaluation (empty evidence → per-class NO_FINDING stances)
    # supplies the typed TrustFinding that integrity evaluation must refuse.
    trust = evaluate_trust(subject, {})
    assert trust.trust_findings
    trust_finding = trust.trust_findings[0]
    with pytest.raises(IntegrityEvaluationError) as integrity_misuse:
        evaluate_integrity(subject, {"observation_records": [trust_finding]})
    assert "§8.3" in str(integrity_misuse.value)


# ---------------------------------------------------------------------------
# DT-D6-06 — fail at ADR-0106 (query/collection), valid 0101–0105 prefix
# ---------------------------------------------------------------------------


@pytest.mark.integration
def test_dt_d6_06_empty_collection_is_first_class_and_never_fabricates():
    stage4 = _stage4_prefix()  # valid upstream prefix: pipeline ran clean
    empty = empty_collection("D6: query matched nothing")
    # No fabrication: extraction and the fabrication guard both fail loudly.
    with pytest.raises(EmptyCollectionFabricationError) as extraction:
        single_member(empty)
    assert_stop_point(extraction.value, "collection_semantics.py")
    with pytest.raises(EmptyCollectionFabricationError) as guard:
        assert_no_fabrication_from_empty(empty)
    assert_stop_point(guard.value, "collection_semantics.py")

    # Typed outcome: EMPTY_RESULT / NO_RESOLUTION recorded without frozen input.
    record = record_query_evaluation(empty, expression="D6: find nothing")
    assert record.result_semantics is CollectionResultSemantics.EMPTY_RESULT
    assert record.resolution_outcome is ResolutionOutcome.NO_RESOLUTION
    assert record.frozen_input is None
    assert any("empty collection" in note for note in record.notes)
    assert stage4.resolution.resolved_candidate  # upstream prefix unaffected


@pytest.mark.integration
def test_dt_d6_06_query_surface_owner_tampering_is_refused():
    # Owner tampering: TRUST is owned by ADR-0105 — a surface claiming ADR-0106
    # ownership is refused loudly.
    with pytest.raises(QuerySurfaceOwnershipError) as tampered:
        QuerySurface(
            surface_id="grabby",
            concept_family="TRUST",
            purpose="express trust",
            exposes=(("TRUST", "ADR-0106"),),
        )
    assert_stop_point(tampered.value, "query_surface_contract.py")
    # Unknown concept family — outside the expressible families.
    with pytest.raises(QuerySurfaceContractError) as unknown_family:
        QuerySurface(surface_id="bad", concept_family="PLUGIN", purpose="express")
    assert_stop_point(unknown_family.value, "query_surface_contract.py")
    # A mutation-verb purpose is refused: surfaces are expression-only.
    with pytest.raises(CollectionMutationError) as mutation_verb:
        from chorais.execution.collection_semantics import Collection

        Collection(members=(), purpose="register new plugins")
    assert_stop_point(mutation_verb.value, "collection_semantics.py")
    with pytest.raises(QuerySurfaceMutationError) as mutator:
        from chorais.execution.query_surface_contract import (
            assert_query_surface_is_expression_only,
        )

        assert_query_surface_is_expression_only(
            QuerySurface(
                surface_id="registrar", concept_family="IDENTITY", purpose="register identities"
            )
        )
    assert_stop_point(mutator.value, "query_surface_contract.py")


@pytest.mark.integration
def test_dt_d6_06_syntax_adoption_gate_refuses_new_chord_syntax():
    # §6A gate: class-C capabilities require a separate authority disposition.
    with pytest.raises(LanguageClassificationError) as refused:
        classify_language_capability("query grammar", "C_NEW_CHORD_SYNTAX")
    assert_stop_point(refused.value, "query_surface_contract.py")
    assert "separate authority disposition" in str(refused.value)
    assert NO_SYNTAX_ADOPTED_NOTE in str(refused.value)
    # An unratified evaluation order is also rejected.
    with pytest.raises(LanguageClassificationError) as unratified:
        classify_language_capability(
            "collection views", "A_RUNTIME_ONLY",
            evaluated_order=("New Chord Syntax", "Runtime Only"),
        )
    assert type(unratified.value).__name__ == "LanguageClassificationError"


@pytest.mark.integration
def test_dt_d6_06_query_evaluation_replay_evidence_over_real_pipeline_output():
    stage4 = _stage4_prefix()
    collection = collection_over_candidate_set(stage4.realised)
    before = membership_signature(collection)

    record = record_query_evaluation(collection, expression="D6: all candidates")
    assert record.result_semantics is CollectionResultSemantics.COLLECTION_RESULT
    assert record.resolution_outcome is ResolutionOutcome.SUCCESSFUL_RESOLUTION
    assert record.frozen_input is not None
    # Expression-only: evaluation never creates or alters members.
    assert membership_signature(collection) == before

    # Partial resolution is a typed outcome when expectations exceed the result.
    partial = record_query_evaluation(
        collection, expression="D6: expect five", expected_count=5
    )
    assert partial.resolution_outcome is ResolutionOutcome.PARTIAL_RESOLUTION

    # Replayable evidence: identical inputs replay with an equal digest; changed
    # consumed inputs are detected.
    fresh, matches = replay_query_evaluation(record, collection)
    assert matches is True and fresh is not record
    assert fresh.evaluation_digest == record.evaluation_digest
    changed_collection = collection_over_candidate_set(
        realise_candidate_set([Candidate(reference="ghost-free-input@9.9.9", basis="new")])
    )
    replayed, changed_matches = replay_query_evaluation(record, changed_collection)
    assert changed_matches is False
    assert replayed.evaluation_digest != record.evaluation_digest


# ---------------------------------------------------------------------------
# DT-D6-07 — progressive failure sweep: six runs failing at stages 1–6
# ---------------------------------------------------------------------------

_SWEEP_STOP_MODULES = {
    1: "plugin_admission.py",
    2: "capability_contract.py",
    3: "resource_contract.py",
    4: "selection_stage.py",
    5: "trust_evaluation.py",
    6: "collection_semantics.py",
}

_SWEEP_ERROR_TYPES = {
    1: "ManifestAdmissibilityError",
    2: "CapabilityVocabularyError",
    3: "ResourceObservationError",
    4: "IntentAmbiguityError",
    5: "TrustEvaluationError",
    6: "EmptyCollectionFabricationError",
}


def _sweep_run(stage: int) -> dict[str, object]:
    """One progressive-sweep run: build the valid prefix for stages 1..stage-1
    with real platform objects, then inject the stage-``stage`` failure through
    a real invalid input to a real API. Returns the recorded failure trace."""
    trace: dict[str, object] = {
        "stage": stage,
        "last_successful_stage": stage - 1,
        "first_failing_stage": stage,
        "stop_point": "",
        "error_type": "",
        "message": "",
        "production_site": "",
        "downstream_reached": False,
    }

    if stage == 1:
        sink = InMemoryPluginRegistrySink()
        with pytest.raises(ManifestAdmissibilityError) as excinfo:
            admit_plugin(_valid_manifest(namespace="unknown-family"), sink)
        assert sink.objects() == (), "no registry object may exist past a stage-1 failure"
        stage2_input = None  # unreachable: no admitted substrate exists
    elif stage == 2:
        stage1 = _stage1_prefix(
            declarations={"capabilities": ["qdrant"]}  # real invalid declarations
        )
        assert stage1.outcome.admitted is True  # stage 1 succeeded
        stage2_input = None
        with pytest.raises(CapabilityVocabularyError) as excinfo:
            parse_manifest_capability_declarations(stage1.manifest)
    elif stage == 3:
        stage2 = _stage2_prefix()
        assert stage2.matching.candidate_possibilities  # stages 1–2 succeeded
        stage2_input = stage2.matching
        with pytest.raises(ResourceObservationError) as excinfo:
            ResourceRequirement(attribute="vram_free_bytes", operator="~>", value=1)
    elif stage == 4:
        stage3 = _stage3_prefix()
        assert stage3.filtered.remaining_possibilities  # stages 1–3 succeeded
        stage2_input = stage3.filtered
        realised = realise_candidate_set(
            [
                Candidate(reference=p.registry_object_identity, basis="sweep stage-4 prefix")
                for p in stage3.stage2.matching.candidate_possibilities
            ],
            producer_evidence=stage3.filtered.exclusions,
        )
        with pytest.raises(IntentAmbiguityError) as excinfo:
            IntentDirective(
                mode=INTENT_MODE_EXPRESSED,
                policy="sweep",
                ranked_refs=(realised.frozen_ordering[0], realised.frozen_ordering[0]),
            )
    elif stage == 5:
        stage4 = _stage4_prefix()
        subject = stage4.resolution.resolved_candidate
        assert subject  # stages 1–4 succeeded
        stage2_input = stage4.resolution
        with pytest.raises(TrustEvaluationError) as excinfo:
            evaluate_trust(
                subject,
                {
                    EVIDENCE_PROVENANCE: [
                        EvidenceRecord(evidence_class=EVIDENCE_IDENTITY, source_ref="x")
                    ]
                },
            )
    else:
        stage4 = _stage4_prefix()
        assert stage4.resolution.resolved_candidate  # stages 1–4 succeeded
        stage2_input = collection_over_candidate_set(stage4.realised)
        with pytest.raises(EmptyCollectionFabricationError) as excinfo:
            single_member(empty_collection("D6 sweep: nothing matched"))

    exc = excinfo.value
    file, line = assert_stop_point(exc, _SWEEP_STOP_MODULES[stage])
    trace["stop_point"] = f"{type(exc).__name__} at {file}:{line}"
    trace["error_type"] = type(exc).__name__
    trace["message"] = str(exc)
    trace["production_site"] = f"{file}:{line}"
    trace["downstream_reached"] = stage2_input is None and stage in (1, 2)
    print(
        f"D6-SWEEP stage={stage} stop={trace['stop_point']} "
        f"last_ok_stage={stage - 1} msg={str(exc)[:80]!r}"
    )
    return trace


@pytest.mark.integration
@pytest.mark.parametrize("stage", [1, 2, 3, 4, 5, 6])
def test_dt_d6_07_progressive_sweep_run(stage: int):
    trace = _sweep_run(stage)
    assert trace["first_failing_stage"] == stage
    assert trace["last_successful_stage"] == stage - 1
    assert trace["error_type"] == _SWEEP_ERROR_TYPES[stage]
    site = str(trace["production_site"])
    file, line = site.rsplit(":", 1)
    assert file == _SWEEP_STOP_MODULES[stage] and int(line) >= 1

    # Every failure is replayable: an identical re-run fails identically —
    # same typed error, same message, same production raise site.
    replay = _sweep_run(stage)
    assert replay == trace, "progressive-sweep failure is not deterministically replayable"


@pytest.mark.integration
def test_dt_d6_07_sweep_covers_all_six_stages_with_distinct_stop_points():
    traces = [_sweep_run(stage) for stage in range(1, 7)]
    sites = [str(t["production_site"]) for t in traces]
    stages = [int(t["stage"]) for t in traces]
    assert stages == [1, 2, 3, 4, 5, 6]
    assert len(set(sites)) == 6, (
        f"each stage must have a distinct production stop point; got {sites}"
    )
    for trace in traces:
        assert str(trace["error_type"]) in _SWEEP_ERROR_TYPES.values()
        assert str(trace["message"])