"""ECOS-HELLO — First Consumer Validation (EH-01…EH-06).

Answers the ECOS-HELLO commission question: can a completely ordinary
consumer use ECOS-CORE exactly as intended?

The consumer in this file assumes NO knowledge of ECOS-CORE implementation:
it uses only public APIs, public contracts and public data structures —
``chorais.execution.*`` for the plugin platform stages and the repository's
``chord`` CLI for scena lowering and replay. No platform module is patched,
no test-only hooks are introduced, no internal objects are used.

Stages:

  EH-01  Plugin admission        — manifest parsed, identity parsed, plugin
                                   admitted, registry entries produced
  EH-02  Capability discovery    — capability located, hydrated, matched
  EH-03  Candidate production    — match + resource participation + realisation
  EH-04  Selection & admission   — selected, resolved, admitted (replayable)
  EH-05  Scena lowering          — hello_world.scena lowered to inspectable
                                   artifacts via the chord CLI
  EH-06  Deterministic replay    — lowering + pipeline replay executed twice;
                                   output equality and digest equality

Run: .venv/bin/python -m pytest tests/ecos_hello/test_ecos_hello_consumer.py -v
"""

from __future__ import annotations

import hashlib
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

import yaml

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
    MANIFEST_CAPABILITY_DECLARATIONS_KEY,
    assert_no_implicit_capabilities,
    hydrate_capability_declarations,
    parse_manifest_capability_declarations,
    register_extensible_capability,
)
from chorais.execution.capability_matching import (
    CapabilityMatchingEngine,
    CapabilityRequirement,
)
from chorais.execution.evaluation_records import freeze_evaluation_inputs
from chorais.execution.plugin_admission import (
    InMemoryPluginRegistrySink,
    admit_plugin,
    assert_plugin_origin_preserved,
)
from chorais.execution.plugin_identity_contract import parse_plugin_identity
from chorais.execution.plugin_manifest_contract import PluginManifest
from chorais.execution.resolution_stage import resolve_candidates, verify_resolution_record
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
    GovernanceAdmissibility,
    IntentDirective,
    select_candidate,
)
from chorais.execution.trust_evaluation import (
    EVIDENCE_IDENTITY,
    admission_time_participation,
    declaration_as_evidence,
    evaluate_trust,
    participation_inputs_signature,
)

# ---------------------------------------------------------------------------
# Fixture locations and consumer helpers
# ---------------------------------------------------------------------------

FIXTURE_ROOT = Path(__file__).resolve().parent
REPO_ROOT = FIXTURE_ROOT.parent.parent
PLUGIN_DIR = FIXTURE_ROOT / "plugins" / "hello_world"
MANIFEST_YAML = PLUGIN_DIR / "plugin.yaml"
BEHAVIOUR_MODULE = PLUGIN_DIR / "hello_world.py"
SCENA_SOURCE = FIXTURE_ROOT / "scena" / "hello_world.scena"
EXPECTED_DIR = FIXTURE_ROOT / "expected"
RECORDS_DIR = FIXTURE_ROOT / "records"

PLUGIN_IDENTITY = "demo.hello_world@1.0.0"
CAPABILITY = "hello-world"
GREETER_ADDRESS = "plugins.demo.hello_world.hello-greeter@1.0.0"

# ADR-0102 §7.2: a non-core capability name enters the extensible vocabulary
# half through this public registration surface before it can be declared.
# Consumer composition step (recorded in the gap report).
register_extensible_capability(CAPABILITY)


def _chord_cli() -> str:
    """Locate the chord CLI next to the running interpreter (consumer DX)."""
    candidate = Path(sys.executable).parent / "chord"
    if candidate.exists():
        return str(candidate)
    found = shutil.which("chord")
    if found is None:
        raise RuntimeError("chord CLI not found next to the running interpreter")
    return found


