"""WS6-A canonical authored-cluster dispatch conformance tests.

Commission AUTHORITY-CHORAIS-MVP-ER-01-WS6A-CLUSTER-EXECUTION-AND-PAUSE-
ADJUDICATION-01 (§12-§15). Option B: composition over existing parallel-
persona execution. The suite establishes:

* CLU-A01/A02/A03/A06 — a Chord-authored cluster executes through the
  canonical CLI, preserves cluster/member identity, applies deterministic
  ``first_non_empty`` arbitration (recorded honestly as
  ``deterministic_minimal_arbitration``, never consensus — O-R10 / pause #5),
  and is consumed downstream through the generic WS-3 binding model.
* CLU-A04 — governance-refused members never execute at the provider, land in
  ``refused_members``, and can never become the selected result; first_non_empty
  over an empty succeeded population fails loudly
  (``runtime.stage.cluster_arbitration_empty``). No authored refusal vocabulary
  exists (RC-WS5A-P-1): the accepted WS5-B E2E-B4 mirror route with the single
  authorised provider-allowlist narrowing injection is used.
* CLU-A05 — cluster ceilings are enforced BEFORE member fan-out (A-G08) via
  the accepted ``CeilingEvaluationEngine`` unchanged; the tighter-ceiling
  envelope reaches the dispatch through the ``runtime_governance_envelope``
  test seam (commission §5.1-authorised surface).
* CLU-A07 — negative authoring: unresolved and ambiguous cluster references
  fail loudly at the L1→L2 boundary (``ClusterCarriageError``, normalised to
  ``ChordIRError`` at the bridge) with no synthetic identity substitution.
* CLU-A08 — member-level EMR accepted-output journalling remains unchanged:
  member records carry the accepted identity/integrity/provenance shape and no
  collective-output record is introduced.
* A-CS02/A-CS04 — hand-built negative dispatch payloads fail loudly with the
  accepted WS6-A error codes; runtime contract strings describe only the
  bounded implemented capability.

The reserved ``__authored_cluster__`` collision guard
(``ClusterCarriageError`` on a colliding authored argument) is builder-internal
defence-in-depth: the Chord grammar cannot author an argument with that
reserved key (parse error), so no public-surface test can reach it. Recorded in
WS6A-D13; not exercised here.
"""

from __future__ import annotations

import io
import json
import re
import unittest
from contextlib import redirect_stderr, redirect_stdout
from dataclasses import replace
from pathlib import Path

from chord.bootstrap.chord_to_scena import chord_to_scena
from chord.cli import main as chord_cli_main
from chord.errors import ChordIRError
from chord.ir.effective_builder import (
    AUTHORED_PERSONA_ARGUMENT_KEY,
    AUTHORED_CLUSTER_ARGUMENT_KEY,
    ClusterCarriageError,
)
from tests.unit.test_ws5a_persona_dispatch import _Stub, _persona_context
from tests.unit.test_ws5b_p4_e2e import (
    _narrow_allowlist,
    _ws5b_p4_registry,
    run_mirror,
)
from chorais.providers.mock_provider import MockProviderAdapter
from chorais.providers.registry import ProviderRegistry
from chorais.runtime.accepted_output_journal import journals_for_execution_id
from chorais.runtime.admissibility import (
    OperatorRuntimeOverrides,
    ProviderCapabilityEnvelope,
    RuntimeAuditMetadata,
    RuntimeCeilings,
    RuntimeGovernanceEnvelope,
    ScenaRuntimeOverrides,
    WorkspaceRuntimeDefaults,
)
from chorais.runtime.executable_plan import ExecutablePlan
from chorais.runtime.governance_provider_pipe_contract import (
    RUNTIME_GOVERNANCE_SCHEMA_VERSION,
)
from chorais.runtime.persona_executor import PersonaExecutor
from chorais.runtime.runtime_classes import ExecutableStage, RuntimeState
from chorais.runtime.stage_executor import DefaultStageExecutor, StageResult

FIXTURE_DIR = Path("tests/fixtures/cluster")
FIXTURE_EXECUTION = "ws6a_cluster_execution.chord"
FIXTURE_REFUSAL = "ws6a_cluster_refusal.chord"
FIXTURE_UNRESOLVED = "ws6a_cluster_unresolved.chord"

# ---------------------------------------------------------------------------
# Shared helpers
# ---------------------------------------------------------------------------


def _read_fixture(name: str) -> str:
    return (FIXTURE_DIR / name).read_text()


def _run_cli_json(source_path: Path) -> dict:
    """Literal CLI execution (pinned bootstrap, no injection); JSON stdout."""
    stdout, stderr = io.StringIO(), io.StringIO()
    with redirect_stdout(stdout), redirect_stderr(stderr):
        rc = chord_cli_main(["run", str(source_path), "--output", "json", "--no-color"])
    assert rc == 0, f"chord run rc={rc}; stderr={stderr.getvalue()[:400]}"
    raw = stdout.getvalue()
    match = re.search(r"\{.*\}", raw, re.S)
    assert match is not None, f"no JSON object in chord run stdout: {raw[:400]}"
    return json.loads(match.group(0))


def _stage_end_metadata(result, key: str) -> list[dict]:
    """stage_end metadata dicts carrying ``key`` from a StageResult's events."""
    found: list[dict] = []
    for event in result.events:
        if event.get("event_kind") == "stage_end":
            metadata = event.get("metadata") or {}
            if key in metadata:
                found.append(metadata[key])
    return found


