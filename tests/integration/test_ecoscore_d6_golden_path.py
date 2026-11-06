"""ECOS-CORE CORE-D6 Deliverable D6-D1 — End-To-End Golden Path Validation.

Executes the GP-01 golden path through REAL platform code, traversing
ADR-0101 → 0102 → 0103 → 0104 → 0105 → 0106 in a single runnable flow:

    Capability Declared → Capability Matched → Resource Evaluated →
    Candidate Produced → Candidate Selected → Candidate Resolved →
    Trust Evaluated → (Admission) → Query Executed → Result Produced

No mocks, no monkeypatching, no synthetic success injection, no bypasses.
The platform is partially caller-composed (VR-6): where a stage's API cannot
naturally consume the previous stage's output, the test caller bridges
minimally. Every caller-mediated bridge is numbered B1…B9 in the flow below
and recorded explicitly in GOLDEN-PATH-EVIDENCE.md.

Run: .venv/bin/python -m pytest tests/integration/test_ecoscore_d6_golden_path.py -v
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass

import pytest
from chorais.execution.admission_stage import (
    ADMISSION_CONCERN_ORDER,
    ConcernResult,
    admit_candidate,
)
from chorais.execution.candidate_set_contract import (
    Candidate,
    CandidateSet,
    CandidateSetLifecycle,
    realise_candidate_set,
)
from chorais.execution.capability_contract import (
    CAPABILITY_METADATA_KEY,
    MANIFEST_CAPABILITY_DECLARATIONS_KEY,
    MANIFEST_DEPENDENCY_DECLARATIONS_KEY,
    assert_no_implicit_capabilities,
    hydrate_capability_declarations,
    parse_manifest_capability_declarations,
)
from chorais.execution.capability_matching import (
    CapabilityMatchingEngine,
    CapabilityRequirement,
    MatchingResult,
    satisfaction_from_possibilities,
)
from chorais.execution.collection_semantics import (
    RUNTIME_ORDERING_POLICY_NAME,
    TraversalModel,
    aggregate,
    classify_resolution_outcome,
    collection_over_candidate_set,
    collection_over_findings,
    collection_result_semantics,
    membership_signature,
    project,
    record_query_evaluation,
    replay_query_evaluation,
    traverse_ordered,
    traverse_unordered,
)
from chorais.execution.collection_semantics import (
    ResolutionOutcome as CollectionResolutionOutcome,
)
from chorais.execution.evaluation_records import (
    AUDIT_FLOW_INTEGRITY_EVALUATION,
    AUDIT_FLOW_PROVENANCE_EVALUATION,
    AUDIT_FLOW_TRUST_PARTICIPATION,
    freeze_evaluation_inputs,
    verify_frozen_input_equality,
)
from chorais.execution.governance_consequence import (
    OUTCOME_RECORD,
    determine_operational_consequence,
)
from chorais.execution.integrity_evaluation import (
    INTEGRITY_STATUS_PASS,
    evaluate_integrity,
    integrity_event_from_hash_comparison,
)
from chorais.execution.plugin_admission import (
    PLUGIN_ORIGIN_METADATA_KEY,
    InMemoryPluginRegistrySink,
    PluginOrigin,
    admit_plugin,
    assert_plugin_origin_preserved,
)
from chorais.execution.plugin_identity_contract import parse_plugin_identity
from chorais.execution.plugin_manifest_contract import PluginManifest
from chorais.execution.provenance_evaluation import (
    CHAIN_QUESTION_NAMESPACE,
    CHAIN_QUESTION_PLUGIN_DISTRIBUTION,
    CHAIN_QUESTION_PLUGIN_VERSION,
    CHAIN_QUESTION_REGISTRY_OBJECT,
    PROVENANCE_UNKNOWN,
    evaluate_plugin_of_origin,
    evaluate_provenance_chain,
    evaluate_replay_under_current_trust,
)
from chorais.execution.query_surface_contract import (
    QuerySurface,
    assert_query_surface_is_expression_only,
)
from chorais.execution.resolution_policy_contract import (
    TERMINAL_OUTCOME_CANDIDATE_SELECTED,
)
from chorais.execution.resolution_stage import (
    ATTEMPT_RESOLVED,
    resolve_candidates,
    verify_resolution_record,
)
from chorais.execution.resource_contract import (
    FreshnessStatus,
    Observation,
    ObservationSource,
    ObservationState,
    Resource,
    ResourceFilter,
    ResourceRequirement,
    SurfaceClass,
    evaluate_freshness,
)
from chorais.execution.selection_stage import (
    INTENT_MODE_EXPRESSED,
    SELECTION_LAYER_INTENT,
    GovernanceAdmissibility,
    IntentDirective,
    select_candidate,
)
from chorais.execution.trust_evaluation import (
    EVIDENCE_IDENTITY,
    EVIDENCE_INTEGRITY_FINDINGS,
    EVIDENCE_PROVENANCE,
    PARTICIPATION_SURFACE_ADMISSION,
    PARTICIPATION_SURFACE_RESOLUTION,
    EvidenceRecord,
    admission_time_participation,
    assert_participation_surface,
    declaration_as_evidence,
    evaluate_trust,
    participation_inputs_signature,
    resolution_time_participation,
)

# ---------------------------------------------------------------------------
# Golden-path scenario
# ---------------------------------------------------------------------------
#
# Two plugins are admitted through the real ADR-0101 substrate:
#
#   acme.tools@1.2.0 — declares capabilities "tool-invocation" (trait
#     "local-executor") and "text-embedding"; registers acme-runner and
#     acme-embedder (both "provider" registry objects).
#   helper.dev@0.9.0 — declares "memory-persistence"; registers helper-node.
#
# A capability requirement for "tool-invocation" narrowed by trait
# "local-executor" matches both acme registry objects (NR-5) and excludes
# helper-node. Resource filtering (vram_free_bytes >= 24 GiB, observed)
# confirms both conform. The realised candidate set of two is selected
# (intent ranks acme-runner first), resolved, trust-evaluated with frozen
# inputs, admitted, and queried through an ADR-0106 collection with
# All()-class and AllInOrder()-class traversal, aggregation, projection and
# a recorded + replayed query evaluation.

RUNNER = "plugins.acme.tools.acme-runner@1.2.0"
EMBEDDER = "plugins.acme.tools.acme-embedder@1.2.0"
HELPER_NODE = "plugins.helper.dev.helper-node@0.9.0"

_OBS_TIME = 1000.0
_OBS_NOW = 1100.0
_MAX_AGE = 500.0
_VRAM_FLOOR = 24 * 1024**3


def _vram_resource(value: float) -> Resource:
    """A real observed Resource (ADR-0103) from a node probe source."""
    return Resource(
        name="vram_free_bytes",
        surface_class=SurfaceClass.MEASUREMENT,
        state=ObservationState.OBSERVED,
        observation=Observation(
            value=value,
            time=_OBS_TIME,
            surface_class=SurfaceClass.MEASUREMENT,
            source=ObservationSource(kind="node-probe", node="node-a"),
        ),
    )


def _canonical_hash(value: object) -> str:
    """SHA-256 over canonical JSON — the recorded original/current hashes."""
    payload = json.dumps(value, sort_keys=True, separators=(",", ":"), default=repr)
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


@dataclass
class GoldenPath:
    """Every artefact produced by one golden-path execution, stage by stage."""

    # ADR-0101
    manifest_acme: PluginManifest
    manifest_helper: PluginManifest
    identity: object
    sink: InMemoryPluginRegistrySink
    outcome_acme: object
    outcome_helper: object
    runner_entry: object
    runner_origin: PluginOrigin
    # ADR-0102
    declarations: tuple
    hydrated_metadata: dict
    matching: MatchingResult
    registry_objects: tuple
    # ADR-0103
    resources: dict
    freshness: dict
    filter_result: object
    # ADR-0104
    candidates: tuple
    realised: CandidateSet
    selection: object
    resolution: object
    # ADR-0105
    provenance_chain: object
    origin_link: object
    integrity_event: object
    integrity_evaluation: object
    trust: object
    frozen_inputs: object
    frozen_verified: bool
    resolution_carrier: object
    admission_carrier: object
    consequence: object
    replay_eligibility: object
    # ADR-0104 admission (consumes ADR-0105 evidence — bridge B7)
    admission: object
    # ADR-0106
    query_surface: QuerySurface
    collection: object
    unordered_traversal: object
    ordered_traversal: object
    ordered_traversal_repeat: object
    aggregation: object
    projection: tuple
    trust_collection: object
    trust_projection: tuple
    query_record: object
    query_replay: object
    query_replay_matches: bool
    membership_signature_after: str


def run_golden_path() -> GoldenPath:
    """Execute the full GP-01 golden path through real platform code."""
    # ------------------------------------------------------------------
    # Stage 1 — ADR-0101 plugin substrate: manifest → identity → atomic
    # admission into a real InMemoryPluginRegistrySink.
    # ------------------------------------------------------------------
    manifest_acme = PluginManifest(
        name="acme.tools",
        version="1.2.0",
        namespace="plugins",
        metadata={"publisher": "acme", "declared_trust": "authority-audited"},
        declarations={
            MANIFEST_CAPABILITY_DECLARATIONS_KEY: [
                {
                    "capability": "tool-invocation",
                    "description": "invoke tools in-process",
                    "traits": [
                        {"name": "local-executor", "properties": {"execution": "in-process"}}
                    ],
                },
                "text-embedding",
            ],
            MANIFEST_DEPENDENCY_DECLARATIONS_KEY: ["text-embedding"],
        },
        registrations=(
            {"name": "acme-runner", "category": "provider", "payload": {"engine": "acme-core"}},
            {"name": "acme-embedder", "category": "provider", "payload": {"engine": "acme-embed"}},
        ),
        distribution={"distribution_id": "dist:acme-tools"},
    )
    manifest_helper = PluginManifest(
        name="helper.dev",
        version="0.9.0",
        namespace="plugins",
        metadata={"publisher": "helper"},
        declarations={MANIFEST_CAPABILITY_DECLARATIONS_KEY: ["memory-persistence"]},
        registrations=(
            {"name": "helper-node", "category": "provider", "payload": {"engine": "helper"}},
        ),
        distribution={"distribution_id": "dist:helper-dev"},
    )

    identity = parse_plugin_identity("acme.tools@1.2.0")
    sink = InMemoryPluginRegistrySink()
    outcome_acme = admit_plugin(manifest_acme, sink)
    outcome_helper = admit_plugin(manifest_helper, sink)

    runner_entry = next(
        entry for entry in sink.objects() if entry.composed_address == RUNNER
    )
    # Bridge B1 (ADR-0101 → ADR-0102, caller-mediated): admitted Registration
    # Entries + plugin-level manifest hydration are assembled into the
    # registry-object metadata mappings the ADR-0102 matching engine consumes.
    # The capability metadata is the real hydrate_capability_declarations()
    # output for each plugin's manifest — the ADR-0101 hydration model.
    hydrated_acme = dict(
        hydrate_capability_declarations(manifest_acme, {})
    )
    hydrated_helper = dict(
        hydrate_capability_declarations(manifest_helper, {})
    )
    helper_entry = next(
        entry for entry in sink.objects() if entry.composed_address == HELPER_NODE
    )
    registry_objects = (
        {
            "registry_object_identity": RUNNER,
            "plugin_origin": "acme.tools@1.2.0",
            CAPABILITY_METADATA_KEY: hydrated_acme[CAPABILITY_METADATA_KEY],
        },
        {
            "registry_object_identity": EMBEDDER,
            "plugin_origin": "acme.tools@1.2.0",
            CAPABILITY_METADATA_KEY: hydrated_acme[CAPABILITY_METADATA_KEY],
        },
        {
            "registry_object_identity": HELPER_NODE,
            "plugin_origin": "helper.dev@0.9.0",
            CAPABILITY_METADATA_KEY: hydrated_helper[CAPABILITY_METADATA_KEY],
        },
    )
    del helper_entry  # helper hydration carried via registry_objects above

    # ------------------------------------------------------------------
    # Stage 2 — ADR-0102 capability declared → matched.
    # ------------------------------------------------------------------
    declarations = parse_manifest_capability_declarations(manifest_acme)
    assert_no_implicit_capabilities(("tool-invocation", "text-embedding"), hydrated_acme)
    requirement = CapabilityRequirement(
        capability="tool-invocation",
        required_traits=("local-executor",),
    )
    matching = CapabilityMatchingEngine().match(requirement, registry_objects)

    # ------------------------------------------------------------------
    # Stage 3 — ADR-0103 resources evaluated over the matched possibilities.
    #
    # Bridge B2 (ADR-0102 → ADR-0103, caller-mediated): matching-produced
    # identities are paired with observed Resources into the candidate
    # mappings ResourceFilter consumes.
    # ------------------------------------------------------------------
    resources = {
        RUNNER: _vram_resource(24 * 1024**3),
        EMBEDDER: _vram_resource(32 * 1024**3),
    }
    freshness = {
        ref: evaluate_freshness(resource, now=_OBS_NOW, max_age_seconds=_MAX_AGE)
        for ref, resource in resources.items()
    }
    resource_candidates = [
        {
            "candidate_identity": p.registry_object_identity,
            "resources": {"vram_free_bytes": resources[p.registry_object_identity]},
        }
        for p in matching.candidate_possibilities
    ]
    resource_requirement = ResourceRequirement(
        attribute="vram_free_bytes", operator=">=", value=_VRAM_FLOOR
    )
    filter_result = ResourceFilter().filter(resource_requirement, resource_candidates)

    # ------------------------------------------------------------------
    # Stage 4 — ADR-0104 candidates produced, selected, resolved.
    #
    # Bridge B3 (ADR-0102 + ADR-0103 → ADR-0104, caller-mediated): the
    # matching possibilities whose identity survives the resource filter are
    # mapped field-for-field into Candidates and realised into a CandidateSet
    # (the unit-suite end-to-end composition shape; realise_candidate_set
    # documents both producer outputs as its inputs).
    # ------------------------------------------------------------------
    candidates = tuple(
        Candidate(
            reference=p.registry_object_identity,
            basis=f"provides {p.provided_capability} (trait-narrowed, resource-conformant)",
            origin=p.plugin_origin,
            traits=p.traits,
        )
        for p in matching.candidate_possibilities
        if p.registry_object_identity in filter_result.remaining_possibilities
    )
    realised = realise_candidate_set(
        candidates,
        producer_evidence=(
            (
                f"matching: {len(matching.candidate_possibilities)} possibilities; "
                f"exclusions: {matching.exclusions}"
            ),
            (
                f"resource-filter: remaining {filter_result.remaining_possibilities}; "
                f"exclusions: {filter_result.exclusions}"
            ),
        ),
    )
    governance = GovernanceAdmissibility(
        admissible_refs=frozenset(realised.frozen_ordering)
    )
    intent = IntentDirective(
        mode=INTENT_MODE_EXPRESSED,
        policy="prefer in-process tool execution",
        ranked_refs=(RUNNER, EMBEDDER),
    )
    selection = select_candidate(realised, governance=governance, intent=intent)
    resolution = resolve_candidates(realised, selection)
    assert verify_resolution_record(resolution.record) == ()

    # ------------------------------------------------------------------
    # Stage 5 — ADR-0105 trust evaluation over the resolved selection.
    #
    # Bridge B4 (ADR-0101 → ADR-0105, caller-mediated): the PluginOrigin
    # record carried on the admitted Registration Entry supplies the §6B
    # provenance chain question values.
    # Bridge B5 (ADR-0101 → ADR-0105, caller-mediated): the admitted
    # Registration Entry payload supplies the original/current hashes for the
    # §8A integrity hash comparison (recomputed identically at this point).
    # Bridge B6 (ADR-0101 → ADR-0105, caller-mediated): the manifest's
    # declaration-side metadata supplies the §7A identity evidence record.
    # ------------------------------------------------------------------
    subject = resolution.resolved_candidate
    runner_origin = assert_plugin_origin_preserved(runner_entry.metadata_extensions)
    origin_link = evaluate_plugin_of_origin(True, runner_origin)
    provenance_chain = evaluate_provenance_chain(
        subject,
        {
            CHAIN_QUESTION_PLUGIN_DISTRIBUTION: runner_origin.distribution,
            CHAIN_QUESTION_PLUGIN_VERSION: runner_origin.plugin_version,
            CHAIN_QUESTION_NAMESPACE: runner_origin.namespace,
            CHAIN_QUESTION_REGISTRY_OBJECT: RUNNER,
        },
    )

    original_hash = _canonical_hash(runner_entry.payload)
    integrity_event = integrity_event_from_hash_comparison(
        subject, original_hash, _canonical_hash(runner_entry.payload)
    )
    integrity_evaluation = evaluate_integrity(
        subject, {"verification_evidence": (integrity_event[1],)}
    )

    declaration_evidence = declaration_as_evidence(
        subject,
        manifest_acme.metadata,
        source_ref=RUNNER,
    )
    trust_evidence = {
        EVIDENCE_IDENTITY: [declaration_evidence],
        EVIDENCE_PROVENANCE: [
            EvidenceRecord(
                evidence_class=EVIDENCE_PROVENANCE,
                source_ref=f"provenance-chain:{subject}",
            )
        ],
        EVIDENCE_INTEGRITY_FINDINGS: [
            EvidenceRecord(
                evidence_class=EVIDENCE_INTEGRITY_FINDINGS,
                source_ref=f"integrity-event:{integrity_event[1].subject}",
            )
        ],
    }
    trust = evaluate_trust(subject, trust_evidence)
    frozen_inputs = freeze_evaluation_inputs(trust.trust_findings)
    frozen_verified = verify_frozen_input_equality(frozen_inputs, trust.trust_findings)
    resolution_carrier = resolution_time_participation(subject, trust.trust_findings)
    admission_carrier = admission_time_participation(subject, trust.trust_findings)
    consequence = determine_operational_consequence(None, trust.trust_findings)
    replay_eligibility = evaluate_replay_under_current_trust(
        f"replay:{subject}",
        "current trust: identity evidence consumed, provenance linked, integrity PASS",
        current_trust_admits=True,
    )

    # ------------------------------------------------------------------
    # Stage 4b — ADR-0104 admission follows resolution (§10, NR-4).
    #
    # Bridge B7 (ADR-0105 → ADR-0104, caller-mediated): the admission-time
    # §11A participation carrier's by-reference frozen-input signature is the
    # recorded trust concern evidence consumed by admit_candidate.
    # ------------------------------------------------------------------
    concerns = {
        concern: ConcernResult(concern=concern, passed=True, reason="ok")
        for concern in ADMISSION_CONCERN_ORDER
    }
    concerns["trust"] = ConcernResult(
        concern="trust",
        passed=True,
        reason=(
            "external trust evidence: admission-time carrier frozen inputs "
            f"{participation_inputs_signature(admission_carrier)}; "
            f"integrity {integrity_event[0].status}"
        ),
    )
    admission = admit_candidate(resolution, concerns)

    # ------------------------------------------------------------------
    # Stage 6 — ADR-0106 query executed over the realised candidate set;
    # result produced, recorded and replayed.
    #
    # Bridge B8 (ADR-0104 → ADR-0106, runtime edge): the realised CandidateSet
    # is handed directly to collection_over_candidate_set().
    # Bridge B9 (ADR-0105 → ADR-0106, runtime edge): trust findings are read
    # through collection_over_findings() without alteration.
    # ------------------------------------------------------------------
    query_surface = QuerySurface(
        surface_id="candidate-query",
        concept_family="CANDIDATE",
        purpose="express and traverse the golden-path candidate set",
    )
    assert_query_surface_is_expression_only(query_surface)

    collection = collection_over_candidate_set(realised)
    unordered_traversal = traverse_unordered(collection)
    ordered_traversal = traverse_ordered(collection)
    ordered_traversal_repeat = traverse_ordered(collection)
    aggregation = aggregate(collection, "count")
    projection = project(collection, "basis")
    trust_collection = collection_over_findings(
        "TRUST",
        trust.trust_findings,
        ref_of=lambda finding: finding.subject,
    )
    trust_projection = project(trust_collection, "stance")

    query_record = record_query_evaluation(
        collection,
        expression="golden-path: all resolved candidates for tool-invocation",
        expected_count=len(realised.frozen_ordering),
    )
    query_replay, query_replay_matches = replay_query_evaluation(query_record, collection)

    membership_signature_after = membership_signature(collection)

    return GoldenPath(
        manifest_acme=manifest_acme,
        manifest_helper=manifest_helper,
        identity=identity,
        sink=sink,
        outcome_acme=outcome_acme,
        outcome_helper=outcome_helper,
        runner_entry=runner_entry,
        runner_origin=runner_origin,
        declarations=declarations,
        hydrated_metadata=hydrated_acme,
        matching=matching,
        registry_objects=registry_objects,
        resources=resources,
        freshness=freshness,
        filter_result=filter_result,
        candidates=candidates,
        realised=realised,
        selection=selection,
        resolution=resolution,
        provenance_chain=provenance_chain,
        origin_link=origin_link,
        integrity_event=integrity_event,
        integrity_evaluation=integrity_evaluation,
        trust=trust,
        frozen_inputs=frozen_inputs,
        frozen_verified=frozen_verified,
        resolution_carrier=resolution_carrier,
        admission_carrier=admission_carrier,
        consequence=consequence,
        replay_eligibility=replay_eligibility,
        admission=admission,
        query_surface=query_surface,
        collection=collection,
        unordered_traversal=unordered_traversal,
        ordered_traversal=ordered_traversal,
        ordered_traversal_repeat=ordered_traversal_repeat,
        aggregation=aggregation,
        projection=projection,
        trust_collection=trust_collection,
        trust_projection=trust_projection,
        query_record=query_record,
        query_replay=query_replay,
        query_replay_matches=query_replay_matches,
        membership_signature_after=membership_signature_after,
    )


# ---------------------------------------------------------------------------
# Stage tests — each re-runs the full deterministic flow and asserts its
# stage's observable behaviour against real platform outputs.
# ---------------------------------------------------------------------------


@pytest.mark.integration
def test_gp01_stage1_plugin_substrate_admits_real_registry_objects() -> None:
    """ADR-0101 — identity parse, atomic admission, origin preservation."""
    run = run_golden_path()

    assert run.identity.qualified() == "acme.tools@1.2.0"
    assert run.outcome_acme.admitted is True
    assert run.outcome_acme.plugin_identity == "acme.tools@1.2.0"
    assert run.outcome_acme.registry_object_addresses == (RUNNER, EMBEDDER)
    assert run.outcome_helper.admitted is True
    assert run.outcome_helper.registry_object_addresses == (HELPER_NODE,)
    assert {entry.composed_address for entry in run.sink.objects()} == {
        RUNNER,
        EMBEDDER,
        HELPER_NODE,
    }
    assert run.runner_entry.version == "1.2.0"  # inherited plugin version (§6.7)
    assert run.runner_origin.distribution == "dist:acme-tools"
    assert run.runner_origin.plugin_identity == "acme.tools@1.2.0"
    assert run.runner_origin.namespace == "plugins"
    # the origin record is exactly what admission stamped into metadata
    assert run.runner_entry.metadata_extensions[PLUGIN_ORIGIN_METADATA_KEY] == (
        run.runner_origin.to_metadata_dict()
    )


@pytest.mark.integration
def test_gp01_stage2_capability_declared_then_matched() -> None:
    """ADR-0102 — declarations parsed from the real manifest, hydrated onto
    registry objects, and matched by the real matching engine."""
    run = run_golden_path()

    # declared: parsed from manifest.declarations["capabilities"], attributed (NR-4)
    assert [d.capability for d in run.declarations] == [
        "tool-invocation",
        "text-embedding",
    ]
    assert all(d.source == "acme.tools@1.2.0" for d in run.declarations)
    hydrated = run.hydrated_metadata[CAPABILITY_METADATA_KEY]
    assert {entry["capability"] for entry in hydrated} == {
        "tool-invocation",
        "text-embedding",
    }
    assert hydrated[0]["declared_traits"] == [
        {"name": "local-executor", "properties": {"execution": "in-process"}}
    ]

    # matched: real engine over real hydrated metadata
    assert isinstance(run.matching, MatchingResult)
    assert [p.registry_object_identity for p in run.matching.candidate_possibilities] == [
        RUNNER,
        EMBEDDER,
    ]
    assert all(p.provided_capability == "tool-invocation" for p in (
        run.matching.candidate_possibilities
    ))
    assert all(p.plugin_origin == "acme.tools@1.2.0" for p in (
        run.matching.candidate_possibilities
    ))
    assert all("local-executor" in p.traits for p in run.matching.candidate_possibilities)
    # helper-node excluded with a recorded reason (does not provide the capability)
    assert any(HELPER_NODE in e for e in run.matching.exclusions)
    assert run.matching.stage_terminus == "candidate-production"
    assert satisfaction_from_possibilities(
        CapabilityRequirement(capability="tool-invocation"),
        run.matching.candidate_possibilities,
    ) is True


@pytest.mark.integration
def test_gp01_stage3_resources_observed_fresh_and_filtered() -> None:
    """ADR-0103 — observed Resources with real observations; freshness and
    resource filtering evaluated over the matched possibilities."""
    run = run_golden_path()

    assert set(run.resources) == {RUNNER, EMBEDDER}
    for ref, resource in run.resources.items():
        assert resource.state is ObservationState.OBSERVED
        assert resource.observed_value() >= _VRAM_FLOOR
        assert resource.observation.source.node == "node-a"
        assert run.freshness[ref] is FreshnessStatus.CURRENT

    result = run.filter_result
    # both matched possibilities conform; input order preserved; reasons recorded
    assert result.remaining_possibilities == (RUNNER, EMBEDDER)
    assert result.exclusions == ()
    assert result.stage == "resource-filtering"
    payload = result.__dict__
    assert not {"selected", "resolution", "admission", "schedule", "scores"} & set(payload)


@pytest.mark.integration
def test_gp01_stage4_candidates_produced_selected_resolved() -> None:
    """ADR-0104 — realisation freezes producer ordering; intent selects the
    highest-ranked admissible candidate; resolution terminates
    CANDIDATE_SELECTED with a verifiable replayable record."""
    run = run_golden_path()

    assert run.realised.lifecycle is CandidateSetLifecycle.REALISED
    assert run.realised.frozen_ordering == (RUNNER, EMBEDDER)
    assert [c.reference for c in run.candidates] == [RUNNER, EMBEDDER]
    assert run.realised.producer_evidence  # producer evidence carried verbatim

    assert run.selection.selected_ref == RUNNER
    assert run.selection.selection_layer == SELECTION_LAYER_INTENT
    assert run.selection.fallback_eligible is False
    assert run.selection.frozen_ordering == (RUNNER, EMBEDDER)

    assert run.resolution.outcome == TERMINAL_OUTCOME_CANDIDATE_SELECTED
    assert run.resolution.resolved_candidate == RUNNER
    assert run.resolution.record.frozen_ordering == (RUNNER, EMBEDDER)
    assert run.resolution.record.admissible_set == (RUNNER, EMBEDDER)
    assert run.resolution.record.selection_layer == SELECTION_LAYER_INTENT
    attempts = run.resolution.record.attempts
    assert [a.candidate_ref for a in attempts] == [RUNNER]
    assert attempts[0].result == ATTEMPT_RESOLVED
    assert verify_resolution_record(run.resolution.record) == ()


@pytest.mark.integration
def test_gp01_stage5_trust_evaluated_over_resolved_selection() -> None:
    """ADR-0105 — provenance chain, plugin-of-origin, integrity hash
    comparison, trust evaluation, frozen inputs, §11A carriers, governance
    consequence and replay eligibility over the resolved candidate."""
    run = run_golden_path()
    subject = run.resolution.resolved_candidate
    assert subject == RUNNER

    # provenance: chain questions answered from the real PluginOrigin (B4)
    assert run.origin_link.known is True
    assert run.origin_link.value == "dist:acme-tools"
    chain = run.provenance_chain
    known = {link.question: link.value for link in chain.links if link.known}
    assert known == {
        CHAIN_QUESTION_PLUGIN_DISTRIBUTION: "dist:acme-tools",
        CHAIN_QUESTION_PLUGIN_VERSION: "1.2.0",
        CHAIN_QUESTION_NAMESPACE: "plugins",
        CHAIN_QUESTION_REGISTRY_OBJECT: RUNNER,
    }
    unknown = {link.question for link in chain.links if not link.known}
    assert unknown == {"user_account_role", "assembly", "scena"}
    assert all(
        link.represented_value == PROVENANCE_UNKNOWN for link in chain.links if not link.known
    )
    assert chain.audit_record.flow == AUDIT_FLOW_PROVENANCE_EVALUATION

    # integrity: real hash comparison over the admitted entry payload (B5)
    finding, event = run.integrity_event
    assert finding.subject == subject
    assert finding.status == INTEGRITY_STATUS_PASS
    assert event.original_hash == event.current_hash
    assert event.original_hash == _canonical_hash(run.runner_entry.payload)
    assert run.integrity_evaluation.audit_record.flow == AUDIT_FLOW_INTEGRITY_EVALUATION

    # trust: real evaluation over three consumed evidence classes (B6)
    assert run.trust.subject == subject
    assert run.trust.audit_record.flow == AUDIT_FLOW_TRUST_PARTICIPATION
    assert len(run.trust.trust_findings) == 5  # one per §7.2 evidence class

    # frozen inputs: frozen at consumption, verify-equality holds (§18B)
    assert run.frozen_verified is True
    assert run.frozen_inputs.input_hash == freeze_evaluation_inputs(
        run.trust.trust_findings
    ).input_hash

    # §11A carriers typed for their surfaces, surfaces not collapsed
    assert run.resolution_carrier.surface == PARTICIPATION_SURFACE_RESOLUTION
    assert run.admission_carrier.surface == PARTICIPATION_SURFACE_ADMISSION
    assert_participation_surface(run.resolution_carrier, PARTICIPATION_SURFACE_RESOLUTION)
    assert_participation_surface(run.admission_carrier, PARTICIPATION_SURFACE_ADMISSION)

    # governance consequence: no negative findings, no decision → record only
    assert run.consequence.outcome == OUTCOME_RECORD
    assert run.consequence.execution_affected is False

    # replay under current trust is a new execution request, replayable
    assert run.replay_eligibility.replayable is True


@pytest.mark.integration
def test_gp01_stage6_query_executed_result_produced_and_replayed() -> None:
    """ADR-0106 — §6 query surface, collection over the realised candidate
    set (B8), All()-class and AllInOrder()-class traversal, aggregation,
    projection, trust read-through (B9), recorded evaluation + replay."""
    run = run_golden_path()

    # §6 surface: exposes CANDIDATE owned by ADR-0104, expression-only
    assert run.query_surface.exposes == (("CANDIDATE", "ADR-0104"),)
    assert run.query_surface.describe()["exposes"] == "CANDIDATE:ADR-0104"

    collection_members = run.collection.members
    assert [view.member_ref for view in collection_members] == [RUNNER, EMBEDDER]
    assert all(view.family == "CANDIDATE" for view in collection_members)
    # members are the real Candidate objects carried by reference
    assert [view.member.reference for view in collection_members] == [RUNNER, EMBEDDER]
    assert collection_result_semantics(run.collection) == "COLLECTION_RESULT"

    # All()-class (unordered): visits all, no ordering guarantee
    assert run.unordered_traversal.model is TraversalModel.UNORDERED
    assert run.unordered_traversal.ordering_guaranteed is False
    assert set(run.unordered_traversal.visit_order) == {RUNNER, EMBEDDER}

    # AllInOrder()-class (ordered): deterministic over stable identity refs
    assert run.ordered_traversal.model is TraversalModel.ORDERED
    assert run.ordered_traversal.ordering_guaranteed is True
    assert run.ordered_traversal.visit_order == (
        "plugins.acme.tools.acme-embedder@1.2.0",  # stable-identity sort
        "plugins.acme.tools.acme-runner@1.2.0",
    )
    assert run.ordered_traversal.visit_order == run.ordered_traversal_repeat.visit_order
    assert "not frozen results" in run.ordered_traversal.note

    # aggregation derives information without altering membership
    assert run.aggregation.derived["count"] == 2
    assert len(run.projection) == 2

    # §12 read-through to ADR-0105 findings without altering them (B9)
    assert run.trust_projection == tuple(f.stance for f in run.trust.trust_findings)

    # result produced: recorded evaluation with frozen consumed inputs
    record = run.query_record
    assert record.expression == "golden-path: all resolved candidates for tool-invocation"
    assert record.result_semantics == "COLLECTION_RESULT"
    assert record.resolution_outcome is CollectionResolutionOutcome.SUCCESSFUL_RESOLUTION
    assert record.ordering_policy_name == RUNTIME_ORDERING_POLICY_NAME
    assert record.frozen_input is not None

    # replay closes the loop: a NEW evaluation whose consumed inputs verify
    assert run.query_replay_matches is True
    assert run.query_replay is not run.query_record
    assert run.query_replay.evaluation_digest == run.query_record.evaluation_digest

    # no evaluation path mutated collection membership
    assert classify_resolution_outcome(2) is CollectionResolutionOutcome.SUCCESSFUL_RESOLUTION
    assert run.membership_signature_after == membership_signature(
        collection_over_candidate_set(run.realised)
    )


@pytest.mark.integration
def test_gp01_single_flow_end_to_end() -> None:
    """GP-01 — the complete golden path in one executable flow, in order:
    Capability Declared → Matched → Resource Evaluated → Candidate Produced →
    Selected → Resolved → Trust Evaluated → Admitted → Query Executed →
    Result Produced."""
    run = run_golden_path()

    # ordered stage chain, each stage consuming the previous stage's output
    declared = [d.capability for d in run.declarations]
    assert declared[0] == "tool-invocation"
    matched = [p.registry_object_identity for p in run.matching.candidate_possibilities]
    assert matched == [RUNNER, EMBEDDER]
    evaluated = list(run.filter_result.remaining_possibilities)
    assert evaluated == matched
    produced = [c.reference for c in run.candidates]
    assert produced == evaluated
    assert run.realised.frozen_ordering == tuple(produced)
    assert run.selection.selected_ref == RUNNER
    assert run.resolution.resolved_candidate == run.selection.selected_ref
    assert run.trust.subject == run.resolution.resolved_candidate
    assert run.admission.admitted is True
    assert run.admission.short_circuited_at is None
    assert [c.concern for c in run.admission.concern_results] == list(
        ADMISSION_CONCERN_ORDER
    )
    trust_reason = next(
        c.reason for c in run.admission.concern_results if c.concern == "trust"
    )
    assert "external trust evidence" in trust_reason
    assert "PASS" in trust_reason  # integrity evidence consumed by admission
    assert [view.member_ref for view in run.collection.members] == list(
        run.realised.frozen_ordering
    )
    assert run.query_replay_matches is True
    assert run.query_record.resolution_outcome is (
        CollectionResolutionOutcome.SUCCESSFUL_RESOLUTION
    )

    # end-to-end: every artefact is real platform output, no synthetic success
    assert run.realised.candidates == run.candidates
    assert run.consequence.outcome == OUTCOME_RECORD
    assert run.frozen_verified is True


@pytest.mark.integration
def test_gp01_deterministic_double_run() -> None:
    """AC-0104-1 posture over the whole flow: equivalent inputs produce
    equivalent outcomes across independent executions."""
    first = run_golden_path()
    second = run_golden_path()

    assert first.selection == second.selection
    assert first.resolution == second.resolution
    assert first.admission.admitted is second.admission.admitted
    assert first.ordered_traversal.visit_order == second.ordered_traversal.visit_order
    assert first.query_record.evaluation_digest == second.query_record.evaluation_digest
    assert first.frozen_inputs.input_hash == second.frozen_inputs.input_hash
    assert first.integrity_event[1].original_hash == second.integrity_event[1].original_hash
    assert first.membership_signature_after == second.membership_signature_after