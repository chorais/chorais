"""WS5-B Phase P4 — authored end-to-end parallel-persona conformance.

Commission AUTHORITY-CHORAIS-MVP-ER-01-WS5B-P4-AUTHORED-END-TO-END-CONFORMANCE-01
(predecessor: WS5-B P3, ACCEPTED per
AUTHORITY-CHORAIS-MVP-ER-01-WS5B-P3-ACCEPTANCE-AND-P4-DIRECTION-01).

P4 establishes that the accepted parallel-persona implementation works through
actual Chord-authored compositions (``.chord`` fixtures under
``tests/fixtures/persona/``):

* E2E-B1..B6 scenario families through the canonical runtime.
* PP16-F09 field-level participant-result consumption end to end
  (``${joins.J.participants.Ana.output}``).
* Governance refusal, timeout and late-result exclusion integrity.
* Dual-CLI declared-output equivalence.
* Negative reference paths (existing WS3-B error codes only).

Two routes are used, matching the P4-D1 route partition:

* Literal CLI route: ``chord.cli.main(["run", path, "--output", "json",
  "--no-color"])`` over the accepted pinned bootstrap (no injection).
* Mirror route: the canonical ``run_chord`` pipeline with the sole permitted
  WS5-A difference — ``persona_executor`` injection (delays for deterministic
  timing, governance narrowing for refusal, argument capture for F09-06).

No grammar/parser change; no coordinator change; no manifest modification.
"""

from __future__ import annotations

import io
import json
import re
import time
import unittest
from contextlib import redirect_stderr, redirect_stdout
from dataclasses import asdict, is_dataclass
from pathlib import Path
from typing import Any, Mapping

from chord.bootstrap.chord_to_scena import chord_to_scena
from chord.bootstrap.observability import TraceEventCountingToolObserver
from chord.bootstrap.run_chord import (
    _BootstrapPermissiveGovernorBackend,
    _GovernedBootstrapStageExecutor,
    _GovernedBootstrapTransitionRouter,
    _to_persona_runtime_context,
)
from chord.cli import main as chord_cli_main
from chorais.cli.main import main as chorais_cli_main
from chorais.execution.governor.runtime import GovernorRuntime
from chorais.execution.precedence_engine import PrecedenceArbitrationEngine
from chorais.providers.mock_provider import MockProviderAdapter
from chorais.providers.registry import ProviderRegistry
from chorais.runtime.context_builder import build_runtime_context
from chorais.runtime.executable_plan import ExecutablePlanBuilder
from chorais.runtime.memory_adapter import DefaultMemoryAdapter, InMemoryBackend
from chorais.runtime.persona_executor import PersonaExecutor
from chorais.runtime.plugin_invocation_bridge import create_plugin_invocation_bridge
from chorais.runtime.predicate_evaluator import DefaultPredicateEvaluator
from chorais.runtime.provider_adapter import DefaultProviderAdapter
from chorais.runtime.provider_backed_tools import ProviderBackedWorkspaceAdapter
from chorais.runtime.runtime_classes import (
    build_runtime_steps_from_plan,
    RuntimeState,
)
from chorais.runtime.runtime_loop import DefaultRuntimeLoop
from chorais.runtime.stage_executor import DefaultStageExecutor
from chorais.runtime.tool_governance import DefaultToolGovernanceEnforcer
from chorais.runtime.tool_invoker import DefaultToolInvoker

FIXTURE_DIR = Path("tests/fixtures/persona")

FIXTURE_ALL = "ws5b_parallel_all.chord"
FIXTURE_ANY = "ws5b_parallel_any.chord"
FIXTURE_QUORUM = "ws5b_parallel_quorum.chord"
FIXTURE_REFUSAL = "ws5b_parallel_governance_refusal.chord"
FIXTURE_TIMEOUT = "ws5b_parallel_timeout.chord"
FIXTURE_FIELD = "ws5b_parallel_field_consumption.chord"


# ---------------------------------------------------------------------------
# Literal CLI route helpers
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


def _join_record(payload: dict, join_id: str = "J") -> dict:
    joins = payload["accumulated_outputs"].get("__ws3b_join_results__") or {}
    assert join_id in joins, f"join {join_id} absent; accumulated={list(payload['accumulated_outputs'])}"
    return joins[join_id]


# ---------------------------------------------------------------------------
# Mirror route (canonical harness + persona_executor injection)
# ---------------------------------------------------------------------------


