"""WS3-B fixture-corpus conformance (FB fixtures, FB-AC-01..10).

Implements the mandatory fixture gate of
AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-JOIN-RESULT-BINDING-REALISATION-01 §10.

Fixtures: tests/fixtures/runtime/ws3b/fb0[1-4]_*.chord

Coverage:
- FB-AC-01 every positive fixture parses.
- FB-AC-02 every positive fixture lowers successfully.
- FB-AC-03 authored reference paths survive lowering as structured IR.
- FB-AC-04 every fixture is discovered by the chord-sanity checker.
- FB-AC-05 no intended fixture is silently skipped (exact file-set assertion).
- FB-AC-06 runtime-negative scenarios map to executable tests (WS3-B suite
  plus the preserved pre-existing aggregate-body refusal coverage).
- FB-AC-07 System Probe execution evidence remains linked (SP-B suite).
- FB-AC-08 no grammar or parser change occurs (pinned parser digest unchanged
  since the WS3-A implementation baseline recorded in the interim XM8 ledger).
- FB-AC-09 existing fixture corpus remains green (checker on the ws3b
  directory here; full-corpus invocation recorded in the WS3-B report).
- FB-AC-10 no accepted fixture is rewritten: the ws3b fixtures are new files;
  the ws3a corpus is asserted untouched by the FA suite (FB-AC-09) and no
  existing fixture was modified by WS3-B (verified in the WS3-B report).

The stage-output reference requirement of commission §10 is already covered
by the WS3-A fixture fa02_stage_output_reference.chord (FA-02) and its
executable test in test_ws3a_fixture_corpus_fa.py; this suite covers the
join-result categories.
"""

from __future__ import annotations

import unittest
from collections.abc import Mapping
from pathlib import Path

from chord.ir.builder import IRBuilder
from chord.ir.types import InterpolatedStringIR, InterpolationIR, ReferenceIR
from chord.parser.ast import parse_chord_file
from chord.tools.chord_sanity import ChordSanityChecker
from chorais.runtime.executable_plan import ToolPolicy
from chorais.runtime.runtime_classes import (
    CapabilityProfile,
    ExecutablePlan,
    ExecutableStage,
    PersonaRuntimeContext,
    RuntimeClock,
    RuntimeState,
    ToolInvocationResult,
)
from chorais.runtime.stage_executor import DefaultStageExecutor, WS3B_JOIN_RESULTS_KEY

_PROJECT_ROOT = Path(__file__).resolve().parents[2]
_FIXTURE_DIR = _PROJECT_ROOT / "tests" / "fixtures" / "runtime" / "ws3b"

# FB-AC-03: authored reference paths that must survive lowering per fixture.
# Ratified Level-I participant identity form: <target>#<index> (D5 §3).
_EXPECTED_REFERENCES: dict[str, tuple[tuple[str, ...], ...]] = {
    "fb01_any_winner_reference.chord": (("joins", "Fan", "winner"),),
    "fb02_quorum_selected_results.chord": (
        ("joins", "Fan", "participants", "delayed_echo#1", "delayed_echo#1", "output_text"),
        ("joins", "Fan", "participants", "delayed_echo#2", "delayed_echo#2", "output_text"),
    ),
    "fb03_participant_qualified_reference.chord": (
        ("joins", "Fan", "participants", "delayed_echo#2", "delayed_echo#2", "output_text"),
    ),
    "fb04_join_to_tool_handoff.chord": (
        ("joins", "Fan", "participants", "delayed_echo#1", "delayed_echo#1", "output_text"),
    ),
}


class _RecordingToolInvoker:
    def __init__(self) -> None:
        self.requests: list = []

    def invoke(self, request, *, context=None, state=None):
        self.requests.append(request)
        return ToolInvocationResult(tool_id=request.tool_id, status="success", payload={"tool_id": request.tool_id})


class _RecordingMemoryAdapter:
    def read(self, scope, query, context):
        return {"scope": scope}

    def write(self, scope, key, value, context):
        return {"scope": scope, "key": key}

    def search(self, scope, query, context):
        return {"scope": scope}


