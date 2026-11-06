"""ECOS-CORE Stratum 2 — unit validation for the ADR-0102 capability/trait
architecture and the ADR-0103 resource architecture.

Covers the unit-layer acceptance criteria authored in CORE-R5 records
``CORE-D2-ADR-0102-ACCEPTANCE-CRITERIA.md`` and
``CORE-D2-ADR-0103-ACCEPTANCE-CRITERIA.md``. Dark-path behaviour lives in the
matching dark suite; golden freshness labels are asserted here pending CORE-D6
golden assembly.
"""

from __future__ import annotations

import pytest

from chorais.execution.capability_contract import (
    CAPABILITY_METADATA_KEY,
    CORE_CAPABILITY_VOCABULARY,
    RESOURCE_VOCABULARY_BOUNDARY_NOTE,
    Capability,
    CapabilityDeclaration,
    CapabilityDeclarationError,
    CapabilityDependency,
    CapabilityHydrationError,
    CapabilityProvenanceError,
    CapabilityVocabularyError,
    Trait,
    assert_no_implicit_capabilities,
    assert_not_implementation_reference,
    extensible_capability_names,
    hydrate_capability_declarations,
    parse_manifest_capability_dependencies,
    parse_manifest_capability_declarations,
    parse_registry_object_capability_dependencies,
    register_extensible_capability,
    validate_capability_name,
)
from chorais.execution.capability_matching import (
    MATCHING_STAGE_TERMINUS,
    CapabilityMatchingEngine,
    CapabilityRequirement,
    MatchingResult,
    TraitFilter,
    CandidatePossibility,
    satisfaction_from_possibilities,
)
from chorais.execution.plugin_manifest_contract import PluginManifest
from chorais.execution.resource_contract import (
    CORE_RESOURCE_CATEGORIES,
    FEDERATED_FRESHNESS_LABEL,
    LOCAL_FRESHNESS_LABEL,
    DeclaredObservedCollapseError,
    EvaluationTopology,
    FilterResult,
    FreshnessStatus,
    NonResourceCompatibilityInput,
    Observation,
    ObservationExchange,
    ObservationSource,
    ObservationState,
    Resource,
    ResourceFilter,
    ResourceFilteringBoundaryError,
    ResourceRequirement,
    ResourceStateError,
    SurfaceClass,
    assert_declared_not_observed,
    assert_federated_not_current,
    assert_identities_unchanged,
    evaluate_freshness,
    explicit_non_resource_input,
    freshness_label,
    register_resource_category,
    resource_categories,
)


def _manifest(**declarations) -> PluginManifest:
    return PluginManifest(
        name="vector-plugin",
        version="1.2.0",
        namespace="plugins",
        declarations=dict(declarations),
    )


def _hydrated_entry(**overrides) -> dict:
    manifest = _manifest(
        capabilities=[{"capability": "vector-storage", "traits": [{"name": "embedded"}]}]
    )
    metadata = hydrate_capability_declarations(manifest, {})
    entry = dict(metadata[CAPABILITY_METADATA_KEY][0])
    entry.update(overrides)
    return entry


# ---------------------------------------------------------------------------
# ADR-0102 — controlled vocabulary (§7.2), NR-1, NR-8/OQ-8
# ---------------------------------------------------------------------------


def test_core_vocabulary_names_are_admissible():
    for name in CORE_CAPABILITY_VOCABULARY:
        validate_capability_name(name)
        Capability(name=name)


def test_free_form_capability_name_rejected():
    with pytest.raises(CapabilityVocabularyError):
        validate_capability_name("my-custom-thing")


def test_implementation_named_capability_rejected_nr1():
    # AC-0102-1: an implementation name is not vocabulary and cannot be a capability.
    with pytest.raises(CapabilityVocabularyError):
        Capability(name="qdrant")
    with pytest.raises(CapabilityVocabularyError):
        CapabilityDeclaration(capability="qdrant", source="vector-plugin@1.2.0")


def test_version_qualified_capability_form_rejected():
    # NR-8/OQ-8: no capability version model — version-qualified names fail loudly.
    with pytest.raises(Exception) as excinfo:
        assert_not_implementation_reference("vector-storage@1.0")
    assert "NR-1" in str(excinfo.value) or "implementation" in str(excinfo.value)