def _run_chord_json(*args: str) -> dict:
    """Run the chord CLI and return its JSON artifact (consumer surface)."""
    result = subprocess.run(
        [_chord_cli(), "--output-format", "json", *args],
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True,
        check=True,
    )
    # The CLI emits a colourised ``[diag] <command>`` banner (ANSI-wrapped, so
    # it does not necessarily start with '[') ahead of the JSON payload.
    ansi = re.compile(r"\x1b\[[0-9;]*m")
    payload = "\n".join(
        line
        for line in (ansi.sub("", result.stdout).splitlines())
        if not line.startswith("[")
    )
    return json.loads(payload)


def _run_chord_text(*args: str) -> str:
    """Run the chord CLI and return its text output (replay reporting)."""
    result = subprocess.run(
        [_chord_cli(), *args],
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True,
        check=True,
    )
    return re.compile(r"\x1b\[[0-9;]*m").sub("", result.stdout)


def _load_manifest() -> PluginManifest:
    """Load the declarative plugin.yaml into the public manifest contract.

    Consumer composition step (recorded in the gap report): ECOS-CORE does
    not yet provide a manifest-from-YAML loader, so an ordinary consumer
    constructs the public PluginManifest dataclass from the parsed YAML.
    """
    document = yaml.safe_load(MANIFEST_YAML.read_text())
    return PluginManifest(
        name=document["name"],
        version=document["version"],
        namespace=document["namespace"],
        metadata=document.get("metadata", {}),
        declarations=document.get("declarations", {}),
        registrations=tuple(document.get("registrations", ())),
        distribution=document.get("distribution", {}),
    )


def _write_record(name: str, payload: dict) -> None:
    RECORDS_DIR.mkdir(exist_ok=True)
    (RECORDS_DIR / name).write_text(json.dumps(payload, indent=2, sort_keys=True, default=repr))


def _digest(payload: object) -> str:
    """SHA-256 over canonical JSON — the recorded replay digest."""
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":"), default=repr)
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


# ---------------------------------------------------------------------------
# EH-01 — Plugin admission
# ---------------------------------------------------------------------------


def test_eh01_plugin_admission():
    identity = parse_plugin_identity(PLUGIN_IDENTITY)
    assert identity.qualified() == PLUGIN_IDENTITY

    manifest = _load_manifest()
    assert manifest.name == "demo.hello_world"
    assert manifest.namespace == "plugins"

    sink = InMemoryPluginRegistrySink()
    outcome = admit_plugin(manifest, sink)

    entries = {entry.composed_address: entry for entry in sink.objects()}
    assert GREETER_ADDRESS in entries, f"composed address missing: {sorted(entries)}"
    greeter = entries[GREETER_ADDRESS]
    origin = assert_plugin_origin_preserved(greeter.metadata_extensions)
    assert origin.plugin_version == "1.0.0"

    _write_record(
        "EH-01-admission-record.json",
        {
            "stage": "EH-01",
            "manifest_source": str(MANIFEST_YAML.relative_to(REPO_ROOT)),
            "plugin_identity": identity.qualified(),
            "composed_registry_address": GREETER_ADDRESS,
            "admission_outcome": repr(outcome),
            "registry_entries": sorted(entries),
        },
    )


# ---------------------------------------------------------------------------
# EH-02 — Capability discovery
# ---------------------------------------------------------------------------


def _discovery_context() -> tuple[PluginManifest, dict, tuple]:
    """Shared admission + hydration context for EH-02 onward."""
    manifest = _load_manifest()
    sink = InMemoryPluginRegistrySink()
    admit_plugin(manifest, sink)
    hydrated = dict(hydrate_capability_declarations(manifest, {}))
    registry_objects = (
        {
            "registry_object_identity": GREETER_ADDRESS,
            "plugin_origin": PLUGIN_IDENTITY,
            CAPABILITY_METADATA_KEY: hydrated[CAPABILITY_METADATA_KEY],
        },
    )
    return manifest, hydrated, registry_objects