class _RecordingPredicateEvaluator:
    def evaluate(self, predicate_ir, *, context, state, stage_id):
        return {"decision": "default-branch"}


class WS3BFixtureCorpusFBTest(unittest.TestCase):
    """FB-AC-01..10 conformance plus fixture-linked runtime behaviour."""

    # ── helpers ───────────────────────────────────────────────────────────

    def _fixture_names(self) -> list[str]:
        return sorted(p.name for p in _FIXTURE_DIR.glob("*.chord"))

    def _lower(self, name: str):
        ast = parse_chord_file(str(_FIXTURE_DIR / name))
        return ast, IRBuilder().build_file_ir(ast)

    def _references_in(self, ir) -> list[tuple[str, ...]]:
        found: list[tuple[str, ...]] = []

        def walk(obj) -> None:
            if isinstance(obj, ReferenceIR):
                found.append(tuple(obj.path))
            elif isinstance(obj, InterpolationIR):
                walk(obj.reference)
            elif isinstance(obj, InterpolatedStringIR):
                for part in obj.parts:
                    walk(part)
            elif isinstance(obj, Mapping):
                for value in obj.values():
                    walk(value)
            elif isinstance(obj, (list, tuple)):
                for item in obj:
                    walk(item)
            elif hasattr(obj, "__dataclass_fields__"):
                for field in obj.__dataclass_fields__:
                    walk(getattr(obj, field))

        walk(ir)
        return found

    def _context(self) -> PersonaRuntimeContext:
        return PersonaRuntimeContext(
            persona_id="Persona@Test",
            correlation_id="corr-fb",
            governance_profile_id="gov-default",
            capability_profile=CapabilityProfile(tools=(), providers=("probe",), memory_scopes=("notes",)),
            provider_registry_ref="providers:v1",
            randomness_seed="seed-fb",
            runtime_clock=RuntimeClock(logical_time=0),
            trace_id="trace-fb",
            initial_payload={},
            governance_metadata={},
            provider_bindings={},
        )

    def _stage_from_fixture(self, name: str, *, stage_id: str | None = None) -> ExecutableStage:
        """Lower a fixture and adapt its greet consumer stage to a runtime stage.

        Marker-bearing arguments are re-rendered as authored marker text — the
        same byte-for-byte form production lowering carries to invocation
        arguments — so the executor resolution locus sees the authored
        ``joins.`` reference exactly as the parallel lowering would deliver it.
        """
        _, ir = self._lower(name)
        scena = next(iter(ir.scenas.values()))
        stage_ir = next(
            s
            for s in scena.stages.values()
            if s.invocations and (stage_id is None or s.id == stage_id)
        )
        invocations = [
            {"kind": "tool", "target": ir_inv.target, "arguments": self._render_arguments(ir_inv.arguments)}
            for ir_inv in stage_ir.invocations
        ]
        return ExecutableStage(
            stage_id=stage_ir.id,
            stage_kind="tool",
            payload={
                "tool_ids": [ir_inv.target for ir_inv in stage_ir.invocations],
                "provider_id": "probe",
                "invocations": invocations,
            },
        )

    def _render_arguments(self, arguments: Mapping) -> dict:
        return {name: self._render_value(value) for name, value in arguments.items()}

    def _render_value(self, value_ir) -> object:
        if isinstance(value_ir, InterpolatedStringIR):
            return "".join(self._render_part(part) for part in value_ir.parts)
        if isinstance(value_ir, ReferenceIR):
            return "${" + ".".join(value_ir.path) + "}"
        if isinstance(value_ir, str):
            return value_ir
        return getattr(value_ir, "value", value_ir)

    def _render_part(self, part) -> str:
        if isinstance(part, ReferenceIR):
            return "${" + ".".join(part.path) + "}"
        if isinstance(part, InterpolationIR):
            return "${" + ".".join(part.reference.path) + "}"
        return str(part)

    def _run_fixture_stage(self, name: str, *, state: RuntimeState, stage_id: str | None = None):
        stage = self._stage_from_fixture(name, stage_id=stage_id)
        invoker = _RecordingToolInvoker()
        executor = DefaultStageExecutor(invoker, _RecordingMemoryAdapter(), _RecordingPredicateEvaluator())
        plan = ExecutablePlan(
            entry_stage_id=stage.stage_id,
            stages_by_id={stage.stage_id: stage},
            transition_graph={stage.stage_id: ()},
            stage_policies={},
            tool_policies={"greet": ToolPolicy(tool_id="greet", allowed=True)},
        )
        result = executor.execute(self._context(), plan, state, stage.stage_id)
        return result, invoker

    @staticmethod
    def _join_record(
        join_id: str,
        *,
        strategy: str,
        decision_kind: str,
        winner_pid: str | None,
        eligible: list[str],
        selected: dict,
    ) -> dict:
        return {
            "join_id": join_id,
            "plan_stage_id": "stage_Fan",
            "strategy": strategy,
            "decision_kind": decision_kind,
            "stage_status": "success",
            "winner_pid": winner_pid,
            "eligible_participants": eligible,
            "selected": selected,
            "evidence": {},
        }

    # ── FB-AC-01 / FB-AC-02 / FB-AC-03 / FB-AC-05 ─────────────────────────

    def test_fb_ac_01_02_03_05_all_fixtures_parse_lower_and_preserve_references(self) -> None:
        names = self._fixture_names()
        # FB-AC-05: exact file set — no intended fixture silently skipped.
        self.assertEqual(
            names,
            sorted(_EXPECTED_REFERENCES),
            "fixture corpus must contain exactly the four required FB fixtures",
        )
        for name in names:
            with self.subTest(fixture=name):
                ast, ir = self._lower(name)  # FB-AC-01 + FB-AC-02
                self.assertIsNotNone(ast)
                self.assertIsNotNone(ir)
                expected = _EXPECTED_REFERENCES[name]
                if expected:
                    # FB-AC-03: authored reference paths survive lowering.
                    actual = set(self._references_in(ir))
                    for path in expected:
                        self.assertIn(path, actual, f"{name}: reference {path} must survive lowering")

    # ── FB-AC-04 ──────────────────────────────────────────────────────────

    def test_fb_ac_04_sanity_checker_discovers_every_fixture(self) -> None:
        checker = ChordSanityChecker()
        checker.check_directory(_FIXTURE_DIR)
        summary = checker.get_summary()
        self.assertEqual(summary.files_failed, 0, checker.format_human_readable())
        self.assertEqual(summary.files_passed, len(_EXPECTED_REFERENCES))

    # ── fixture-linked runtime behaviour ──────────────────────────────────

    def test_fb01_any_winner_reference_resolves_winner_identity(self) -> None:
        # ANY join: winner B (0.2s, index 1). ``joins.Fan.winner`` resolves to
        # the author-facing winning participant identity — never an internal
        # runtime key, and never a failed participant value.
        state = RuntimeState(current_stage_id="Greet")
        state.accumulated_outputs[WS3B_JOIN_RESULTS_KEY] = {
            "Fan": self._join_record(
                "Fan",
                strategy="any",
                decision_kind="winner",
                winner_pid="delayed_echo#1",
                eligible=["delayed_echo#1"],
                selected={"delayed_echo#1": {"delayed_echo#1": {"output_text": "B"}}},
            )
        }
        result, invoker = self._run_fixture_stage("fb01_any_winner_reference.chord", state=state)
        self.assertEqual(result.status, "success")
        self.assertEqual(invoker.requests[0].arguments["value"], "delayed_echo#1")

    def test_fb02_quorum_selected_results_both_accessible(self) -> None:
        # QUORUM(2): B (#1) and C (#2) are the eligible quorum members; the
        # late participant A (#0) is evidence-only and not addressable.
        state = RuntimeState(current_stage_id="GreetB")
        state.accumulated_outputs[WS3B_JOIN_RESULTS_KEY] = {
            "Fan": self._join_record(
                "Fan",
                strategy="quorum",
                decision_kind="complete",
                winner_pid=None,
                eligible=["delayed_echo#1", "delayed_echo#2"],
                selected={
                    "delayed_echo#1": {"delayed_echo#1": {"output_text": "B"}},
                    "delayed_echo#2": {"delayed_echo#2": {"output_text": "C"}},
                },
            )
        }
        result, invoker = self._run_fixture_stage("fb02_quorum_selected_results.chord", state=state, stage_id="greetb__1")
        self.assertEqual(result.status, "success")
        self.assertEqual(invoker.requests[0].arguments["value"], "B")


        result, invoker = self._run_fixture_stage("fb02_quorum_selected_results.chord", state=state, stage_id="greetc__2")
        self.assertEqual(result.status, "success")
        self.assertEqual(invoker.requests[0].arguments["value"], "C")

        # The excluded late participant cannot be addressed through the same root.
        state_late = RuntimeState(current_stage_id="GreetB")
        state_late.accumulated_outputs[WS3B_JOIN_RESULTS_KEY] = {
            "Fan": self._join_record(
                "Fan",
                strategy="quorum",
                decision_kind="complete",
                winner_pid=None,
                eligible=["delayed_echo#1", "delayed_echo#2"],
                selected={
                    "delayed_echo#1": {"delayed_echo#1": {"output_text": "B"}},
                    "delayed_echo#2": {"delayed_echo#2": {"output_text": "C"}},
                },
            )
        }
        _, ir = self._lower("fb02_quorum_selected_results.chord")
        # Author-facing request for the excluded participant is refused loudly:
        # exercised executably by test_nb_04 / test_c8b_07 in the WS3-B suite
        # (see test_fb_ac_06 below); here we confirm the fixture corpus itself
        # never references the excluded participant.
        for path in self._references_in(ir):
            self.assertNotIn("delayed_echo#0", " ".join(path))

    def test_fb03_participant_qualified_reference_resolves_actual_value(self) -> None:
        # ALL join: every participant eligible; C's echoed identifier "C" is
        # consumed by the later greet stage through the qualified form.
        state = RuntimeState(current_stage_id="Greet")
        state.accumulated_outputs[WS3B_JOIN_RESULTS_KEY] = {
            "Fan": self._join_record(
                "Fan",
                strategy="all",
                decision_kind="complete",
                winner_pid=None,
                eligible=["delayed_echo#0", "delayed_echo#1", "delayed_echo#2"],
                selected={
                    "delayed_echo#0": {"delayed_echo#0": {"output_text": "A"}},
                    "delayed_echo#1": {"delayed_echo#1": {"output_text": "B"}},
                    "delayed_echo#2": {"delayed_echo#2": {"output_text": "C"}},
                },
            )
        }
        result, invoker = self._run_fixture_stage("fb03_participant_qualified_reference.chord", state=state)
        self.assertEqual(result.status, "success")
        self.assertEqual(invoker.requests[0].arguments["value"], "C")

    def test_fb04_join_to_tool_handoff_passes_resolved_value(self) -> None:
        # The ANY winner's actual echoed identifier "B" reaches the greet
        # invocation — never a marker or an internal runtime key.
        state = RuntimeState(current_stage_id="Greet")
        state.accumulated_outputs[WS3B_JOIN_RESULTS_KEY] = {
            "Fan": self._join_record(
                "Fan",
                strategy="any",
                decision_kind="winner",
                winner_pid="delayed_echo#1",
                eligible=["delayed_echo#1"],
                selected={"delayed_echo#1": {"delayed_echo#1": {"output_text": "B"}}},
            )
        }
        result, invoker = self._run_fixture_stage("fb04_join_to_tool_handoff.chord", state=state)
        self.assertEqual(result.status, "success")
        self.assertEqual(invoker.requests[0].arguments["value"], "B")

    def test_fb_missing_participant_reference_fails_before_execution(self) -> None:
        # Fixture-level negative: the ratified traversal form against a join
        # whose eligible population does not contain the requested participant
        # fails explicitly before the dependent invocation executes.
        state = RuntimeState(current_stage_id="Greet")
        state.accumulated_outputs[WS3B_JOIN_RESULTS_KEY] = {
            "Fan": self._join_record(
                "Fan",
                strategy="any",
                decision_kind="winner",
                winner_pid="delayed_echo#1",
                eligible=["delayed_echo#1"],
                selected={"delayed_echo#1": {"delayed_echo#1": {"output_text": "B"}}},
            )
        }
        stage = ExecutableStage(
            stage_id="Greet",
            stage_kind="tool",
            payload={
                "tool_ids": ["greet"],
                "provider_id": "probe",
                "invocations": [{
                    "kind": "tool",
                    "target": "greet",
                    "arguments": {"value": "${joins.Fan.participants.delayed_echo#0.delayed_echo#0.output_text}"},
                }],
            },
        )
        invoker = _RecordingToolInvoker()
        executor = DefaultStageExecutor(invoker, _RecordingMemoryAdapter(), _RecordingPredicateEvaluator())
        plan = ExecutablePlan(
            entry_stage_id="Greet",
            stages_by_id={"Greet": stage},
            transition_graph={"Greet": ()},
            stage_policies={},
            tool_policies={"greet": ToolPolicy(tool_id="greet", allowed=True)},
        )
        result = executor.execute(self._context(), plan, state, "Greet")
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.reference.unknown_participant")
        self.assertEqual(invoker.requests, [], "dependent invocation must not execute")

    # ── FB-AC-06 / FB-AC-07 / FB-AC-08 ────────────────────────────────────

    def test_fb_ac_06_runtime_negatives_have_executable_tests(self) -> None:
        ws3b_suite = (_PROJECT_ROOT / "tests" / "unit" / "test_ws3b_join_result_binding.py").read_text()
        required_tests = (
            # Unknown join ID (NB-01).
            "test_nb_01_unknown_join_id_fails_loudly",
            # Unknown participant / missing result (NB-02 / C8B-07).
            "test_c8b_07_missing_participant_result_explicit_failure",
            # Failed participant value requested (NB-03).
            "test_nb_03_failed_participant_value_requested_is_refused",
            # Abandoned participant requested (NB-04).
            "test_nb_04_abandoned_participant_not_exposed",
            # Late result requested (NB-05).
            "test_nb_05_late_result_requested_never_mutates_selection",
            # Ambiguous unqualified reference (NB-06).
            "test_nb_06_bare_join_reference_refused",
            # Reserved runtime key requested (NB-07).
            "test_nb_07_reserved_key_through_joins_refused",
            # Missing governance context (NB-08).
            "test_nb_08_malformed_binding_permissions_fail_closed",
            # Join result unavailable before completion (NB-10).
            "test_nb_10_join_unavailable_before_parallel_stage_runs",
            # Prohibited joins root (C8B-10).
            "test_c8b_10_governance_prohibits_joins_root",
        )
        for test_name in required_tests:
            self.assertIn(f"def {test_name}", ws3b_suite, f"runtime-negative test {test_name} must exist")
        # NB-09 (aggregate-body tool invocation refusal) is preserved
        # pre-existing behaviour, excluded from WS3-B modification; its
        # executable refusal coverage lives in the C-7a aggregate suite.
        c7a_suite = (_PROJECT_ROOT / "tests" / "unit" / "test_c7a_named_aggregate.py").read_text()
        self.assertIn("def test_c7a_11_body_never_executes_on_invalid_named", c7a_suite)

    def test_fb_ac_07_system_probe_evidence_remains_linked(self) -> None:
        sp_suite = (_PROJECT_ROOT / "tests" / "unit" / "test_ws3b_system_probe_sp_b.py").read_text()
        for marker in (
            "test_sp_b1_all_join_all_eligible_results_available",
            "test_sp_b2_any_join_selected_result_available",
            "test_sp_b3_quorum_selected_population_available",
            "test_sp_b4_late_participant_reference_refused_before_subprocess",
            "test_sp_b5_join_to_tool_handoff_passes_selected_identifier",
            "delayed_echo",
            "probe@0.1.0",
        ):
            self.assertIn(marker, sp_suite)

    def test_fb_ac_08_no_grammar_or_parser_change(self) -> None:
        # The generated parser is an XM8-pinned surface whose current digest is
        # recorded in the interim ledger (Row 4). Equality here asserts no NEW
        # parser change since the last authorised baseline. Baseline moved
        # 2026-12-15 under AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-OUTPUT-
        # ARCHITECTURE-DETERMINATION-01 §5 (authorised Option B Scena-level
        # outputs grammar production + canonical rebuild sequence; AST
        # behaviour preserved). Prior WS3-A baseline was 9d5ba6c2….
        # Baseline moved 2026-12-17 under AUTHORITY-CHORAIS-MVP-ER-01-WS6C-
        # CERTIFIED-IMPLEMENTATION-AND-MILESTONE-EXECUTION-COMMISSION-01 §4.1
        # (M1 authorised stage-member alias suffix; parser regenerated via
        # scripts/rebuild_chord_parser.sh). Prior WS3-D baseline was dbaaa60f….
        # Baseline moved under AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-CONSOLIDATED-
        # LANGUAGE-IMPLEMENTATION-AND-PARSER-REGENERATION-COMMISSION-02 §6
        # (D2-L1 authorised consolidated grammar regeneration: strategy map key,
        # predicate-filtered uses, let, typed expressions, if/else, literal
        # bracket indexing; regenerated via scripts/rebuild_chord_parser.sh).
        # Prior WS6-C baseline was 720f1177….
        # Baseline moved under AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M1-COMPUTED-
        # INDEXING-IMPLEMENTATION-AND-PARSER-REGENERATION-COMMISSION-01 §6
        # (LE-M1 authorised computed-index grammar: 3-source reconciliation
        # spec/chord.ebnf → generator grammar_text → Chord.g4, strict pinned-
        # ANTLR regeneration via scripts/rebuild_chord_parser.sh; literal
        # ordinal indexing preserved).
        # Baseline moved under AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M2-IMMUTABLE-
        # DEFINE-PUBLICATION-IMPLEMENTATION-AND-ACCEPTANCE-COMMISSION-01 §9
        # (LE-M2 authorised define-publication grammar: 3-source reconciliation
        # spec/chord.ebnf → generator grammar_text → Chord.g4, strict pinned-
        # ANTLR regeneration via scripts/rebuild_chord_parser.sh; let
        # semantics preserved byte-identically).
        # Baseline moved under AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M3-BOUNDED-
        # ITERATION-AND-WITH-REALISATION-IMPLEMENTATION-COMMISSION-01 §19
        # (LE-M3 authorised for-each/with grammar: 3-source reconciliation
        # spec/chord.ebnf → generator grammar_text → Chord.g4, strict pinned-
        # ANTLR regeneration via scripts/rebuild_chord_parser.sh; let and
        # define semantics preserved byte-identically).
        # Baseline moved under AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M4-AUTHORED-
        # ERROR-STAGE-AND-ON-ERROR-INTEGRATION-COMMISSION-01 §21 (LE-M4
        # authorised authored ERROR-stage anchor grammar: 3-source
        # reconciliation spec/chord.ebnf -> generator grammar_text ->
        # Chord.g4, strict pinned-ANTLR regeneration via
        # scripts/rebuild_chord_parser.sh; let/define/for-each/with
        # semantics preserved byte-identically).
        import hashlib

        parser_path = _PROJECT_ROOT / "chord" / "parser" / "generated" / "ChordParser.py"
        digest = hashlib.sha256(parser_path.read_bytes()).hexdigest()
        self.assertEqual(
            digest,
            "8602cb31eb6f383f4f734b89f80a4a69ea44cb621c346ee90621509b6e374ae4",
            "the pinned generated parser must remain unchanged since the WS-LE LE-M4 authored-error-stage regeneration",
        )


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