def test_extensible_vocabulary_registration():
    assert "quantum-link" not in extensible_capability_names()
    register_extensible_capability("quantum-link")
    validate_capability_name("quantum-link")
    Capability(name="quantum-link")
    assert "quantum-link" in extensible_capability_names()
    # core set untouched (§7.2 core + extensible, no core mutation)
    assert "quantum-link" not in CORE_CAPABILITY_VOCABULARY


def test_resource_vocabulary_boundary_note_recorded():
    # BC-1 evidence: the boundary is recorded, and resources are not capability names.
    assert "ADR-0103" in RESOURCE_VOCABULARY_BOUNDARY_NOTE
    with pytest.raises(CapabilityVocabularyError):
        validate_capability_name("free_vram_bytes")


# ---------------------------------------------------------------------------
# ADR-0102 — NR-4 provenance
# ---------------------------------------------------------------------------


def test_unattributed_capability_declaration_rejected():
    with pytest.raises(CapabilityProvenanceError):
        CapabilityDeclaration(capability="vector-storage", source="")


def test_dependency_declaration_requires_source():
    with pytest.raises(CapabilityProvenanceError):
        CapabilityDependency(capability="vector-storage", source="", carrier="manifest")


# ---------------------------------------------------------------------------
# ADR-0102 — manifest declaration surface + hydration (§7.3, §8, §13, NR-7)
# ---------------------------------------------------------------------------


def test_manifest_capability_declarations_parse_and_hydrate():
    manifest = _manifest(
        capabilities=[
            {"capability": "vector-storage", "description": "stores vectors", "traits": []},
            "text-embedding",
        ]
    )
    parsed = parse_manifest_capability_declarations(manifest)
    assert [d.capability for d in parsed] == ["vector-storage", "text-embedding"]
    # NR-4: every declaration attributable to the plugin identity
    assert all(d.source == "vector-plugin@1.2.0" for d in parsed)

    metadata = hydrate_capability_declarations(manifest, {})
    hydrated = metadata[CAPABILITY_METADATA_KEY]
    assert len(hydrated) == 2
    assert hydrated[0]["capability"] == "vector-storage"
    assert hydrated[0]["source"] == "vector-plugin@1.2.0"
    # declaration chain traceable: plugin → manifest → declaration → hydration → metadata
    assert hydrated[1]["capability"] == "text-embedding"


def test_manifest_with_trait_declared_hydrates_traits_verbatim():
    manifest = _manifest(
        capabilities=[
            {
                "capability": "vector-storage",
                "traits": [{"name": "embedded", "properties": {"engine_class": "local"}}],
            }
        ]
    )
    metadata = hydrate_capability_declarations(manifest, {})
    entry = metadata[CAPABILITY_METADATA_KEY][0]
    # NR-2: trait carried as description; capability identity preserved verbatim
    assert entry["capability"] == "vector-storage"
    assert entry["declared_traits"] == [
        {"name": "embedded", "properties": {"engine_class": "local"}}
    ]


def test_hydration_preserves_identity_and_creates_no_implicit_capabilities():
    declared = ("vector-storage", "text-embedding")
    metadata = {CAPABILITY_METADATA_KEY: (_hydrated_entry(),)}
    # AC-0102-5: hydrated set equals declared set — passes
    assert_no_implicit_capabilities(declared, metadata)
    # an injected capability that was never declared fails NR-7
    injected = dict(metadata)
    injected[CAPABILITY_METADATA_KEY] = metadata[CAPABILITY_METADATA_KEY] + (
        {"capability": "memory-persistence", "source": "somewhere", "declared_traits": []},
    )
    with pytest.raises(CapabilityHydrationError) as excinfo:
        assert_no_implicit_capabilities(declared, injected)
    assert "NR-7" in str(excinfo.value)


def test_manifest_without_capability_declarations_parses_empty():
    parsed = parse_manifest_capability_declarations(_manifest())
    assert parsed == ()
    metadata = hydrate_capability_declarations(_manifest(), {})
    assert metadata[CAPABILITY_METADATA_KEY] == ()


# ---------------------------------------------------------------------------
# ADR-0102 — dependency declarations (§10, NR-5, OQ-7 both-carrier posture)
# ---------------------------------------------------------------------------


def test_manifest_carrier_dependencies_recorded_distinctly():
    manifest = _manifest(requires=["vector-storage", "text-embedding"])
    deps = parse_manifest_capability_dependencies(manifest)
    assert [d.capability for d in deps] == ["vector-storage", "text-embedding"]
    assert all(d.carrier == "manifest" for d in deps)
    assert all(d.source == "vector-plugin@1.2.0" for d in deps)