class _WS5BPersonaExecutorDouble:
    """Wraps the real ``PersonaExecutor`` for authorised WS5-B P4 injection.

    Records dispatched persona names and the exact arguments each persona
    received (F09-06 downstream-value evidence), optionally sleeps per
    ``persona_ir.name`` before delegating (deterministic timing for ANY and
    timeout scenarios). ``compatibility_diagnostics`` MUST delegate to the
    inner executor — the bridge's admission-code detection is a
    diagnostics-delta scan on the executor object.
    """

    def __init__(self, inner: PersonaExecutor, delays: dict[str, float] | None = None) -> None:
        self._inner = inner
        self.delays = dict(delays or {})
        self.calls: list[str] = []
        self.captured_arguments: list[tuple[str, dict | None]] = []

    @property
    def compatibility_diagnostics(self) -> list:
        return self._inner.compatibility_diagnostics

    def execute(self, persona_ir: Any, arguments: Any, context: Any) -> Any:
        name = str(persona_ir.name)
        self.calls.append(name)
        self.captured_arguments.append(
            (name, dict(arguments) if isinstance(arguments, Mapping) else None)
        )
        delay = self.delays.get(name)
        if delay is not None:
            time.sleep(delay)
        return self._inner.execute(persona_ir, arguments, context)


def _ws5b_p4_registry() -> ProviderRegistry:
    registry = ProviderRegistry()
    registry.register(
        "mock-llm", MockProviderAdapter(default_output="mock-output"), identity_version="1.0"
    )
    return registry


def run_mirror(
    source: str,
    *,
    filename: str | None = None,
    persona_executor: Any = None,
    persona_context_override=None,
):
    """Execute the canonical ``run_chord`` pipeline over ``source`` with the
    sole permitted difference: ``persona_executor`` injection."""
    canonical_scena = chord_to_scena(source, filename=filename)
    runtime_context = build_runtime_context(canonical_scena, filename=filename)

    workspace_adapter = create_plugin_invocation_bridge(
        inner=ProviderBackedWorkspaceAdapter()
    )
    persona_context = _to_persona_runtime_context(runtime_context)
    if persona_context_override is not None:
        persona_context = persona_context_override(persona_context)

    def _governance_resolver(_sid: str) -> Mapping[str, Any] | None:
        stage_policies = runtime_context.governance.get("stage_policies", {})
        if not isinstance(stage_policies, Mapping):
            stage_policies = {}
        return {"stage_policies": dict(stage_policies)}

    builder = ExecutablePlanBuilder(
        governance_resolver=_governance_resolver,
        tool_registry=dict(runtime_context.tool_registry),
    )
    plan = builder.build(canonical_scena, persona_context)

    governor_runtime = GovernorRuntime()
    precedence_engine = PrecedenceArbitrationEngine()
    memory_adapter = DefaultMemoryAdapter(backend=InMemoryBackend())
    default_stage_executor = DefaultStageExecutor(
        tool_invoker=DefaultToolInvoker(
            provider_adapter=DefaultProviderAdapter(workspace_adapter=workspace_adapter),
            governance_enforcer=DefaultToolGovernanceEnforcer(),
        ),
        memory_adapter=memory_adapter,
        predicate_evaluator=DefaultPredicateEvaluator(memory_adapter=memory_adapter),
        persona_executor=persona_executor,
    )
    loop = DefaultRuntimeLoop(
        stage_executor=_GovernedBootstrapStageExecutor(
            governor_runtime=governor_runtime,
            stage_executor=default_stage_executor,
        ),
        transition_router=_GovernedBootstrapTransitionRouter(precedence_engine=precedence_engine),
        observer=TraceEventCountingToolObserver(),
    )
    state = RuntimeState(current_stage_id=str(plan.entry_stage_id or ""))
    runtime_steps = build_runtime_steps_from_plan(
        plan=plan,
        governance=None,
        persona_id=persona_context.persona_id,
        cluster_id="cluster:default",
    )
    return loop.run(
        context=persona_context,
        plan=plan,
        state=state,
        runtime_steps=runtime_steps,
    )