def _capability_discovery():
    """EH-02 stage — discovery over the admitted plugin's hydrated capability."""
    manifest, hydrated, registry_objects = _discovery_context()

    declarations = parse_manifest_capability_declarations(manifest)
    assert_no_implicit_capabilities(
        tuple(d.capability for d in declarations),
        hydrated,
    )

    requirement = CapabilityRequirement(capability=CAPABILITY, required_traits=("greeting",))
    matching = CapabilityMatchingEngine().match(requirement, registry_objects)

    assert len(matching.candidate_possibilities) == 1
    possibility = matching.candidate_possibilities[0]
    assert possibility.registry_object_identity == GREETER_ADDRESS
    assert possibility.provided_capability == CAPABILITY
    assert possibility.plugin_origin == PLUGIN_IDENTITY

    _write_record(
        "EH-02-discovery-record.json",
        {
            "stage": "EH-02",
            "capability": CAPABILITY,
            "source_plugin": PLUGIN_IDENTITY,
            "matched_registry_object": GREETER_ADDRESS,
            "matched_traits": list(possibility.traits),
            "exclusions": list(matching.exclusions),
        },
    )
    return matching


def test_eh02_capability_discovery():
    _capability_discovery()


# ---------------------------------------------------------------------------
# EH-03 — Candidate production (match + resource participation + realisation)
# ---------------------------------------------------------------------------


def _candidate_production(matching) -> tuple:
    """EH-03 composition — recorded caller-side steps (public APIs only).

    Composition step 1 (bridge B2): pair the matched possibility with an
    observed Resource into the mapping the public ResourceFilter consumes.
    Composition step 2 (bridge B3): map the surviving possibilities
    field-for-field into public Candidate objects and realise the set.
    """
    resource = Resource(
        name="greeting_capacity",
        surface_class=SurfaceClass.MEASUREMENT,
        state=ObservationState.OBSERVED,
        observation=Observation(
            value=1,
            time=1000.0,
            surface_class=SurfaceClass.MEASUREMENT,
            source=ObservationSource(kind="node-probe", node="node-a"),
        ),
    )
    requirement = ResourceRequirement(attribute="greeting_capacity", operator=">=", value=1)
    filter_result = ResourceFilter().filter(
        requirement,
        [
            {
                "candidate_identity": p.registry_object_identity,
                "resources": {"greeting_capacity": resource},
            }
            for p in matching.candidate_possibilities
        ],
    )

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
            f"matching: {len(matching.candidate_possibilities)} possibility(ies)",
            f"resource-filter: remaining {filter_result.remaining_possibilities}",
        ),
    )
    return filter_result, realised


def _candidate_production_stage():
    """EH-03 stage — match + resource participation + realisation."""
    matching = _capability_discovery()
    filter_result, realised = _candidate_production(matching)

    assert realised.lifecycle is CandidateSetLifecycle.REALISED
    assert realised.frozen_ordering == (GREETER_ADDRESS,)
    assert filter_result.exclusions == ()

    _write_record(
        "EH-03-candidate-record.json",
        {
            "stage": "EH-03",
            "resource_requirement": "greeting_capacity >= 1 (observed)",
            "remaining_possibilities": list(filter_result.remaining_possibilities),
            "candidate_set_lifecycle": realised.lifecycle,
            "frozen_ordering": list(realised.frozen_ordering),
            "producer_evidence": list(realised.producer_evidence),
        },
    )
    return realised


def test_eh03_candidate_production():
    _candidate_production_stage()


# ---------------------------------------------------------------------------
# EH-04 — Selection & admission (replayable artefacts)
# ---------------------------------------------------------------------------


def _select_resolve_admit(realised) -> dict:
    """EH-04 flow through public selection/resolution/admission APIs."""
    governance = GovernanceAdmissibility(admissible_refs=frozenset(realised.frozen_ordering))
    intent = IntentDirective(
        mode=INTENT_MODE_EXPRESSED,
        policy="prefer greeting-capable provider",
        ranked_refs=(GREETER_ADDRESS,),
    )
    selection = select_candidate(realised, governance=governance, intent=intent)
    resolution = resolve_candidates(realised, selection)
    violations = verify_resolution_record(resolution.record)
    assert violations == ()

    subject = resolution.resolved_candidate
    assert subject is not None, "resolution must yield a resolved candidate"
    manifest = _load_manifest()
    declaration_evidence = declaration_as_evidence(
        subject, manifest.metadata, source_ref=GREETER_ADDRESS
    )
    trust = evaluate_trust(subject, {EVIDENCE_IDENTITY: [declaration_evidence]})
    frozen = freeze_evaluation_inputs(trust.trust_findings)
    carrier = admission_time_participation(subject, trust.trust_findings)

    concerns = {
        concern: ConcernResult(concern=concern, passed=True, reason="ok")
        for concern in ADMISSION_CONCERN_ORDER
    }
    concerns["trust"] = ConcernResult(
        concern="trust",
        passed=True,
        reason=(
            "external trust evidence: admission-time carrier frozen inputs "
            f"{participation_inputs_signature(carrier)}"
        ),
    )
    admission = admit_candidate(resolution, concerns)
    return {
        "selection": selection,
        "resolution": resolution,
        "admission": admission,
        "frozen": frozen,
        "carrier": carrier,
    }