def _error_code(result) -> str:
    errors = result.errors or []
    first = errors[0]
    assert isinstance(first, dict), type(first)
    return str(first.get("code"))


def _error_metadata(result) -> dict:
    errors = result.errors or []
    first = errors[0]
    assert isinstance(first, dict), type(first)
    metadata = first.get("metadata") or {}
    assert isinstance(metadata, dict), type(metadata)
    return metadata


def _cluster_row(
    name: str = "DebateCluster",
    version: str = "1.0.0",
    carriage: dict | None = None,
    extra_arguments: dict | None = None,
) -> dict:
    """One cluster invocation row with (or without) the authored carriage."""
    arguments: dict = dict(extra_arguments or {})
    if carriage is not False:
        if carriage is None:
            resolved: object = {
                "name": name,
                "version": version,
                "cognition": {},
                "config": {},
            }
        elif isinstance(carriage, dict):
            resolved = dict(carriage)
        else:
            # Non-mapping carriage values pass through raw so the dispatch
            # loudness boundary can classify them (``carriage_type``).
            resolved = carriage
        arguments[AUTHORED_CLUSTER_ARGUMENT_KEY] = resolved
    return {"kind": "cluster", "target": name, "arguments": arguments}


def _persona_row(target: str, **authored_arguments) -> dict:
    """One persona member invocation row with the WS5-A authored carriage."""
    arguments = {
        AUTHORED_PERSONA_ARGUMENT_KEY: {
            "name": target,
            "version": "1.0.0",
            "cognition": {},
            "config": {},
        }
    }
    arguments.update(authored_arguments)
    return {"kind": "persona", "target": target, "arguments": arguments}


def _hand_cluster_plan(
    rows: list[dict],
    stage_id: str = "stage_cluster",
    config: dict | None = None,
) -> ExecutablePlan:
    payload = dict(config or {})
    payload["invocations"] = list(rows)
    stage = ExecutableStage(stage_id=stage_id, stage_kind="cluster", payload=payload)
    return ExecutablePlan(
        entry_stage_id=stage_id,
        stages_by_id={stage_id: stage},
        transition_graph={},
    )


def _registry(output: str = "mock-output") -> ProviderRegistry:
    registry = ProviderRegistry()
    registry.register(
        "mock-llm", MockProviderAdapter(default_output=output), identity_version="1.0"
    )
    return registry


def _stage_executor(executor: PersonaExecutor) -> DefaultStageExecutor:
    return DefaultStageExecutor(
        tool_invoker=_Stub(),
        memory_adapter=_Stub(),
        predicate_evaluator=_Stub(),
        persona_executor=executor,
    )


def _run_cluster(rows: list[dict], executor: PersonaExecutor, config: dict | None = None):
    dex = _stage_executor(executor)
    context = _persona_context({"default": "mock-llm"})
    state = RuntimeState(current_stage_id="stage_cluster")
    return dex.execute(context, _hand_cluster_plan(rows, config=config), state, "stage_cluster")


# ---------------------------------------------------------------------------
# Literal CLI route — CLU-A01/A02/A03/A06 (canonical end-to-end)
# ---------------------------------------------------------------------------