def _narrow_allowlist(pc):
    """Governance-narrowing override (E2E-B4).

    ``PersonaRuntimeContext.governanceMetadata`` is the CANONICAL field name;
    the schema version is required so the dispatch governance envelope
    composes (without one the gate induces X9.E001 refuse-all, which is never
    permitted). Narrowing to a provider the fixtures do not declare refuses
    both participants at the admission gate — before provider invocation.
    """
    from dataclasses import replace

    return replace(
        pc,
        governanceMetadata={
            **pc.governanceMetadata,
            "provider_allowlist": ["other-provider"],
        },
        default_governance_schema_version="chorais-governance:1.0.0",
    )


def _mirror_join_record(result, join_id: str = "J") -> dict:
    acc = getattr(result, "accumulated_outputs", None) or {}
    joins = acc.get("__ws3b_join_results__") or {}
    assert join_id in joins, f"join {join_id} absent; accumulated={list(acc)}"
    return joins[join_id]


def _mirror_codes(result) -> list[str]:
    return [error.get("code") for error in (result.canonical_errors or [])]


def _mirror_errors(result) -> list[dict]:
    return [error for error in (result.canonical_errors or [])]


def _provenances(result) -> list[dict]:
    """Authored-persona provenance entries from the canonical trace."""
    entries: list[dict] = []
    for event in result.trace:
        metadata = event.get("metadata") or {}
        if isinstance(metadata, Mapping) and metadata.get("persona_provenance"):
            entries.append(metadata["persona_provenance"])
    return entries


def _mirror_payload(result) -> str:
    if hasattr(result, "to_dict"):
        payload = result.to_dict()
    elif is_dataclass(result):
        payload = asdict(result)
    else:
        payload = result
    return json.dumps(payload, sort_keys=True)


# ---------------------------------------------------------------------------
# E2E-B1/B3/B5-carriage/F09 literal-CLI conformance
# ---------------------------------------------------------------------------