def test_registry_object_carrier_dependencies_recorded_distinctly():
    deps = parse_registry_object_capability_dependencies(
        {"requires_capabilities": ["vector-storage"]},
        source="scena-runtime@3.0.0",
    )
    assert len(deps) == 1
    assert deps[0].carrier == "registry-object"
    assert deps[0].source == "scena-runtime@3.0.0"


def test_implementation_named_dependency_rejected():
    manifest = _manifest(requires=["qdrant"])
    with pytest.raises(CapabilityVocabularyError):
        parse_manifest_capability_dependencies(manifest)


def test_version_qualified_dependency_rejected():
    manifest = _manifest(requires=["vector-storage@1.0"])
    with pytest.raises(Exception) as excinfo:
        parse_manifest_capability_dependencies(manifest)
    assert "implementation" in str(excinfo.value) or "NR-1" in str(excinfo.value)


# ---------------------------------------------------------------------------
# ADR-0102 — matching engine (§11, NR-6, NR-5, §11.4 trait filtering)
# ---------------------------------------------------------------------------


def _provider(identity: str, capability: str, traits: tuple = ()) -> dict:
    entry: dict = {
        "registry_object_identity": identity,
        "plugin_origin": "vector-plugin@1.2.0",
        CAPABILITY_METADATA_KEY: (
            {"capability": capability, "source": "vector-plugin@1.2.0", "declared_traits": []},
        ),
    }
    if traits:
        entry[CAPABILITY_METADATA_KEY] = (
            {
                "capability": capability,
                "source": "vector-plugin@1.2.0",
                "declared_traits": [{"name": t, "properties": {}} for t in traits],
            },
        )
    return entry


def test_matching_returns_candidate_possibilities_only():
    engine = CapabilityMatchingEngine()
    objects = [
        _provider("registry.vector-a@1.2.0", "vector-storage"),
        _provider("registry.memory-a@2.0.0", "memory-persistence"),
    ]
    result = engine.match(CapabilityRequirement(capability="vector-storage"), objects)
    # AC-0102-7: possibilities only; input order preserved; no selection fields
    assert isinstance(result, MatchingResult)
    assert [p.registry_object_identity for p in result.candidate_possibilities] == [
        "registry.vector-a@1.2.0"
    ]
    assert result.stage_terminus == MATCHING_STAGE_TERMINUS == "candidate-production"
    payload = result.__dict__
    assert not {"selected", "resolution", "admission", "schedule", "scores"} & set(payload)
    # inputs unmutated
    assert objects[0][CAPABILITY_METADATA_KEY][0]["capability"] == "vector-storage"


def test_matching_engine_stage_boundary_holds():
    engine = CapabilityMatchingEngine()
    engine.assert_stage_boundary()
    api = [name for name in dir(engine) if not name.startswith("_")]
    assert not {"select", "resolve", "admit", "execute", "schedule", "score", "rank"} & set(api)


def test_multi_implementation_satisfaction_nr5():
    engine = CapabilityMatchingEngine()
    objects = [
        _provider("registry.qdrant-obj@1.0.0", "vector-storage"),
        _provider("registry.pgvector-obj@1.0.0", "vector-storage"),
        _provider("registry.memory@1.0.0", "memory-persistence"),
    ]
    result = engine.match(CapabilityRequirement(capability="vector-storage"), objects)
    # §10.3: a dependency is satisfied by one or more candidates providing it
    assert len(result.candidate_possibilities) == 2
    assert satisfaction_from_possibilities(
        CapabilityRequirement(capability="vector-storage"), result.candidate_possibilities
    )
    assert satisfaction_from_possibilities(
        CapabilityRequirement(capability="vector-storage"), ()
    ) is False