def test_eh04_selection_and_admission():
    realised = _candidate_production_stage()
    flow = _select_resolve_admit(realised)

    assert flow["selection"].selected_ref == GREETER_ADDRESS
    assert flow["selection"].fallback_eligible is False
    assert flow["resolution"].resolved_candidate == GREETER_ADDRESS
    assert flow["admission"].admitted is True
    assert flow["admission"].short_circuited_at is None
    assert flow["admission"].failure_class is None
    assert all(c.passed for c in flow["admission"].concern_results)

    _write_record(
        "EH-04-selection-admission-record.json",
        {
            "stage": "EH-04",
            "selected_ref": flow["selection"].selected_ref,
            "selection_layer": flow["selection"].selection_layer,
            "resolution_resolved_candidate": flow["resolution"].resolved_candidate,
            "resolution_record_verified": verify_resolution_record(flow["resolution"].record) == (),
            "admission_outcome": repr(flow["admission"]),
            "frozen_trust_digest": _digest(flow["frozen"]),
        },
    )


# ---------------------------------------------------------------------------
# EH-05 — Scena lowering (chord CLI, public command surface)
# ---------------------------------------------------------------------------


def _lowered_scena_yaml() -> str:
    """Lower hello_world.scena and render the effective-IR scena as YAML."""
    artifact = _run_chord_json("inspect", "effective-ir", str(SCENA_SOURCE))
    # The effective-IR artifact IS the lowered scena document (no 'scenas'
    # wrapper at this stage — verified against live CLI output).
    scena = artifact["artifact"]
    return yaml.safe_dump(scena, sort_keys=True, default_flow_style=False)


def _lowering_stage() -> str:
    """EH-05 stage — lower the scena and verify survival of plugin references."""
    ir_artifact = _run_chord_json("inspect", "ir", str(SCENA_SOURCE))
    ir_scena = ir_artifact["artifact"]["scenas"]["HelloWorld@1.0.0"]

    # Plugin reference and capability survive lowering (authored provenance).
    assert ir_scena["metadata"]["values"]["plugin"]["value"] == PLUGIN_IDENTITY
    assert ir_scena["metadata"]["values"]["capability"]["value"] == CAPABILITY

    # The stage invocation carries the capability through the tool surface.
    greet_stage = ir_scena["stages"]["greet__0"]
    assert greet_stage["invocations"][0]["kind"] == "tool"
    assert greet_stage["invocations"][0]["target"] == CAPABILITY
    assert greet_stage["invocations"][0]["arguments"]["mode"]["value"] == "greet"

    lowered_yaml = _lowered_scena_yaml()

    # Effective-IR preserves identity, capability and invocation. At this
    # stage metadata is flattened (no 'values' wrapper — live-artifact shape).
    effective = yaml.safe_load(lowered_yaml)
    assert effective["metadata"]["plugin"]["value"] == PLUGIN_IDENTITY
    assert effective["metadata"]["capability"]["value"] == CAPABILITY
    assert effective["stages"]["greet__0"]["invocations"][0]["target"] == CAPABILITY
    assert effective["run"] == {"name": "HelloSuite", "version": "1.0"}

    RECORDS_DIR.mkdir(exist_ok=True)
    (RECORDS_DIR / "EH-05-lowered-scena.yaml").write_text(lowered_yaml)
    _write_record(
        "EH-05-lowering-record.json",
        {
            "stage": "EH-05",
            "source": str(SCENA_SOURCE.relative_to(REPO_ROOT)),
            "lowered_digest": _digest(lowered_yaml),
            "plugin_reference_survives": True,
            "identity_preserved": PLUGIN_IDENTITY,
            "capability_preserved": CAPABILITY,
        },
    )
    return lowered_yaml