class TestWS6ACanonicalCLIConformance(unittest.TestCase):
    """Authored cluster execution through the actual canonical CLI (§14)."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.payload = _run_cli_json(FIXTURE_DIR / FIXTURE_EXECUTION)

    def _deliberate(self) -> dict:
        acc = self.payload["accumulated_outputs"]
        self.assertIn("stage_Deliberate", acc)
        return acc["stage_Deliberate"]

    def _cluster_provenance(self) -> dict:
        for event in self.payload["trace"]:
            metadata = event.get("metadata") or {}
            if (
                event.get("event_kind") == "stage_end"
                and metadata.get("stage_id") == "stage_Deliberate"
                and "cluster_provenance" in metadata
            ):
                return metadata["cluster_provenance"]
        self.fail("no cluster_provenance in stage_Deliberate stage_end event")

    def test_clu_a01_successful_cluster_execution(self) -> None:
        # CLU-A01 / A-G01/A-G04/A-G11: a multi-member authored cluster executes
        # through the canonical CLI and returns one attributable result.
        self.assertEqual(self.payload["status"], "terminated")
        self.assertEqual(self.payload.get("termination_reason"), "normal_no_transitions")
        self.assertEqual(self.payload.get("canonical_errors"), [])
        self.assertEqual(self.payload["outputs"]["result"], "mock-output")
        deliberate = self._deliberate()
        # WS6-B additive envelope enrichment: the accepted WS6-A key set is
        # preserved verbatim; the enrichment keys are additive only.
        for ws6a_key in (
            "arbitration", "cluster", "members", "output", "selected_persona",
        ):
            self.assertIn(ws6a_key, deliberate)
        for ws6b_key in ("selected", "dissent", "multiplicity"):
            self.assertIn(ws6b_key, deliberate)
        self.assertEqual(deliberate["output"], "mock-output")

    def test_clu_a02_cluster_and_member_identity_preserved(self) -> None:
        # CLU-A02 / A-G02/A-G03/A-G14: authored cluster and member identities
        # remain attributable end to end — never synthetic.
        deliberate = self._deliberate()
        self.assertEqual(deliberate["cluster"], {"name": "DebateCluster", "version": "1.0.0"})
        members = deliberate["members"]
        self.assertEqual(sorted(members), ["Analyst", "Skeptic"])
        self.assertEqual(members["Analyst"]["participant_key"], "persona:Analyst#0")
        self.assertEqual(members["Skeptic"]["participant_key"], "persona:Skeptic#1")
        self.assertEqual(members["Analyst"]["status"], "succeeded")
        self.assertEqual(members["Skeptic"]["status"], "succeeded")
        # Member provenance: each member's own authored persona identity rides
        # inside its outputs (A-G14).
        self.assertEqual(
            members["Analyst"]["outputs"]["persona"],
            {"name": "Analyst", "version": "1.0.0"},
        )
        self.assertEqual(
            members["Skeptic"]["outputs"]["persona"],
            {"name": "Skeptic", "version": "1.0.0"},
        )
        provenance = self._cluster_provenance()
        self.assertEqual(provenance["cluster"], {"name": "DebateCluster", "version": "1.0.0"})
        self.assertEqual(provenance["source"], "authored_chord_cluster")
        self.assertEqual(provenance["status"], "executed")
        self.assertEqual(provenance["selected_persona"], {"name": "Analyst", "version": "1.0.0"})
        self.assertEqual(
            provenance["member_statuses"], {"Analyst": "succeeded", "Skeptic": "succeeded"}
        )

    def test_clu_a03_deterministic_first_non_empty_arbitration(self) -> None:
        # CLU-A03 / A-G09: the accepted deterministic minimal procedure. The
        # first non-empty succeeded member in sorted participant-key order is
        # selected; the block is classified honestly as
        # deterministic_minimal_arbitration — never consensus/voting/synthesis.
        arbitration = self._deliberate()["arbitration"]
        self.assertEqual(arbitration["strategy"], "first_non_empty")
        self.assertEqual(arbitration["classification"], "deterministic_minimal_arbitration")
        self.assertEqual(
            arbitration["members_considered"],
            ["persona:Analyst#0", "persona:Skeptic#1"],
        )
        self.assertEqual(arbitration["failed_members"], [])
        self.assertEqual(arbitration["refused_members"], [])
        self.assertEqual(arbitration["selected_participant"], "persona:Analyst#0")
        self.assertEqual(arbitration["selected_output_key"], "Analyst")
        provenance = self._cluster_provenance()
        self.assertEqual(provenance["arbitration"], arbitration)

    def test_clu_a06_generic_ws3_binding_consumption(self) -> None:
        # CLU-A06 / A-G12/A-G13: the selected collective result is consumed
        # downstream through the EXISTING generic WS-3 binding model (declared
        # scena outputs over ``stages.<stage>.output`` /
        # ``stages.<stage>.selected_persona.name``) and the member population
        # is recorded through the existing ``joins.`` root. No new
        # cluster-specific binding namespace is introduced.
        deliberate = self._deliberate()
        self.assertEqual(self.payload["outputs"]["result"], deliberate["output"])
        self.assertEqual(
            self.payload["outputs"]["selected"],
            deliberate["selected_persona"]["name"],
        )
        acc = self.payload["accumulated_outputs"]
        self.assertIn("stage_ScenaOutputs", acc)
        joins = acc.get("__ws3b_join_results__") or {}
        self.assertIn("Deliberate", joins)
        join = joins["Deliberate"]
        self.assertEqual(join["join_id"], "Deliberate")
        self.assertEqual(join["plan_stage_id"], "stage_Deliberate")
        self.assertEqual(join["decision_kind"], "complete")
        self.assertEqual(join["eligible_participants"], ["Analyst", "Skeptic"])
        self.assertEqual(sorted(join["selected"]), ["Analyst", "Skeptic"])
        evidence = join["evidence"]
        self.assertEqual(evidence["join_strategy"], "all")
        self.assertEqual(
            evidence["merge_order"], ["persona:Analyst#0", "persona:Skeptic#1"]
        )
        self.assertFalse(evidence["deterministic_asserted"])
        participant_statuses = {
            p["key"]: p["terminal_status"] for p in evidence["participants"]
        }
        self.assertEqual(
            participant_statuses,
            {
                "persona:Analyst#0": "succeeded",
                "persona:Skeptic#1": "succeeded",
            },
        )

    def test_clu_a07_negative_unresolved_cluster_reference(self) -> None:
        # CLU-A07: a cluster row referencing an undeclared cluster fails the
        # run loudly at the lowering boundary; no synthetic default cluster.
        stdout, stderr = io.StringIO(), io.StringIO()
        with redirect_stdout(stdout), redirect_stderr(stderr):
            rc = chord_cli_main([
                "run", str(FIXTURE_DIR / FIXTURE_UNRESOLVED),
                "--output", "json", "--no-color",
            ])
        self.assertNotEqual(rc, 0)
        combined = stdout.getvalue() + stderr.getvalue()
        self.assertIn("does not match any authored cluster declaration", combined)


# ---------------------------------------------------------------------------
# Lowering & carriage boundary (A-G01/A-G02/A-G17; CLU-A07)
# ---------------------------------------------------------------------------


class TestWS6ALoweringAndCarriageBoundary(unittest.TestCase):
    """Authored cluster carriage and lowering evidence at the L1→L2 boundary."""

    def _lower(self, source: str, filename: str):
        return chord_to_scena(source, filename=filename)

    def test_lowering_evidence_carried_in_metadata(self) -> None:
        # A-G01/A-G02: the authored cluster survives lowering with identity
        # and static membership preserved; evidence is metadata-only.
        canonical = self._lower(_read_fixture(FIXTURE_EXECUTION), FIXTURE_EXECUTION)
        stage_evidence = None
        for stage in canonical.stages:
            if stage.name == "Deliberate":
                self.assertEqual(stage.type, "cluster")
                values = dict(stage.metadata.values) if stage.metadata else {}
                stage_evidence = values.get("cluster_lowering")
        self.assertIsNotNone(stage_evidence)
        self.assertEqual(stage_evidence["lowering_schema"], "ws6a-cluster-lowering/1")
        self.assertEqual(stage_evidence["stage_id"], "stage_Deliberate")
        self.assertEqual(
            stage_evidence["cluster"], {"name": "DebateCluster", "version": "1.0.0"}
        )
        # The metadata payload is deep-frozen (lists become tuples).
        self.assertEqual(stage_evidence["members"], ("Analyst", "Skeptic"))
        self.assertEqual(stage_evidence["member_count"], 2)
        scena_values = dict(canonical.metadata.values) if canonical.metadata else {}
        self.assertEqual(
            scena_values.get("cluster_lowering"),
            {
                "lowering_schema": "ws6a-cluster-lowering/1",
                # Deep-frozen payload: list → tuple.
                "clusters": (
                    {
                        "stage": "Deliberate",
                        "cluster": "DebateCluster@1.0.0",
                        "member_count": 2,
                    },
                ),
            },
        )

    def test_unresolved_cluster_reference_fails_at_lowering(self) -> None:
        # CLU-A07: zero matches fail loudly with the builder-level
        # ``ClusterCarriageError`` (normalised to ``ChordIRError`` at the
        # bridge boundary; the underlying carriage error is preserved).
        with self.assertRaises(ChordIRError) as caught:
            self._lower(_read_fixture(FIXTURE_UNRESOLVED), FIXTURE_UNRESOLVED)
        self.assertIn(
            "does not match any authored cluster declaration", str(caught.exception)
        )
        self.assertIsInstance(caught.exception.__cause__, ClusterCarriageError)

    def test_multi_match_cluster_reference_fails_at_lowering(self) -> None:
        # Stage invocation rows are name-only; two authored declarations of the
        # same name at different versions are an ambiguity, never silently
        # resolved to one of them.
        source = (
            'persona > cognition Analyst@1.0.0 { description: "m" }\n'
            'cluster > cognition Dup@1.0.0 { description: "d1" }\n'
            'cluster > cognition Dup@2.0.0 { description: "d2" }\n'
            "scena > S@1.0.0 {\n"
            "  stage Deliberate : cluster {\n"
            "    cluster Dup\n"
            '    persona Analyst(question: "hi")\n'
            "    goto End\n"
            "  }\n"
            "  stage End {}\n"
            "  run { chorus: Suite@1.0 }\n"
            "}\n"
            "chorus > Suite@1.0 { assemblies { main Main@1.0 } }\n"
            "assembly Main@1.0 {}\n"
            'profile chorais@1.0 { posture: "chorais@1.0.0" '
            'compatibility: { postures ["chorais@1.0.0"] } }\n'
            "chorus > PatternChorus@1.0.0 {}\n"
        )
        with self.assertRaises(ChordIRError) as caught:
            self._lower(source, "ws6a_multi_match.chord")
        self.assertIn("matches multiple authored cluster declarations", str(caught.exception))
        self.assertIn("Dup@1.0.0", str(caught.exception))
        self.assertIn("Dup@2.0.0", str(caught.exception))
        self.assertIsInstance(caught.exception.__cause__, ClusterCarriageError)

    def test_memberless_cluster_stage_rejected_at_lowering(self) -> None:
        # §7.3: a cluster stage with no persona member rows fails explicitly
        # at lowering rather than deferring to runtime dispatch.
        source = (
            'cluster > cognition DebateCluster@1.0.0 { description: "d" }\n'
            "scena > S@1.0.0 {\n"
            "  stage Deliberate : cluster {\n"
            "    cluster DebateCluster\n"
            "    goto End\n"
            "  }\n"
            "  stage End {}\n"
            "  run { chorus: Suite@1.0 }\n"
            "}\n"
            "chorus > Suite@1.0 { assemblies { main Main@1.0 } }\n"
            "assembly Main@1.0 {}\n"
            'profile chorais@1.0 { posture: "chorais@1.0.0" '
            'compatibility: { postures ["chorais@1.0.0"] } }\n'
            "chorus > PatternChorus@1.0.0 {}\n"
        )
        with self.assertRaises(ChordIRError) as caught:
            self._lower(source, "ws6a_memberless.chord")
        self.assertIn("declares no persona member invocation rows", str(caught.exception))


# ---------------------------------------------------------------------------
# Hand-built dispatch loudness (A-G07..A-G10; CLU-A05; A-CS02)
# ---------------------------------------------------------------------------


class _DispatchCountingExecutor(PersonaExecutor):
    """Counts provider-site dispatches; delegates to the real executor."""

    def __init__(self, registry: ProviderRegistry) -> None:
        super().__init__(registry)
        self.dispatch_calls = 0

    def execute(self, persona_ir, arguments, context):
        self.dispatch_calls += 1
        return super().execute(persona_ir, arguments, context)


class TestWS6AClusterDispatchLoudness(unittest.TestCase):
    """Every unsupported cluster-dispatch situation fails loudly (A-CS02)."""

    def test_unexecuted_invocation_kinds_fail_loudly(self) -> None:
        rows = [
            _cluster_row(),
            _persona_row("Analyst"),
            {"kind": "tool", "target": "SomeTool", "arguments": {}},
        ]
        result = _run_cluster(rows, PersonaExecutor(_registry()))
        self.assertEqual(result.status, "error")
        self.assertEqual(_error_code(result), "runtime.stage.invocations_unexecuted")
        self.assertEqual(_error_metadata(result)["invocation_kinds"], ["tool"])

    def test_cluster_invocation_ambiguous_zero_rows(self) -> None:
        result = _run_cluster([_persona_row("Analyst")], PersonaExecutor(_registry()))
        self.assertEqual(result.status, "error")
        self.assertEqual(
            _error_code(result), "runtime.stage.authored_cluster_invocation_ambiguous"
        )
        self.assertEqual(_error_metadata(result)["cluster_row_count"], 0)

    def test_cluster_invocation_ambiguous_two_rows(self) -> None:
        rows = [_cluster_row(), _cluster_row(), _persona_row("Analyst")]
        result = _run_cluster(rows, PersonaExecutor(_registry()))
        self.assertEqual(result.status, "error")
        self.assertEqual(
            _error_code(result), "runtime.stage.authored_cluster_invocation_ambiguous"
        )
        self.assertEqual(_error_metadata(result)["cluster_row_count"], 2)

    def test_membership_missing(self) -> None:
        result = _run_cluster([_cluster_row()], PersonaExecutor(_registry()))
        self.assertEqual(result.status, "error")
        self.assertEqual(
            _error_code(result), "runtime.stage.authored_cluster_membership_missing"
        )

    def test_authored_cluster_missing(self) -> None:
        rows = [_cluster_row(carriage=False), _persona_row("Analyst")]
        result = _run_cluster(rows, PersonaExecutor(_registry()))
        self.assertEqual(result.status, "error")
        self.assertEqual(_error_code(result), "runtime.stage.authored_cluster_missing")
        self.assertEqual(
            _error_metadata(result)["carriage_key"], "__authored_cluster__"
        )

    def test_authored_cluster_invalid_non_mapping_carriage(self) -> None:
        rows = [_cluster_row(carriage="not-a-map"), _persona_row("Analyst")]
        result = _run_cluster(rows, PersonaExecutor(_registry()))
        self.assertEqual(result.status, "error")
        self.assertEqual(_error_code(result), "runtime.stage.authored_cluster_invalid")
        self.assertEqual(_error_metadata(result)["carriage_type"], "str")

    def test_authored_cluster_invalid_missing_version(self) -> None:
        rows = [
            _cluster_row(carriage={"name": "DebateCluster"}),
            _persona_row("Analyst"),
        ]
        result = _run_cluster(rows, PersonaExecutor(_registry()))
        self.assertEqual(result.status, "error")
        self.assertEqual(_error_code(result), "runtime.stage.authored_cluster_invalid")

    def test_carriage_invalid_cognition(self) -> None:
        rows = [
            _cluster_row(
                carriage={
                    "name": "DebateCluster",
                    "version": "1.0.0",
                    "cognition": "not-a-map",
                    "config": {},
                }
            ),
            _persona_row("Analyst"),
        ]
        result = _run_cluster(rows, PersonaExecutor(_registry()))
        self.assertEqual(result.status, "error")
        self.assertEqual(
            _error_code(result), "runtime.stage.authored_cluster_carriage_invalid"
        )
        self.assertEqual(_error_metadata(result)["cognition_type"], "str")

    def test_happy_path_hand_built_dispatch(self) -> None:
        # A-G04/A-G05/A-G06 (component level): the canonical cluster-stage
        # dispatch reuses the WS5-A persona pathway and the WS-4 coordinator;
        # the result shape matches the accepted contract.
        rows = [
            _cluster_row(),
            _persona_row("Analyst", question="hi"),
            _persona_row("Skeptic", question="hi"),
        ]
        result = _run_cluster(rows, PersonaExecutor(_registry()))
        self.assertEqual(result.status, "success")
        self.assertEqual(result.outputs["output"], "mock-output")
        self.assertEqual(
            result.outputs["cluster"], {"name": "DebateCluster", "version": "1.0.0"}
        )
        self.assertEqual(
            result.outputs["selected_persona"], {"name": "Analyst", "version": "1.0.0"}
        )
        self.assertEqual(
            sorted(result.outputs["members"]), ["Analyst", "Skeptic"]
        )
        arbitration = result.outputs["arbitration"]
        self.assertEqual(arbitration["strategy"], "first_non_empty")
        self.assertEqual(
            arbitration["classification"], "deterministic_minimal_arbitration"
        )
        self.assertEqual(
            arbitration["selected_participant"], "persona:Analyst#0"
        )
        provenances = _stage_end_metadata(result, "cluster_provenance")
        self.assertEqual(len(provenances), 1)
        self.assertEqual(provenances[0]["status"], "executed")
        self.assertEqual(provenances[0]["source"], "authored_chord_cluster")

    def test_clu_a05_cluster_ceilings_enforced_before_fanout(self) -> None:
        # CLU-A05 / A-G08: the accepted CeilingEvaluationEngine (unchanged)
        # fails the stage closed BEFORE any member dispatch when the authored
        # member population exceeds the injected cluster fan-out ceiling. The
        # tighter envelope arrives via the runtime_governance_envelope test
        # seam (commission §5.1-authorised surface); the canonical run_chord
        # construction site takes the lazy-defaults path (fanout 50).
        rows = [
            _cluster_row(),
            _persona_row("Alpha"),
            _persona_row("Beta"),
            _persona_row("Gamma"),
        ]
        envelope = RuntimeGovernanceEnvelope(
            runtime_version=RUNTIME_GOVERNANCE_SCHEMA_VERSION,
            ceilings=RuntimeCeilings(max_cluster_fanout=2),
            provider_capabilities=ProviderCapabilityEnvelope(),
            workspace_defaults=WorkspaceRuntimeDefaults(),
            scena_overrides=ScenaRuntimeOverrides(),
            operator_overrides=OperatorRuntimeOverrides(),
            audit=RuntimeAuditMetadata(),
        )
        executor = _DispatchCountingExecutor(_registry())
        dex = _stage_executor(executor)
        dex.runtime_governance_envelope = envelope
        context = _persona_context({"default": "mock-llm"})
        state = RuntimeState(current_stage_id="stage_cluster")
        result = dex.execute(
            context, _hand_cluster_plan(rows), state, "stage_cluster"
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(_error_code(result), "runtime_ceilings.cluster_fanout_exceeded")
        metadata = _error_metadata(result)
        self.assertEqual(metadata["field"], "max_cluster_fanout")
        self.assertEqual(metadata["expected"], 2)
        self.assertEqual(metadata["actual"], 3)
        self.assertEqual(metadata["cluster_member_count"], 3)
        # Mandatory conformance (§8): no prohibited member execution occurred.
        self.assertEqual(executor.dispatch_calls, 0)
        self.assertEqual(_stage_end_metadata(result, "cluster_provenance"), [])

    def test_clu_a04_component_route_arbitration_empty_when_all_refused(self) -> None:
        # CLU-A04 (component route): every member refused ⇒ first_non_empty
        # over an empty succeeded population fails loudly; refused members
        # never become a selected result. Refusal is induced through the
        # accepted WS5-A provider-resolution boundary (no usable provider
        # binding ⇒ admission refusal, mirroring the narrowed-allowlist
        # context used by the end-to-end CLU-A04 evidence in
        # TestWS6AMirrorRouteGovernanceRefusal).
        rows = [_cluster_row(), _persona_row("Analyst"), _persona_row("Skeptic")]
        dex = _stage_executor(PersonaExecutor(_registry()))
        context = _persona_context({})
        state = RuntimeState(current_stage_id="stage_cluster")
        result = dex.execute(
            context, _hand_cluster_plan(rows), state, "stage_cluster"
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(_error_code(result), "runtime.stage.cluster_arbitration_empty")
        metadata = _error_metadata(result)
        self.assertEqual(metadata["cluster"], "DebateCluster@1.0.0")
        self.assertEqual(
            metadata["member_statuses"], {"Analyst": "refused", "Skeptic": "refused"}
        )
        provenances = _stage_end_metadata(result, "cluster_provenance")
        self.assertEqual(len(provenances), 1)
        provenance = provenances[0]
        self.assertEqual(provenance["status"], "arbitration_empty")
        self.assertEqual(provenance["arbitration"]["selected_participant"], None)
        self.assertEqual(provenance["arbitration"]["members_considered"], [])
        self.assertEqual(provenance["arbitration"]["refused_members"], ["Analyst", "Skeptic"])

    def test_arbitration_empty_fails_loudly_when_no_member_output(self) -> None:
        # A-G10: an empty provider output never silently becomes a selected
        # collective result; the stage fails loudly with member evidence
        # intact. At the accepted WS5-A component boundary an empty provider
        # output is an honest (empty) success — first_non_empty then considers
        # the succeeded population, finds no non-empty output, and fails the
        # stage with ``cluster_arbitration_empty`` rather than publishing an
        # empty selected value.
        rows = [_cluster_row(), _persona_row("Analyst"), _persona_row("Skeptic")]
        result = _run_cluster(rows, PersonaExecutor(_registry(output="")))
        self.assertEqual(result.status, "error")
        self.assertEqual(_error_code(result), "runtime.stage.cluster_arbitration_empty")
        self.assertEqual(
            _error_metadata(result)["member_statuses"],
            {"Analyst": "succeeded", "Skeptic": "succeeded"},
        )
        provenances = _stage_end_metadata(result, "cluster_provenance")
        self.assertEqual(len(provenances), 1)
        arbitration = provenances[0]["arbitration"]
        self.assertEqual(
            arbitration["members_considered"],
            ["persona:Analyst#0", "persona:Skeptic#1"],
        )
        self.assertEqual(arbitration["selected_participant"], None)
        self.assertEqual(arbitration["refused_members"], [])

    def test_first_non_empty_skips_empty_selects_sorted_next(self) -> None:
        # A-G09 (selection semantics): arbitration walks succeeded members in
        # sorted participant-key order and selects the FIRST member with a
        # non-empty output — an empty earlier member is skipped, never blocks.
        # The empty member is injected through a PersonaExecutor test double
        # that empties the provider output of the otherwise real persona
        # result (PersonaExecutor returns a PersonaResult, so the double
        # preserves the accepted result shape and only blanks ``output``).
        class EmptyAnalystExecutor(PersonaExecutor):
            def execute(self, persona_ir, arguments, context):
                result = super().execute(persona_ir, arguments, context)
                if getattr(persona_ir, "name", "") == "Analyst":
                    return replace(result, output="")
                return result

        rows = [_cluster_row(), _persona_row("Analyst"), _persona_row("Skeptic")]
        result = _run_cluster(rows, EmptyAnalystExecutor(_registry()))
        self.assertEqual(result.status, "success")
        arbitration = result.outputs["arbitration"]
        self.assertEqual(
            arbitration["members_considered"],
            ["persona:Analyst#0", "persona:Skeptic#1"],
        )
        self.assertEqual(arbitration["selected_participant"], "persona:Skeptic#1")
        self.assertEqual(arbitration["selected_output_key"], "Skeptic")
        self.assertEqual(
            result.outputs["selected_persona"], {"name": "Skeptic", "version": "1.0.0"}
        )
        self.assertEqual(result.outputs["output"], "mock-output")

    def test_deterministic_flag_reaches_join_evidence(self) -> None:
        # The stage ``deterministic`` config flag passes through to the WS-4
        # coordinator unchanged; join evidence records it without deciding
        # anything (it is never decision-bearing).
        rows = [_cluster_row(), _persona_row("Analyst"), _persona_row("Skeptic")]
        result = _run_cluster(
            rows, PersonaExecutor(_registry()), config={"deterministic": True}
        )
        self.assertEqual(result.status, "success")
        join_evidences = _stage_end_metadata(result, "join_evidence")
        self.assertEqual(len(join_evidences), 1)
        self.assertTrue(join_evidences[0]["deterministic_asserted"])
        # Default (flag absent): asserted False.
        default_result = _run_cluster(rows, PersonaExecutor(_registry()))
        default_evidence = _stage_end_metadata(default_result, "join_evidence")
        self.assertEqual(len(default_evidence), 1)
        self.assertFalse(default_evidence[0]["deterministic_asserted"])

    def test_selected_member_identity_missing_fails_loudly(self) -> None:
        # Internal-consistency evidence: the selected member's outputs always
        # carry its authored persona identity on every publicly constructible
        # path (the WS5-A dispatch guarantees it), so this code is reachable
        # only by injecting a test-only double that strips the identity from a
        # succeeded outcome. The dispatch must fail loudly rather than
        # substitute the output key as a synthetic identity.
        class IdentityStrippingDispatcher(DefaultStageExecutor):
            def _parallel_persona_work(self, **kwargs):
                base = super()._parallel_persona_work(**kwargs)

                def work():
                    outcome = base()
                    if outcome.status == "succeeded":
                        stripped = {
                            key: {
                                inner_key: value
                                for inner_key, value in payload.items()
                                if inner_key != "persona"
                            }
                            for key, payload in outcome.outputs.items()
                        }
                        return replace(outcome, outputs=stripped)
                    return outcome

                return work

        dex = IdentityStrippingDispatcher(
            tool_invoker=_Stub(),
            memory_adapter=_Stub(),
            predicate_evaluator=_Stub(),
            persona_executor=PersonaExecutor(_registry()),
        )
        rows = [_cluster_row(), _persona_row("Analyst")]
        context = _persona_context({"default": "mock-llm"})
        state = RuntimeState(current_stage_id="stage_cluster")
        result = dex.execute(
            context, _hand_cluster_plan(rows), state, "stage_cluster"
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(
            _error_code(result), "runtime.stage.cluster_selected_member_identity_missing"
        )
        self.assertEqual(
            _error_metadata(result)["selected_participant"], "persona:Analyst#0"
        )
        provenances = _stage_end_metadata(result, "cluster_provenance")
        self.assertEqual(len(provenances), 1)
        self.assertEqual(provenances[0]["status"], "selected_member_identity_missing")



# ---------------------------------------------------------------------------
# Mirror route — CLU-A04 end-to-end governance refusal
# ---------------------------------------------------------------------------


class TestWS6AMirrorRouteGovernanceRefusal(unittest.TestCase):
    """CLU-A04: refused members never execute or become the selected result.

    There is NO authored refusal vocabulary (RC-WS5A-P-1): the refusal is a
    runtime governance outcome produced by the accepted WS5-A admission gate
    inside the reused PersonaExecutor. The canonical mirror route (the
    ``run_chord`` pipeline) carries the single authorised WS5-A difference —
    the provider-allowlist narrowing — exactly as accepted for WS5-B E2E-B4.
    """

    @classmethod
    def setUpClass(cls) -> None:
        cls.result = run_mirror(
            _read_fixture(FIXTURE_REFUSAL),
            filename=FIXTURE_REFUSAL,
            persona_executor=PersonaExecutor(_ws5b_p4_registry()),
            persona_context_override=_narrow_allowlist,
        )

    def _provenance(self) -> dict:
        # Mirror-route trace events are plain dicts (WS5-B precedent).
        for event in self.result.trace:
            metadata = event.get("metadata") or {}
            kind = event.get("event_kind")
            if kind == "stage_end" and "cluster_provenance" in metadata:
                return metadata["cluster_provenance"]
        self.fail("no cluster_provenance in mirror trace")

    def test_both_members_refused_and_never_selected(self) -> None:
        self.assertEqual(self.result.status, "error")
        codes = [error.get("code") for error in (self.result.canonical_errors or [])]
        self.assertEqual(codes, ["runtime.stage.cluster_arbitration_empty"])
        error = (self.result.canonical_errors or [])[0]
        self.assertEqual(error["metadata"]["cluster"], "DebateCluster@1.0.0")
        self.assertEqual(
            error["metadata"]["member_statuses"],
            {"Analyst": "refused", "Skeptic": "refused"},
        )
        provenance = self._provenance()
        self.assertEqual(provenance["status"], "arbitration_empty")
        self.assertEqual(provenance["source"], "authored_chord_cluster")
        self.assertEqual(
            provenance["member_statuses"], {"Analyst": "refused", "Skeptic": "refused"}
        )
        arbitration = provenance["arbitration"]
        self.assertEqual(arbitration["strategy"], "first_non_empty")
        self.assertEqual(
            arbitration["classification"], "deterministic_minimal_arbitration"
        )
        self.assertEqual(arbitration["members_considered"], [])
        self.assertEqual(arbitration["refused_members"], ["Analyst", "Skeptic"])
        self.assertEqual(arbitration["selected_participant"], None)
        self.assertEqual(arbitration["selected_output_key"], None)

    def test_refusal_is_attributable_to_each_member(self) -> None:
        # Member-level refusal attribution: the merged trace carries one
        # ``error_raised`` event per refused member (code
        # ``runtime.stage.persona_execution_failed``) with the member's
        # ``participant_key``; the join record excludes refused members from
        # eligible/selected/merge populations and carries the refusal
        # attribution code per participant (refused participants are
        # evidence-only).
        refusal_events = [
            event
            for event in self.result.trace
            if event.get("event_kind") == "error_raised"
            and (event.get("metadata") or {}).get("code")
            == "runtime.stage.persona_execution_failed"
        ]
        self.assertEqual(len(refusal_events), 2)
        attributed = sorted(
            (event.get("metadata") or {}).get("participant_key")
            for event in refusal_events
        )
        self.assertEqual(attributed, ["persona:Analyst#0", "persona:Skeptic#1"])
        acc = getattr(self.result, "accumulated_outputs", None) or {}
        join = (acc.get("__ws3b_join_results__") or {}).get("Deliberate")
        self.assertIsNotNone(join)
        self.assertEqual(join["eligible_participants"], [])
        self.assertEqual(join["selected"], {})
        evidence = join["evidence"]
        self.assertEqual(evidence["merge_order"], [])
        participants = {p["key"]: p["terminal_status"] for p in evidence["participants"]}
        self.assertEqual(
            participants,
            {"persona:Analyst#0": "refused", "persona:Skeptic#1": "refused"},
        )
        # Refusal attribution code per participant (WS5-B accepted mapping:
        # persona-site admission refusal → ``persona_execution_failed``).
        for participant in evidence["participants"]:
            self.assertEqual(
                participant["attribution_codes"],
                ["runtime.stage.persona_execution_failed"],
            )


# ---------------------------------------------------------------------------
# EMR compatibility — CLU-A08 (member-level journal, unchanged)
# ---------------------------------------------------------------------------


class TestWS6AEMRCompatibility(unittest.TestCase):
    """CLU-A08: member-level accepted-output journalling is unchanged.

    WS6-A introduces NO collective-output journalling and NO journal record
    shape changes (commission §11). Every journal record produced by a
    canonical cluster execution is an ordinary member-level accepted-output
    record under the accepted EMR-I contract.
    """

    def test_member_level_journal_records_unchanged(self) -> None:
        # The journal registry is process-global and accumulates per owner
        # instance across the whole test session (EMR-I Q1), so every
        # assertion is scoped to the journals created by THIS canonical run.
        before = {id(journal) for journal in journals_for_execution_id("trace:Demo")}
        payload = _run_cli_json(FIXTURE_DIR / FIXTURE_EXECUTION)
        self.assertEqual(payload["status"], "terminated")
        # The canonical execution identity for scena ``Demo`` is the
        # deterministic ``trace:{scena_id}`` anchor (run_chord).
        journals = [
            journal
            for journal in journals_for_execution_id("trace:Demo")
            if id(journal) not in before
        ]
        self.assertGreaterEqual(len(journals), 1)
        records = [
            record for journal in journals for record in journal.records()
        ]
        member_records = [
            record for record in records if record.stage_id == "stage_Deliberate"
        ]
        self.assertGreaterEqual(len(member_records), 2)
        names = sorted({record.persona_name for record in member_records})
        self.assertEqual(names, ["Analyst", "Skeptic"])
        # The journal registry is process-global and accumulates per owner
        # instance (EMR-I Q1), and ``invocation_index`` is 1-based; assert
        # index identity as a set rather than a positional list.
        indices = sorted({record.invocation_index for record in member_records})
        self.assertEqual(indices, [1, 2])
        for record in member_records:
            self.assertEqual(record.execution_id, "trace:Demo")
            self.assertEqual(record.persona_version, "1.0.0")
            self.assertEqual(record.materialisation, "opaque_text")
            self.assertEqual(record.value, "mock-output")
            self.assertEqual(record.provider, "mock-llm")
            self.assertIsNone(record.schema_identity)
            self.assertEqual(record.acceptance, "accepted")
        # Boundary (§11): no collective-output record exists — every record is
        # an ordinary member-level accepted-output record.
        collective = [
            record
            for record in records
            if record.persona_name not in ("Analyst", "Skeptic")
            or record.stage_id != "stage_Deliberate"
        ]
        self.assertEqual(collective, [])


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