def test_trait_filter_narrows_without_scoring_or_reordering():
    engine = CapabilityMatchingEngine()
    objects = [
        _provider("registry.a@1.0.0", "vector-storage", traits=("local-engine",)),
        _provider("registry.b@1.0.0", "vector-storage", traits=("remote-engine",)),
        _provider("registry.c@1.0.0", "vector-storage", traits=("local-engine",)),
    ]
    result = engine.match(
        CapabilityRequirement(
            capability="vector-storage",
            trait_filters=(TraitFilter(property_tests={}),),
        ),
        objects,
    )
    assert [p.registry_object_identity for p in result.candidate_possibilities] == [
        "registry.a@1.0.0",
        "registry.b@1.0.0",
        "registry.c@1.0.0",
    ]
    # narrowing by property tests — reuse full match with required trait name
    narrowed = engine.match(
        CapabilityRequirement(capability="vector-storage", required_traits=("local-engine",)),
        objects,
    )
    assert [p.registry_object_identity for p in narrowed.candidate_possibilities] == [
        "registry.a@1.0.0",
        "registry.c@1.0.0",
    ]
    # no scores emitted anywhere in the result
    for possibility in narrowed.candidate_possibilities:
        assert not hasattr(possibility, "score")


def test_trait_alone_cannot_satisfy_capability_nr2():
    engine = CapabilityMatchingEngine()
    objects = [
        {
            "registry_object_identity": "registry.trait-only@1.0.0",
            CAPABILITY_METADATA_KEY: (),
            "declared_traits": [{"name": "embedded", "properties": {}}],
        }
    ]
    result = engine.match(CapabilityRequirement(capability="vector-storage"), objects)
    assert result.candidate_possibilities == ()
    # trait-only object excluded, with NR-2-consistent reason
    assert any("hydrated capability metadata" in e for e in result.exclusions)


def test_capability_identity_distinct_from_plugin_identity():
    capability = Capability(name="vector-storage")
    assert not hasattr(capability, "version")
    assert not hasattr(capability, "identity")
    # capability name is not a plugin identity form
    with pytest.raises(CapabilityVocabularyError):
        Capability(name="vector-plugin@1.2.0")


def test_capability_modules_carry_no_compatibility_or_identity_machinery():
    # AC-0102-11/AC-0102-12 structural checks
    import inspect

    import chorais.execution.capability_contract as contract
    import chorais.execution.capability_matching as matching

    for module in (contract, matching):
        source = inspect.getsource(module)
        assert "compatibility_matrix" not in source
        assert "class CapabilityIdentity" not in source  # §13.3: estate class not absorbed
        assert "def select" not in source
        assert "def resolve" not in source
        assert "def admit" not in source


# ---------------------------------------------------------------------------
# ADR-0103 — states, observations, freshness (§7, §10)
# ---------------------------------------------------------------------------


_SOURCE = ObservationSource(kind="node-probe", node="node-a")


def test_observed_resource_requires_observation():
    with pytest.raises(ResourceStateError) as excinfo:
        Resource(
            name="vram_free_bytes",
            surface_class=SurfaceClass.MEASUREMENT,
            state=ObservationState.OBSERVED,
        )
    assert "NR-2" in str(excinfo.value)


def test_three_states_distinct_and_correctly_formed():
    observed = Resource(
        name="vram_free_bytes",
        surface_class=SurfaceClass.MEASUREMENT,
        state=ObservationState.OBSERVED,
        observation=Observation(
            value=25769803776, time=1000.0, surface_class=SurfaceClass.MEASUREMENT, source=_SOURCE
        ),
    )
    unknown = Resource(
        name="vram_free_bytes", surface_class=SurfaceClass.MEASUREMENT, state=ObservationState.UNKNOWN
    )
    unavailable = Resource(
        name="node-a-reachable",
        surface_class=SurfaceClass.AVAILABILITY,
        state=ObservationState.UNAVAILABLE,
        observation=Observation(
            value=False, time=1000.0, surface_class=SurfaceClass.AVAILABILITY, source=_SOURCE
        ),
    )
    # §7.3: three distinct representable states
    assert {observed.state, unknown.state, unavailable.state} == set(ObservationState)
    # observed-as-unreachable is Unavailable, not Unknown
    assert unavailable.state is ObservationState.UNAVAILABLE
    # unobserved surfaces as Unknown without a default value
    assert unknown.observation is None
    with pytest.raises(ResourceStateError):
        unknown.observed_value()
    assert observed.observed_value() == 25769803776


def test_observation_carries_source_time_value():
    observation = Observation(
        value=42, time=1000.0, surface_class=SurfaceClass.MEASUREMENT, source=_SOURCE
    )
    assert observation.source is _SOURCE
    assert observation.time == 1000.0
    assert observation.value == 42