def test_eh05_scena_lowering():
    _lowering_stage()


# ---------------------------------------------------------------------------
# EH-06 — Deterministic replay (lowering twice + pipeline replay twice)
# ---------------------------------------------------------------------------


def test_eh06_deterministic_replay():
    first = _lowering_stage()
    second = _lowered_scena_yaml()

    # Lowered output equality across independent lowering runs.
    assert first == second
    digest_first, digest_second = _digest(first), _digest(second)
    assert digest_first == digest_second

    # The pinned expected lowered artifact is reproduced exactly.
    pinned = (EXPECTED_DIR / "lowered_scena.yaml").read_text()
    assert first == pinned, "lowered scena drifted from the pinned expectation"

    # Pipeline replay: chord test reports a replay hash; two runs agree and
    # match the pinned digest.
    replay_hashes = []
    for _ in range(2):
        output = _run_chord_text("test", str(SCENA_SOURCE))
        hashes = [line.split(": ")[1] for line in output.splitlines() if "replay hash:" in line]
        assert len(hashes) == 1
        replay_hashes.append(hashes[0])
    assert replay_hashes[0] == replay_hashes[1], "pipeline replay is nondeterministic"

    expected_digest = (EXPECTED_DIR / "replay_digest.txt").read_text().strip()
    assert replay_hashes[0] == expected_digest, "replay digest drifted from the pinned expectation"

    _write_record(
        "EH-06-replay-record.json",
        {
            "stage": "EH-06",
            "lowering_digests": [digest_first, digest_second],
            "lowering_digests_equal": digest_first == digest_second,
            "pipeline_replay_hashes": replay_hashes,
            "expected_replay_digest": expected_digest,
            "replay_equality": True,
        },
    )


# ---------------------------------------------------------------------------
# Single-flow end-to-end — the completion question
# ---------------------------------------------------------------------------


def test_ecos_hello_end_to_end_single_flow():
    """One consumer flow: plugin → admission → discovery → candidates →
    selection → resolution → admission → scena → lowering → replay."""
    identity = parse_plugin_identity(PLUGIN_IDENTITY)
    manifest = _load_manifest()
    sink = InMemoryPluginRegistrySink()
    admit_plugin(manifest, sink)
    hydrated = dict(hydrate_capability_declarations(manifest, {}))
    matching = CapabilityMatchingEngine().match(
        CapabilityRequirement(capability=CAPABILITY, required_traits=("greeting",)),
        (
            {
                "registry_object_identity": GREETER_ADDRESS,
                "plugin_origin": PLUGIN_IDENTITY,
                CAPABILITY_METADATA_KEY: hydrated[CAPABILITY_METADATA_KEY],
            },
        ),
    )
    _, realised = _candidate_production(matching)
    flow = _select_resolve_admit(realised)
    lowered = _lowered_scena_yaml()

    assert identity.qualified() == PLUGIN_IDENTITY
    assert flow["selection"].selected_ref == GREETER_ADDRESS
    assert flow["resolution"].resolved_candidate == GREETER_ADDRESS
    assert verify_resolution_record(flow["resolution"].record) == ()
    effective = yaml.safe_load(lowered)
    assert effective["metadata"]["plugin"]["value"] == PLUGIN_IDENTITY
    assert effective["stages"]["greet__0"]["invocations"][0]["target"] == CAPABILITY

    # The plugin behaviour module is real and importable (not executed
    # through the platform — runtime execution is out of ECOS-HELLO scope).
    import importlib.util

    spec = importlib.util.spec_from_file_location("ecos_hello_behaviour", BEHAVIOUR_MODULE)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    assert module.greet("ECOS") == "Hello, ECOS"