class WS5BP4LiteralCLIConformance(unittest.TestCase):
    """Six authored fixture families through the literal canonical CLI."""

    def test_e2e_b1_all_strategy_authored_participants(self) -> None:
        # E2E-B1 / P4-A04..A07: two authored personas execute as parallel
        # participants; both eligible results are recorded with authored
        # identity; declared outputs resolve through the accepted WS3-B
        # participant references.
        payload = _run_cli_json(FIXTURE_DIR / FIXTURE_ALL)
        self.assertEqual(payload["status"], "terminated")
        self.assertEqual(payload["canonical_errors"], [])

        join = _join_record(payload)
        self.assertEqual(join["strategy"], "all")
        self.assertEqual(join["decision_kind"], "complete")
        self.assertEqual(join["eligible_participants"], ["Ana", "Bob"])
        self.assertEqual(
            sorted(join["selected"].keys()), ["Ana", "Bob"]
        )
        ana_payload = join["selected"]["Ana"]["stage:stage_Ana"]
        bob_payload = join["selected"]["Bob"]["stage:stage_Bob"]
        # PP-01/PP-02: both personas executed through the PersonaExecutor with
        # authored identity and version preserved in the join payloads.
        self.assertEqual(ana_payload["persona"], {"name": "Analyst", "version": "1.0.0"})
        self.assertEqual(bob_payload["persona"], {"name": "Reviewer", "version": "1.0.0"})
        # PP-03: provider resolution attributable per participant.
        self.assertEqual(ana_payload["provider_metadata"]["provider"], "mock")
        self.assertEqual(bob_payload["provider_metadata"]["provider"], "mock")
        # PP-15: merge order preserves both participants.
        self.assertEqual(
            join["evidence"]["merge_order"], ["stage:stage_Ana", "stage:stage_Bob"]
        )
        # Declared outputs publish both eligible participant fields.
        self.assertEqual(payload["outputs"]["ana_output"], "mock-output")
        self.assertEqual(payload["outputs"]["bob_output"], "mock-output")

    def test_e2e_b3_quorum_threshold_and_straggler_exclusion(self) -> None:
        # E2E-B3 / P4-A09: quorum_2 over three authored personas; the decision
        # completes at two; the decision-time straggler retains its
        # attributable terminal status and never enters the selected
        # population (accepted decision-time contract, P2-disposition
        # confirmed).
        payload = _run_cli_json(FIXTURE_DIR / FIXTURE_QUORUM)
        self.assertEqual(payload["status"], "terminated")
        self.assertEqual(payload["canonical_errors"], [])

        join = _join_record(payload)
        self.assertEqual(join["strategy"], "quorum")
        self.assertEqual(join["decision_kind"], "complete")
        evidence = join["evidence"]
        self.assertEqual(evidence["quorum_n"], 2)
        selected = join["selected"]
        self.assertEqual(len(selected), 2)
        # Selected results are keyed by authored participant identity.
        self.assertEqual(sorted(selected.keys()), ["Ana", "Bob"])
        straggler = next(
            p for p in evidence["participants"] if p["key"] == "stage:stage_Cy"
        )
        self.assertEqual(straggler["terminal_status"], "abandoned")
        self.assertTrue(straggler["post_join"])
        self.assertIn("stage:stage_Cy", evidence["cancelled_keys"])
        self.assertNotIn("stage:stage_Cy", evidence["merge_order"])
        self.assertNotIn("Cy", join["eligible_participants"])
        # No late result retrospectively changed the completed decision: the
        # two selected payloads remain attributed to their authored personas.
        for pid, payload_key in (
            ("Ana", "stage:stage_Ana"),
            ("Bob", "stage:stage_Bob"),
        ):
            inner = selected[pid][payload_key]
            self.assertIn("persona", inner)
            self.assertIn("output", inner)
        # The declared outputs publish the selected population in authored
        # order (first_selected/second_selected).
        self.assertEqual(payload["outputs"]["first_selected"], "mock-output")
        self.assertEqual(payload["outputs"]["second_selected"], "mock-output")

    def test_e2e_b5_timeout_clause_carriage_literal(self) -> None:
        # E2E-B5 (carriage): the authored aggregate timeout clause reaches the
        # coordinator evidence intact (scope deadline + partial mode). The
        # decisive overshoot behaviour is exercised by the mirror-injection
        # test below.
        payload = _run_cli_json(FIXTURE_DIR / FIXTURE_TIMEOUT)
        self.assertEqual(payload["status"], "terminated")
        self.assertEqual(payload["canonical_errors"], [])
        evidence = _join_record(payload)["evidence"]
        self.assertEqual(evidence["scope_deadline_s"], 0.5)
        self.assertEqual(evidence["timeout_mode"], "partial")

    def test_pp16_f09_field_consumption_literal_cli(self) -> None:
        # E2E-B6 / PP16-F09 (F09-01..F09-05, F09-07..F09-09) through the
        # literal canonical CLI. F09-06 (downstream receives the actual typed
        # value) is demonstrated by the mirror test below; F09-10 is the
        # structural no-second-resolver property, code-cited in P4-D4.
        fixture_text = _read_fixture(FIXTURE_FIELD)

        # F09-01: the .chord fixture parses and lowers (rc=0 through the
        # canonical bootstrap).
        payload = _run_cli_json(FIXTURE_DIR / FIXTURE_FIELD)
        self.assertEqual(payload["status"], "terminated")
        self.assertEqual(payload["canonical_errors"], [])

        # F09-02/F09-03: the authored persona executed and join J recorded the
        # eligible participant with authored identity.
        join = _join_record(payload)
        # Both authored participants are eligible under the ALL join; the
        # downstream stage consumes the selected Ana participant's output.
        self.assertEqual(join["eligible_participants"], ["Ana", "Bob"])
        self.assertEqual(
            join["selected"]["Ana"]["stage:stage_Ana"]["persona"],
            {"name": "Analyst", "version": "1.0.0"},
        )

        # F09-04/F09-05: the output field is projected through the existing
        # WS3-B result structure and resolved by the existing WS-3 resolver —
        # evidenced by the declared outputs, which embed the natural dotted
        # reference.
        self.assertEqual(payload["outputs"]["participant_field"], "mock-output")
        self.assertIn(
            "${joins.J.participants.Ana.output}",
            fixture_text,
        )

        # F09-07: the downstream declared output publishes the consumed value.
        self.assertEqual(payload["outputs"]["downstream"], "mock-output")

        # F09-09: no internal stage: identity key is required in Chord source
        # (comments excluded — they document the absence of the dialect).
        authored_lines = "\n".join(
            line for line in fixture_text.splitlines() if not line.lstrip().startswith("//")
        )
        self.assertNotIn("stage:", authored_lines)
        self.assertNotIn("stage:", json.dumps(payload["outputs"]))

    def test_pp16_f09_cli_presentation_independence(self) -> None:
        # F09-08: the CLI displays the declared result independently of trace
        # level — the text presentation surfaces the declared outputs without
        # requiring the JSON trace dump.
        stdout, stderr = io.StringIO(), io.StringIO()
        with redirect_stdout(stdout), redirect_stderr(stderr):
            rc = chord_cli_main(
                [
                    "run",
                    str(FIXTURE_DIR / FIXTURE_FIELD),
                    "--output",
                    "text",
                    "--no-color",
                ]
            )
        self.assertEqual(rc, 0)
        text = stdout.getvalue()
        self.assertIn("mock-output", text)
        self.assertIn("downstream", text)
        self.assertIn("participant_field", text)

    def test_dual_cli_declared_output_equivalence(self) -> None:
        # §11: both accepted CLI entry points expose equivalent declared
        # outputs for the same authored composition.
        chord_payload = _run_cli_json(FIXTURE_DIR / FIXTURE_FIELD)

        stdout, stderr = io.StringIO(), io.StringIO()
        with redirect_stdout(stdout), redirect_stderr(stderr):
            # Global flags precede the subcommand for the chorais entry point.
            rc = chorais_cli_main(
                ["--no-color", "run", str(FIXTURE_DIR / FIXTURE_FIELD), "--output", "json"]
            )
        self.assertEqual(rc, 0)
        raw = stdout.getvalue()
        match = re.search(r"\{.*\}", raw, re.S)
        assert match is not None, f"no JSON object in chorais run stdout: {raw[:400]}"
        chorais_payload = json.loads(match.group(0))

        # The chorais entry point wraps the canonical runtime result in its
        # ratified envelope; the declared outputs and termination status are
        # equivalent under both entry points.
        self.assertEqual(chord_payload["outputs"], chorais_payload["outputs"])
        self.assertEqual(
            chord_payload["status"], chorais_payload["runtime_result"]["status"]
        )