def test_measurement_and_availability_surface_classes_distinct():
    # §7.4: classes never merged — an availability observation cannot
    # underwrite a measurement resource.
    availability_observation = Observation(
        value=True, time=1000.0, surface_class=SurfaceClass.AVAILABILITY, source=_SOURCE
    )
    with pytest.raises(ResourceStateError):
        Resource(
            name="vram_free_bytes",
            surface_class=SurfaceClass.MEASUREMENT,
            state=ObservationState.OBSERVED,
            observation=availability_observation,
        )
    measurement = Observation(
        value=1.5, time=1000.0, surface_class=SurfaceClass.MEASUREMENT, source=_SOURCE
    )
    with pytest.raises(ResourceStateError):
        Resource(
            name="node-a-reachable",
            surface_class=SurfaceClass.AVAILABILITY,
            state=ObservationState.UNAVAILABLE,
            observation=measurement,
        )


def test_freshness_tracked_and_stale_remains_retrievable():
    resource = Resource(
        name="vram_free_bytes",
        surface_class=SurfaceClass.MEASUREMENT,
        state=ObservationState.OBSERVED,
        observation=Observation(
            value=100.0, time=1000.0, surface_class=SurfaceClass.MEASUREMENT, source=_SOURCE
        ),
    )
    # NR-4: caller-supplied now; determinism posture
    assert evaluate_freshness(resource, now=1100.0, max_age_seconds=500.0) is FreshnessStatus.CURRENT
    assert evaluate_freshness(resource, now=2000.0, max_age_seconds=500.0) is FreshnessStatus.STALE
    # §10.3: staleness recorded, not invalidity — stale value remains retrievable
    assert resource.observed_value() == 100.0
    no_observation = Resource(
        name="free_memory", surface_class=SurfaceClass.MEASUREMENT, state=ObservationState.UNKNOWN
    )
    assert (
        evaluate_freshness(no_observation, now=2000.0, max_age_seconds=500.0)
        is FreshnessStatus.NO_OBSERVATION
    )


def test_evaluation_topology_freshness_labels():
    resource = Resource(
        name="vram_free_bytes",
        surface_class=SurfaceClass.MEASUREMENT,
        state=ObservationState.OBSERVED,
        observation=Observation(
            value=1.0, time=1000.0, surface_class=SurfaceClass.MEASUREMENT, source=_SOURCE
        ),
    )
    # §11.5 golden posture: labels per evaluation path
    assert freshness_label(resource, EvaluationTopology.LOCAL_JIT) == LOCAL_FRESHNESS_LABEL
    assert freshness_label(resource, EvaluationTopology.FEDERATED) == FEDERATED_FRESHNESS_LABEL
    assert "just-in-time" in LOCAL_FRESHNESS_LABEL
    assert "most recently known state" in FEDERATED_FRESHNESS_LABEL


def test_federation_records_conflicting_observations():
    exchange = ObservationExchange(visibility="federation")
    exchange.record(
        "vram_free_bytes",
        Observation(value=24, time=1000.0, surface_class=SurfaceClass.MEASUREMENT, source=_SOURCE),
    )
    exchange.record(
        "vram_free_bytes",
        Observation(
            value=16,
            time=1001.0,
            surface_class=SurfaceClass.MEASUREMENT,
            source=ObservationSource(kind="node-probe", node="node-b"),
        ),
    )
    # §11.3/NR-5: both observations retained; conflicts surfaced, never resolved
    recorded = exchange.observations("vram_free_bytes")
    assert len(recorded) == 2
    assert exchange.conflicting_values("vram_free_bytes") is True


# ---------------------------------------------------------------------------
# ADR-0103 — resource filtering (§12, NR-6)
# ---------------------------------------------------------------------------


def _candidate(identity: str, resources: dict) -> dict:
    return {"candidate_identity": identity, "resources": resources}


def _vram_resource(value: float) -> Resource:
    return Resource(
        name="vram_free_bytes",
        surface_class=SurfaceClass.MEASUREMENT,
        state=ObservationState.OBSERVED,
        observation=Observation(
            value=value, time=1000.0, surface_class=SurfaceClass.MEASUREMENT, source=_SOURCE
        ),
    )


