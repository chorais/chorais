"""ECOS-CORE CORE-D7 — G-1 Seam Validation (reduced-space semantics).

Validates the standing CORE-D7 target recorded in
END-TO-END-CONTINUITY-REPORT.md for platform gap G-1: "no runtime adapter:
matched possibilities + observed resources → Candidate population (caller
assembles B2+B3 inputs)".

The D7 direction is: assert reduced-space semantics at the seam. This suite
composes the G-1 seam (ADR-0102 MatchingResult + ADR-0103 FilterResult →
ADR-0104 Candidate population) through REAL platform code — the same
producer chain as the golden path (0101 admission → 0102 matching → 0103
filtering → 0104 realisation) — and proves:

  G1-A  the seam is information-complete: every Candidate field is derived
        field-for-field from producer outputs (no identity minting, no
        fabricated values — ADR-0100 A5 verbatim carriage);
  G1-B  reduced-space semantics: a filter elimination removes the
        possibility from the composed candidate population, with the
        exclusion reason recorded, and the frozen ordering preserves the
        reduced space;
  G1-C  full elimination realises REALISED_EMPTY (NR-5) — no synthetic
        candidate is created — and the empty space flows downstream into a
        typed no-candidate selection with fallback NOT eligible;
  G1-D  the seam is deterministic: independent compositions of the same
        producer outputs yield identical candidate sets;
  G1-E  an unknown-observation possibility is excluded with a recorded
        reason (§12.4: plausibility requires an observation) rather than
        silently carried across the seam.

No mocks, no monkeypatching, no synthetic success injection.

Run: .venv/bin/python -m pytest tests/integration/test_ecoscore_d7_g1_seam.py -v
"""

from __future__ import annotations

from chorais.execution.candidate_set_contract import (
    Candidate,
    CandidateSet,
    CandidateSetLifecycle,
    realise_candidate_set,
)
from chorais.execution.capability_contract import (
    CAPABILITY_METADATA_KEY,
    MANIFEST_CAPABILITY_DECLARATIONS_KEY,
    hydrate_capability_declarations,
)
from chorais.execution.capability_matching import (
    CapabilityMatchingEngine,
    CapabilityRequirement,
)
from chorais.execution.plugin_admission import (
    InMemoryPluginRegistrySink,
    admit_plugin,
)
from chorais.execution.plugin_manifest_contract import PluginManifest
from chorais.execution.resource_contract import (
    Observation,
    ObservationSource,
    ObservationState,
    Resource,
    ResourceFilter,
    ResourceRequirement,
    SurfaceClass,
)
from chorais.execution.selection_stage import (
    INTENT_MODE_EXPRESSED,
    SELECTION_LAYER_GOVERNANCE,
    GovernanceAdmissibility,
    IntentDirective,
    select_candidate,
)

# ---------------------------------------------------------------------------
# Producer-chain scenario (mirrors the golden path)
# ---------------------------------------------------------------------------

RUNNER = "plugins.acme.tools.acme-runner@1.2.0"
EMBEDDER = "plugins.acme.tools.acme-embedder@1.2.0"
HELPER_NODE = "plugins.helper.dev.helper-node@0.9.0"

_OBS_TIME = 1000.0
_OBS_NOW = 1100.0
_MAX_AGE = 500.0
_VRAM_FLOOR = 24 * 1024**3


def _observed_vram(value: float) -> Resource:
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


def _unknown_vram() -> Resource:
    return Resource(
        name="vram_free_bytes",
        surface_class=SurfaceClass.MEASUREMENT,
        state=ObservationState.UNKNOWN,
        observation=None,
    )