# ---------------------------------------------------------------------------
# E2E-B2/B4/B5/F09-06 mirror-injection conformance
# ---------------------------------------------------------------------------


class WS5BP4MirrorInjectionConformance(unittest.TestCase):
    """Deterministic timing/refusal scenarios through the canonical harness
    with the sole permitted WS5-A difference (persona_executor injection)."""

    def test_e2e_b2_any_strategy_eligible_winner(self) -> None:
        # E2E-B2 / P4-A08: deterministic completion difference; the accepted
        # eligible winner is selected; the slow participant never overwrites
        # the decision.
        inner = PersonaExecutor(_ws5b_p4_registry())
        executor = _WS5BPersonaExecutorDouble(inner, delays={"Reviewer": 0.3})
        result = run_mirror(
            _read_fixture(FIXTURE_ANY),
            filename=FIXTURE_ANY,
            persona_executor=executor,
        )
        self.assertEqual(result.status, "terminated")
        self.assertEqual(_mirror_codes(result), [])

        join = _mirror_join_record(result)
        self.assertEqual(join["strategy"], "any")
        self.assertEqual(join["decision_kind"], "complete")
        self.assertEqual(join["winner_pid"], "Ana")
        self.assertEqual(join["eligible_participants"], ["Ana"])
        self.assertEqual(
            join["selected"]["Ana"]["stage:stage_Ana"]["persona"],
            {"name": "Analyst", "version": "1.0.0"},
        )
        slow = next(
            p
            for p in join["evidence"]["participants"]
            if p["key"] == "stage:stage_Bob"
        )
        self.assertEqual(slow["terminal_status"], "abandoned")
        self.assertNotIn("Bob", join["selected"])

        # Determinism/replay (P4-A16): an identical re-run produces an
        # identical selected population.
        replay = run_mirror(
            _read_fixture(FIXTURE_ANY),
            filename=FIXTURE_ANY,
            persona_executor=_WS5BPersonaExecutorDouble(
                PersonaExecutor(_ws5b_p4_registry()), delays={"Reviewer": 0.3}
            ),
        )
        replay_join = _mirror_join_record(replay)
        self.assertEqual(
            json.dumps(join["selected"], sort_keys=True),
            json.dumps(replay_join["selected"], sort_keys=True),
        )

    def test_e2e_b4_governance_refusal_integrity(self) -> None:
        # E2E-B4 / P4-A10 / PP-11: admission evaluated independently per
        # participant before provider execution; both participants are refused
        # with the accepted X9.E002 admission code; refused participants are
        # excluded from eligible, selected and merge-order populations; the
        # ALL flush fails loudly with no successful declared output.
        executor = _WS5BPersonaExecutorDouble(PersonaExecutor(_ws5b_p4_registry()))
        result = run_mirror(
            _read_fixture(FIXTURE_REFUSAL),
            filename=FIXTURE_REFUSAL,
            persona_executor=executor,
            persona_context_override=_narrow_allowlist,
        )
        self.assertEqual(result.status, "error")

        join = _mirror_join_record(result)
        evidence = join["evidence"]
        participants = {p["key"]: p for p in evidence["participants"]}
        for key in ("stage:stage_Ana", "stage:stage_Bob"):
            self.assertEqual(participants[key]["terminal_status"], "refused")
        self.assertEqual(join["eligible_participants"], [])
        self.assertEqual(join["selected"], {})
        self.assertEqual(evidence["merge_order"], [])

        # The refusal is attributable to each actual authored persona through
        # the accepted admission metadata (P3 classification: admission_code).
        errors = _mirror_errors(result)
        refusal_errors = [
            e
            for e in errors
            if e.get("code") == "runtime.stage.persona_execution_failed"
        ]
        self.assertEqual(len(refusal_errors), 2)
        attributed = {e["metadata"]["persona"] for e in refusal_errors}
        self.assertEqual(attributed, {"Analyst@1.0.0", "Reviewer@1.0.0"})
        for error in refusal_errors:
            self.assertEqual(error["metadata"]["admission_code"], "X9.E002")
            self.assertTrue(error["metadata"]["refused_before_provider_execution"])
            self.assertEqual(error["metadata"]["provider"], "mock-llm")

        # Mandatory safety property: no successful output is published for a
        # refused participant.
        acc = getattr(result, "accumulated_outputs", None) or {}
        self.assertNotIn("declared", acc)

    def test_e2e_b5_timeout_partial_exclusion_and_replay(self) -> None:
        # E2E-B5 / P4-A11: the scope deadline expires; the late participant is
        # abandoned (post-join), excluded from the selected population and
        # merge order; the join completes on the successful subset with the
        # accepted timeout_partial warning; replay is deterministic.
        executor = _WS5BPersonaExecutorDouble(
            PersonaExecutor(_ws5b_p4_registry()), delays={"Reviewer": 0.6}
        )
        result = run_mirror(
            _read_fixture(FIXTURE_TIMEOUT),
            filename=FIXTURE_TIMEOUT,
            persona_executor=executor,
        )
        self.assertEqual(result.status, "terminated")

        join = _mirror_join_record(result)
        evidence = join["evidence"]
        self.assertEqual(evidence["scope_deadline_s"], 0.5)
        self.assertEqual(evidence["timeout_mode"], "partial")
        self.assertTrue(evidence["timeout_partial"])
        participants = {p["key"]: p for p in evidence["participants"]}
        self.assertEqual(participants["stage:stage_Ana"]["terminal_status"], "succeeded")
        late = participants["stage:stage_Bob"]
        self.assertEqual(late["terminal_status"], "abandoned")
        self.assertTrue(late["post_join"])
        self.assertIn("stage:stage_Bob", evidence["cancelled_keys"])
        self.assertEqual(evidence["merge_order"], ["stage:stage_Ana"])
        self.assertEqual(list(join["selected"].keys()), ["Ana"])
        # The completed decision is not retrospectively changed.
        self.assertNotIn("Bob", join["selected"])
        # Accepted timeout warning from the existing coordinator.
        timeout_warnings = [
            e
            for e in _mirror_errors(result)
            if e.get("code") == "runtime.join.timeout_partial"
        ]
        self.assertEqual(len(timeout_warnings), 1)
        self.assertEqual(timeout_warnings[0]["severity"], "warning")
        self.assertEqual(timeout_warnings[0]["origin"], "parallel_coordinator")

        # Replay (P4-A16): identical decision on re-execution.
        replay = run_mirror(
            _read_fixture(FIXTURE_TIMEOUT),
            filename=FIXTURE_TIMEOUT,
            persona_executor=_WS5BPersonaExecutorDouble(
                PersonaExecutor(_ws5b_p4_registry()), delays={"Reviewer": 0.6}
            ),
        )
        replay_join = _mirror_join_record(replay)
        self.assertEqual(
            json.dumps(join["selected"], sort_keys=True),
            json.dumps(replay_join["selected"], sort_keys=True),
        )
        self.assertEqual(
            json.dumps(join["evidence"]["merge_order"], sort_keys=True),
            json.dumps(replay_join["evidence"]["merge_order"], sort_keys=True),
        )

    def test_e2e_b6_f09_06_downstream_receives_typed_value(self) -> None:
        # PP16-F09 / F09-06: the downstream authored persona receives the
        # actual typed value of the participant field in its persona
        # arguments — decisive proof the dotted reference resolved through the
        # existing WS3-B resolver before provider execution.
        executor = _WS5BPersonaExecutorDouble(PersonaExecutor(_ws5b_p4_registry()))
        result = run_mirror(
            _read_fixture(FIXTURE_FIELD),
            filename=FIXTURE_FIELD,
            persona_executor=executor,
        )
        self.assertEqual(result.status, "terminated")
        self.assertEqual(_mirror_codes(result), [])

        self.assertEqual(executor.calls, ["Analyst", "Reviewer", "Synthesist"])
        synthesist_args = dict(executor.captured_arguments[-1][1] or {})
        self.assertEqual(synthesist_args.get("question"), "mock-output")

        # Provenance and replay attribution (P4-A16): every persona dispatch
        # carries authored identity, provider attribution and the
        # authored-source marker.
        provenances = _provenances(result)
        by_name = {entry["persona"]["name"]: entry for entry in provenances}
        self.assertEqual(
            sorted(by_name), ["Analyst", "Reviewer", "Synthesist"]
        )
        for name, version in (
            ("Analyst", "1.0.0"),
            ("Reviewer", "1.0.0"),
            ("Synthesist", "1.0.0"),
        ):
            entry = by_name[name]
            self.assertEqual(entry["persona"]["version"], version)
            self.assertEqual(entry["provider"], "mock-llm")
            self.assertEqual(entry["source"], "authored_chord_persona")
            self.assertEqual(entry["status"], "executed")