def test_resource_filter_excludes_non_conforming_and_preserves_order():
    candidates = [
        _candidate("registry.node-a@1.0.0", {"vram_free_bytes": _vram_resource(25769803776)}),
        _candidate("registry.node-b@1.0.0", {"vram_free_bytes": _vram_resource(17179869184)}),
        _candidate("registry.node-c@1.0.0", {"vram_free_bytes": _vram_resource(34359738368)}),
    ]
    requirement = ResourceRequirement(attribute="vram_free_bytes", operator=">=", value=24 * 1024**3)
    result = ResourceFilter().filter(requirement, candidates)
    # §12.2: Node B (16GB) excluded, conforming candidates remain in input order
    assert result.remaining_possibilities == ("registry.node-a@1.0.0", "registry.node-c@1.0.0")
    assert len(result.exclusions) == 1
    assert "node-b" in result.exclusions[0]
    # no selection/ordering/scheduling authority in the result
    payload = result.__dict__
    assert not {"selected", "resolution", "admission", "schedule", "scores"} & set(payload)
    assert result.stage == "resource-filtering"


def test_resource_filter_excludes_unobserved_and_unavailable():
    candidates = [
        _candidate(
            "registry.unknown@1.0.0",
            {
                "node-a-reachable": Resource(
                    name="node-a-reachable",
                    surface_class=SurfaceClass.AVAILABILITY,
                    state=ObservationState.UNKNOWN,
                )
            },
        ),
        _candidate(
            "registry.unavailable@1.0.0",
            {
                "node-a-reachable": Resource(
                    name="node-a-reachable",
                    surface_class=SurfaceClass.AVAILABILITY,
                    state=ObservationState.UNAVAILABLE,
                    observation=Observation(
                        value=False,
                        time=1000.0,
                        surface_class=SurfaceClass.AVAILABILITY,
                        source=_SOURCE,
                    ),
                )
            },
        ),
    ]
    requirement = ResourceRequirement(attribute="node-a-reachable", operator="==", value=True)
    result = ResourceFilter().filter(requirement, candidates)
    # §12.4: plausibility requires an observation; both excluded with reasons
    assert result.remaining_possibilities == ()
    assert len(result.exclusions) == 2


def test_resource_filter_stage_boundary_holds():
    flt = ResourceFilter()
    flt.assert_stage_boundary()
    api = [name for name in dir(flt) if not name.startswith("_")]
    assert not {"select", "resolve", "admit", "execute", "schedule", "score", "rank"} & set(api)
    with pytest.raises(ResourceFilteringBoundaryError):
        FilterResult(
            requirement_attribute="x",
            remaining_possibilities=(),
            stage="resolution",
        )


def test_resource_filter_rejects_unattributed_non_resource_attributes():
    # §12.5: a raw unattributed number is not a Resource and is never silently filtered on
    candidates = [_candidate("registry.raw@1.0.0", {"vram_free_bytes": 25769803776})]
    requirement = ResourceRequirement(attribute="vram_free_bytes", operator=">=", value=1024)
    result = ResourceFilter().filter(requirement, candidates)
    assert result.remaining_possibilities == ()
    assert any("§12.5" in e for e in result.exclusions)


def test_explicit_non_resource_input_marker():
    marker = explicit_non_resource_input("gpu_available", True)
    assert isinstance(marker, NonResourceCompatibilityInput)
    assert marker.non_resource is True
    with pytest.raises(Exception):
        NonResourceCompatibilityInput(name="gpu_available", value=True, non_resource=False)


def test_identity_separation_guard():
    before = {"plugin_identity": "vector-plugin@1.2.0", "registry_object_identity": "r@1"}
    assert_identities_unchanged(before, dict(before))
    with pytest.raises(ResourceStateError) as excinfo:
        assert_identities_unchanged(before, {"plugin_identity": "other@9.9"})
    assert "NR-7" in str(excinfo.value)


def test_resource_category_extensibility_open_closed():
    assert "quantum-link" not in resource_categories()
    register_resource_category("quantum-link")
    assert "quantum-link" in resource_categories()
    assert CORE_RESOURCE_CATEGORIES == (
        "compute",
        "memory",
        "storage",
        "gpu",
        "reachability",
    )
    resource = Resource(
        name="qubits_free",
        surface_class=SurfaceClass.MEASUREMENT,
        state=ObservationState.UNKNOWN,
        category="quantum-link",
    )
    assert resource.state is ObservationState.UNKNOWN
    with pytest.raises(ResourceStateError):
        Resource(
            name="x",
            surface_class=SurfaceClass.MEASUREMENT,
            state=ObservationState.UNKNOWN,
            category="unregistered-category",
        )


def test_candidate_possibility_requires_identity_reference():
    with pytest.raises(Exception):
        CandidatePossibility(registry_object_identity="", provided_capability="vector-storage")