def _producer_chain() -> tuple:
    """ADR-0101 admission → ADR-0102 matching, using real platform code.

    Returns (matching, registry_objects): the ADR-0102 producer output whose
    possibilities feed the G-1 seam.
    """
    manifest_acme = PluginManifest(
        name="acme.tools",
        version="1.2.0",
        namespace="plugins",
        metadata={"publisher": "acme"},
        declarations={
            MANIFEST_CAPABILITY_DECLARATIONS_KEY: [
                {
                    "capability": "tool-invocation",
                    "description": "invoke tools in-process",
                    "traits": [
                        {"name": "local-executor", "properties": {"execution": "in-process"}}
                    ],
                },
            ],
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
        declarations={
            MANIFEST_CAPABILITY_DECLARATIONS_KEY: ["memory-persistence"],
        },
        registrations=(
            {"name": "helper-node", "category": "provider", "payload": {"engine": "helper"}},
        ),
        distribution={"distribution_id": "dist:helper-dev"},
    )

    sink = InMemoryPluginRegistrySink()
    admit_plugin(manifest_acme, sink)
    admit_plugin(manifest_helper, sink)

    hydrated_acme = dict(hydrate_capability_declarations(manifest_acme, {}))
    hydrated_helper = dict(hydrate_capability_declarations(manifest_helper, {}))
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

    requirement = CapabilityRequirement(
        capability="tool-invocation",
        required_traits=("local-executor",),
    )
    matching = CapabilityMatchingEngine().match(requirement, registry_objects)
    return matching


def _filter(
    matching,
    vram_by_identity: dict[str, Resource],
) -> object:
    """Bridge B2: pair matched possibilities with observed resources into the
    mappings the ADR-0103 ResourceFilter consumes, then filter."""
    resource_candidates = [
        {
            "candidate_identity": p.registry_object_identity,
            "resources": {"vram_free_bytes": vram_by_identity[p.registry_object_identity]},
        }
        for p in matching.candidate_possibilities
    ]
    requirement = ResourceRequirement(
        attribute="vram_free_bytes", operator=">=", value=_VRAM_FLOOR
    )
    return ResourceFilter().filter(requirement, resource_candidates)


def _compose_candidates(matching, filter_result) -> tuple[Candidate, ...]:
    """Bridge B3 — the G-1 seam composition under test.

    Field-for-field mapping from producer outputs into the Candidate
    population: reference/basis/origin/traits come verbatim from the
    ADR-0102 possibility; membership comes from the ADR-0103 reduced space.
    Nothing is invented here — this is exactly the caller assembly G-1
    records as absent as a runtime adapter.
    """
    return tuple(
        Candidate(
            reference=p.registry_object_identity,
            basis=f"provides {p.provided_capability} (trait-narrowed, resource-conformant)",
            origin=p.plugin_origin,
            traits=p.traits,
        )
        for p in matching.candidate_possibilities
        if p.registry_object_identity in filter_result.remaining_possibilities
    )


# ---------------------------------------------------------------------------
# G1-A — information completeness
# ---------------------------------------------------------------------------


def test_g1_a_seam_is_information_complete():
    """Every Candidate field is derivable from producer outputs alone; no
    identity minting or fabricated values are required at the seam."""
    matching = _producer_chain()
    filter_result = _filter(
        matching,
        {RUNNER: _observed_vram(24 * 1024**3), EMBEDDER: _observed_vram(32 * 1024**3)},
    )
    candidates = _compose_candidates(matching, filter_result)

    assert filter_result.remaining_possibilities == (RUNNER, EMBEDDER)
    assert len(candidates) == 2

    possibilities = {p.registry_object_identity: p for p in matching.candidate_possibilities}
    for candidate in candidates:
        source = possibilities[candidate.reference]
        # Verbatim carriage (ADR-0100 A5): fields map 1:1 from the producer.
        assert candidate.reference == source.registry_object_identity
        assert candidate.origin == source.plugin_origin
        assert candidate.traits == source.traits
        assert source.provided_capability in candidate.basis
        # No fabricated identity: the reference is the producer's own identity.
        assert candidate.reference in (RUNNER, EMBEDDER)


# ---------------------------------------------------------------------------
# G1-B — reduced-space semantics
# ---------------------------------------------------------------------------


def test_g1_b_filter_elimination_removes_possibility_from_population():
    """An eliminated possibility must not appear in the composed candidate
    population; the exclusion is recorded with a reason; frozen ordering
    preserves the reduced space."""
    matching = _producer_chain()
    # EMBEDDER observed below the floor — eliminated by the filter.
    filter_result = _filter(
        matching,
        {RUNNER: _observed_vram(24 * 1024**3), EMBEDDER: _observed_vram(16 * 1024**3)},
    )
    assert filter_result.remaining_possibilities == (RUNNER,)
    assert any(EMBEDDER in exclusion for exclusion in filter_result.exclusions)

    candidates = _compose_candidates(matching, filter_result)
    realised = realise_candidate_set(
        candidates,
        producer_evidence=(
            f"matching: {len(matching.candidate_possibilities)} possibilities",
            f"resource-filter: remaining {filter_result.remaining_possibilities}",
        ),
    )

    assert isinstance(realised, CandidateSet)
    assert realised.lifecycle is CandidateSetLifecycle.REALISED
    assert realised.frozen_ordering == (RUNNER,)
    assert EMBEDDER not in realised.frozen_ordering
    refs = {c.reference for c in realised.candidates}
    assert refs == {RUNNER}


def test_g1_b_ordering_preserved_through_the_seam():
    """Candidate-set ordering is the reduced space's ordering, frozen
    verbatim (§7.4) — the seam neither reorders nor scores."""
    matching = _producer_chain()
    # Both conform; matching order (RUNNER, EMBEDDER) must survive.
    filter_result = _filter(
        matching,
        {RUNNER: _observed_vram(30 * 1024**3), EMBEDDER: _observed_vram(24 * 1024**3)},
    )
    assert filter_result.remaining_possibilities == (RUNNER, EMBEDDER)
    candidates = _compose_candidates(matching, filter_result)
    realised = realise_candidate_set(candidates)
    assert realised.frozen_ordering == (RUNNER, EMBEDDER)


# ---------------------------------------------------------------------------
# G1-C — full elimination → REALISED_EMPTY, typed no-candidate downstream
# ---------------------------------------------------------------------------


def test_g1_c_full_elimination_realises_empty_no_synthetic_candidate():
    """When the filter eliminates every possibility, the seam composes an
    empty population that realises REALISED_EMPTY (NR-5) — no candidate is
    fabricated — and the empty space flows into a typed no-candidate
    selection with fallback NOT eligible."""
    matching = _producer_chain()
    filter_result = _filter(
        matching,
        {RUNNER: _observed_vram(8 * 1024**3), EMBEDDER: _observed_vram(4 * 1024**3)},
    )
    assert filter_result.remaining_possibilities == ()
    assert len(filter_result.exclusions) == 2

    candidates = _compose_candidates(matching, filter_result)
    assert candidates == ()
    realised = realise_candidate_set(
        candidates,
        producer_evidence=("resource-filter eliminated all possibilities",),
    )
    assert realised.lifecycle is CandidateSetLifecycle.REALISED_EMPTY
    assert realised.frozen_ordering == ()
    assert realised.candidates == ()

    governance = GovernanceAdmissibility(admissible_refs=frozenset())
    intent = IntentDirective(
        mode=INTENT_MODE_EXPRESSED,
        policy="prefer in-process tool execution",
        ranked_refs=(RUNNER, EMBEDDER),
    )
    selection = select_candidate(realised, governance=governance, intent=intent)
    assert selection.selected_ref is None
    assert selection.selection_layer is SELECTION_LAYER_GOVERNANCE
    assert selection.fallback_eligible is False
    assert any("REALISED_EMPTY" in evidence or "realised empty" in evidence for evidence in selection.evidence)


# ---------------------------------------------------------------------------
# G1-D — seam determinism
# ---------------------------------------------------------------------------


def test_g1_d_double_composition_is_deterministic():
    """Composing the same producer outputs twice yields identical candidate
    sets — the seam introduces no nondeterminism."""
    matching = _producer_chain()
    filter_result = _filter(
        matching,
        {RUNNER: _observed_vram(24 * 1024**3), EMBEDDER: _observed_vram(32 * 1024**3)},
    )
    first = realise_candidate_set(_compose_candidates(matching, filter_result))
    second = realise_candidate_set(_compose_candidates(matching, filter_result))
    assert first.frozen_ordering == second.frozen_ordering
    assert first.candidates == second.candidates
    assert first.lifecycle is second.lifecycle


# ---------------------------------------------------------------------------
# G1-E — unknown observation excluded with a recorded reason
# ---------------------------------------------------------------------------


def test_g1_e_unknown_observation_excluded_with_recorded_reason():
    """A possibility whose relevant resource is Unknown cannot be confirmed
    and is excluded with a recorded reason (§12.4) — it does not silently
    cross the seam into the candidate population."""
    matching = _producer_chain()
    filter_result = _filter(
        matching,
        {RUNNER: _observed_vram(24 * 1024**3), EMBEDDER: _unknown_vram()},
    )
    assert filter_result.remaining_possibilities == (RUNNER,)
    assert any(EMBEDDER in exclusion for exclusion in filter_result.exclusions)

    candidates = _compose_candidates(matching, filter_result)
    realised = realise_candidate_set(candidates)
    assert realised.frozen_ordering == (RUNNER,)