# ---------------------------------------------------------------------------
# Negative reference paths (existing WS3-B codes only)
# ---------------------------------------------------------------------------


def _variant_fixture(replacement: str) -> str:
    """An authored variant of the F09 fixture whose downstream stage and
    declared outputs reference a modified participant path."""
    source = _read_fixture(FIXTURE_FIELD)
    assert '${joins.J.participants.Ana.output}' in source
    return source.replace(
        "${joins.J.participants.Ana.output}", replacement
    )


class WS5BP4NegativeReferenceConformance(unittest.TestCase):
    """P4-A13: negative references fail explicitly through the existing WS-3
    reference semantics; failures occur before prohibited provider
    execution; the colon-bearing internal identity form remains rejected by
    the existing interpolation-filter contract (P3 disposition §4)."""

    def _run_variant(self, replacement: str):
        executor = _WS5BPersonaExecutorDouble(PersonaExecutor(_ws5b_p4_registry()))
        result = run_mirror(
            _variant_fixture(replacement),
            filename="ws5b_p4_negative.chord",
            persona_executor=executor,
        )
        return result, executor

    def test_unknown_participant_fails_attributably(self) -> None:
        result, executor = self._run_variant("${joins.J.participants.Zed.output}")
        self.assertEqual(result.status, "error")
        self.assertIn("binding.reference.unknown_participant", _mirror_codes(result))
        # The failure occurs before prohibited downstream provider execution.
        self.assertNotIn("Synthesist", executor.calls)

    def test_missing_field_fails_attributably(self) -> None:
        result, executor = self._run_variant("${joins.J.participants.Ana.nonexistent}")
        self.assertEqual(result.status, "error")
        self.assertIn("binding.reference.unresolved_path", _mirror_codes(result))
        self.assertNotIn("Synthesist", executor.calls)

    def test_colon_bearing_identity_form_rejected_by_filter_contract(self) -> None:
        # The colon-bearing internal identity dialect (``stage:stage_Ana``)
        # is unconditionally parsed as a legacy filter suffix and refused
        # loudly — matching the pinned P3 component behaviour.
        result, executor = self._run_variant(
            "${joins.J.participants.Ana.stage:stage_Ana.output}"
        )
        self.assertEqual(result.status, "error")
        self.assertIn(
            "binding.interpolation.invalid_filter_expression", _mirror_codes(result)
        )
        self.assertNotIn("Synthesist", executor.calls)


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
