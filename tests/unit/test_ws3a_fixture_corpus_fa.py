"""WS3-A fixture-corpus conformance (FA-01..FA-08, FA-AC-01..10).

Implements the mandatory fixture-completion gate of
AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-ACCEPTANCE-DISPOSITION-01 §4 (RC-WS3A-5).

Fixtures: tests/fixtures/runtime/ws3a/fa0[1-8]_*.chord

Coverage:
- FA-AC-01 every positive fixture parses.
- FA-AC-02 every positive fixture lowers successfully.
- FA-AC-03 authored reference paths survive lowering as structured IR.
- FA-AC-04 every fixture is discovered by the chord-sanity checker.
- FA-AC-05 no intended fixture is silently skipped (exact file-set assertion).
- FA-AC-06 runtime-negative scenarios map to executable tests (WS3-A suite).
- FA-AC-07 System Probe execution evidence remains linked (SP-A suite).
- FA-AC-08 no grammar or parser change occurs (pinned parser digest unchanged
  since the WS3-A implementation baseline recorded in the interim XM8 ledger).
- FA-AC-09 existing fixture corpus remains green (checker on the wider corpus
  directories the fixtures live in; full-corpus invocation recorded in the
  fixture-completion report).
- FA-AC-10 no accepted fixture is rewritten: the ws3a fixtures are new files;
  existing corpus fixtures are untouched (verified in the completion report).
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
from chorais.runtime.stage_executor import DefaultStageExecutor

_PROJECT_ROOT = Path(__file__).resolve().parents[2]
_FIXTURE_DIR = _PROJECT_ROOT / "tests" / "fixtures" / "runtime" / "ws3a"

# FA-AC-03: authored reference paths that must survive lowering per fixture.
_EXPECTED_REFERENCES: dict[str, tuple[tuple[str, ...], ...]] = {
    "fa01_inputs_reference.chord": (("inputs", "query"),),
    "fa02_stage_output_reference.chord": (("stages", "stage_Echo", "delayed_echo", "output_text"),),
    "fa03_probe_authored_input.chord": (),
    "fa04_chained_execution.chord": (("stages", "stage_Name", "system_name", "output_text"),),
    "fa05_typed_reference.chord": (("inputs", "count"), ("inputs", "user")),
    "fa06_literal_preservation.chord": (),
    "fa07_governance_metadata.chord": (("inputs", "query"),),
    "fa08_error_reference.chord": (("error", "message"),),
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


class WS3AFixtureCorpusFATest(unittest.TestCase):
    """FA-AC-01..10 conformance plus fixture-linked runtime behaviour."""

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

    def _context(self, *, governance_metadata=None, initial_payload=None):
        return PersonaRuntimeContext(
            persona_id="Persona@Test",
            correlation_id="corr-fa",
            governance_profile_id="gov-default",
            capability_profile=CapabilityProfile(tools=(), providers=("probe",), memory_scopes=("notes",)),
            provider_registry_ref="providers:v1",
            randomness_seed="seed-fa",
            runtime_clock=RuntimeClock(logical_time=0),
            trace_id="trace-fa",
            initial_payload=initial_payload if initial_payload is not None else {"query": "Calum"},
            governance_metadata=governance_metadata or {},
            provider_bindings={},
        )

    def _stage_from_fixture(self, name: str, *, tool_target: str | None = None) -> ExecutableStage:
        """Lower a fixture and adapt its tool invocations to a runtime stage.

        Marker-bearing arguments are re-rendered as authored marker text — the
        same byte-for-byte form the v1 lowering pipeline carries to invocation
        arguments (D2 disclosure) — so the executor resolution locus sees the
        authored reference exactly as production lowering would deliver it.

        ``tool_target`` selects the stage whose invocation targets that tool,
        for two-stage fixtures where the consumer stage must be exercised.
        """
        _, ir = self._lower(name)
        scena = next(iter(ir.scenas.values()))
        stage_ir = next(
            s
            for s in scena.stages.values()
            if s.invocations and (tool_target is None or s.invocations[0].target == tool_target)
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

    def _run_fixture_stage(self, name: str, **context_kwargs):
        stage = self._stage_from_fixture(name)
        invoker = _RecordingToolInvoker()
        executor = DefaultStageExecutor(invoker, _RecordingMemoryAdapter(), _RecordingPredicateEvaluator())
        state = RuntimeState(current_stage_id=stage.stage_id)
        plan = ExecutablePlan(
            entry_stage_id=stage.stage_id,
            stages_by_id={stage.stage_id: stage},
            transition_graph={stage.stage_id: ()},
            stage_policies={},
            tool_policies={"greet": ToolPolicy(tool_id="greet", allowed=True)},
        )
        result = executor.execute(self._context(**context_kwargs), plan, state, stage.stage_id)
        return result, invoker

    # ── FA-AC-01 / FA-AC-02 / FA-AC-03 / FA-AC-05 ─────────────────────────

    def test_fa_ac_01_02_03_05_all_fixtures_parse_lower_and_preserve_references(self) -> None:
        names = self._fixture_names()
        # FA-AC-05: exact file set — no intended fixture silently skipped.
        self.assertEqual(
            names,
            sorted(_EXPECTED_REFERENCES),
            "fixture corpus must contain exactly the eight required FA fixtures",
        )
        for name in names:
            with self.subTest(fixture=name):
                ast, ir = self._lower(name)  # FA-AC-01 + FA-AC-02
                self.assertIsNotNone(ast)
                self.assertIsNotNone(ir)
                expected = _EXPECTED_REFERENCES[name]
                if expected:
                    # FA-AC-03: authored reference paths survive lowering.
                    actual = set(self._references_in(ir))
                    for path in expected:
                        self.assertIn(path, actual, f"{name}: reference {path} must survive lowering")

    def test_fa_ac_03_literal_fixture_has_no_reference_ir(self) -> None:
        # FA-06 authored literal must not be represented as a ReferenceIR.
        _, ir = self._lower("fa06_literal_preservation.chord")
        self.assertEqual(self._references_in(ir), [])
        scena = next(iter(ir.scenas.values()))
        argument_value = next(iter(next(iter(scena.stages.values())).invocations[0].arguments.values())).value
        self.assertEqual(argument_value, "Hello $5 and {x} stays")

    # ── FA-AC-04 ──────────────────────────────────────────────────────────

    def test_fa_ac_04_sanity_checker_discovers_every_fixture(self) -> None:
        checker = ChordSanityChecker()
        checker.check_directory(_FIXTURE_DIR)
        summary = checker.get_summary()
        self.assertEqual(summary.files_failed, 0, checker.format_human_readable())
        self.assertEqual(summary.files_passed, len(_EXPECTED_REFERENCES))

    # ── fixture-linked runtime behaviour ──────────────────────────────────

    def test_fa01_inputs_reference_resolves_for_tool(self) -> None:
        result, invoker = self._run_fixture_stage("fa01_inputs_reference.chord")
        self.assertEqual(result.status, "success")
        self.assertEqual(invoker.requests[0].arguments["value"], "Calum")

    def test_fa02_stage_output_reference_resolves_for_later_stage(self) -> None:
        stage = self._stage_from_fixture("fa02_stage_output_reference.chord", tool_target="greet")
        invoker = _RecordingToolInvoker()
        executor = DefaultStageExecutor(invoker, _RecordingMemoryAdapter(), _RecordingPredicateEvaluator())
        state = RuntimeState(current_stage_id=stage.stage_id)
        state.accumulated_outputs["stage_Echo"] = {"delayed_echo": {"output_text": "fa02-producer"}}
        plan = ExecutablePlan(
            entry_stage_id=stage.stage_id,
            stages_by_id={stage.stage_id: stage},
            transition_graph={stage.stage_id: ()},
            stage_policies={},
            tool_policies={"greet": ToolPolicy(tool_id="greet", allowed=True)},
        )
        result = executor.execute(self._context(), plan, state, stage.stage_id)
        self.assertEqual(result.status, "success")
        self.assertEqual(invoker.requests[0].arguments["value"], "fa02-producer")

    def test_fa03_probe_authored_input_stays_literal(self) -> None:
        result, invoker = self._run_fixture_stage("fa03_probe_authored_input.chord")
        self.assertEqual(result.status, "success")
        self.assertEqual(invoker.requests[0].arguments["value"], "Calum")

    def test_fa04_chained_execution_resolves_producer_output(self) -> None:
        stage = self._stage_from_fixture("fa04_chained_execution.chord", tool_target="greet")
        invoker = _RecordingToolInvoker()
        executor = DefaultStageExecutor(invoker, _RecordingMemoryAdapter(), _RecordingPredicateEvaluator())
        state = RuntimeState(current_stage_id=stage.stage_id)
        state.accumulated_outputs["stage_Name"] = {"system_name": {"output_text": "Darwin"}}
        plan = ExecutablePlan(
            entry_stage_id=stage.stage_id,
            stages_by_id={stage.stage_id: stage},
            transition_graph={stage.stage_id: ()},
            stage_policies={},
            tool_policies={"greet": ToolPolicy(tool_id="greet", allowed=True)},
        )
        result = executor.execute(self._context(), plan, state, stage.stage_id)
        self.assertEqual(result.status, "success")
        self.assertEqual(invoker.requests[0].arguments["value"], "Darwin")

    def test_fa05_typed_reference_preserves_bound_type(self) -> None:
        stage = self._stage_from_fixture("fa05_typed_reference.chord")
        invoker = _RecordingToolInvoker()
        executor = DefaultStageExecutor(invoker, _RecordingMemoryAdapter(), _RecordingPredicateEvaluator())
        state = RuntimeState(current_stage_id=stage.stage_id)
        plan = ExecutablePlan(
            entry_stage_id=stage.stage_id,
            stages_by_id={stage.stage_id: stage},
            transition_graph={stage.stage_id: ()},
            stage_policies={},
            tool_policies={"greet": ToolPolicy(tool_id="greet", allowed=True)},
        )
        context = self._context(initial_payload={"count": 42, "user": {"name": "Dave"}})
        result = executor.execute(context, plan, state, stage.stage_id)
        self.assertEqual(result.status, "success")
        self.assertEqual(invoker.requests[0].arguments["value"], 42)
        self.assertIsInstance(invoker.requests[0].arguments["value"], int)
        self.assertEqual(invoker.requests[1].arguments["value"], {"name": "Dave"})

    def test_fa06_literal_reaches_runtime_unchanged(self) -> None:
        result, invoker = self._run_fixture_stage("fa06_literal_preservation.chord")
        self.assertEqual(result.status, "success")
        self.assertEqual(invoker.requests[0].arguments["value"], "Hello $5 and {x} stays")

    def test_fa07_governance_prohibited_root_refuses_and_default_open_resolves(self) -> None:
        # Prohibited: binding_root_permissions via the existing governance channel.
        result, invoker = self._run_fixture_stage(
            "fa07_governance_metadata.chord",
            governance_metadata={"binding_root_permissions": {"inputs": False}},
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "runtime.policy.binding_reference_prohibited")
        self.assertEqual(invoker.requests, [], "dependent invocation must not execute")
        # Default-open (absent declaration) resolves.
        result, invoker = self._run_fixture_stage("fa07_governance_metadata.chord")
        self.assertEqual(result.status, "success")
        self.assertEqual(invoker.requests[0].arguments["value"], "Calum")

    def test_fa08_error_reference_resolves_in_authorised_context(self) -> None:
        stage = self._stage_from_fixture("fa08_error_reference.chord")
        invoker = _RecordingToolInvoker()
        executor = DefaultStageExecutor(invoker, _RecordingMemoryAdapter(), _RecordingPredicateEvaluator())
        state = RuntimeState(current_stage_id=stage.stage_id)
        state.accumulated_outputs["__last_error__"] = {"message": "boom"}
        plan = ExecutablePlan(
            entry_stage_id=stage.stage_id,
            stages_by_id={stage.stage_id: stage},
            transition_graph={stage.stage_id: ()},
            stage_policies={},
            tool_policies={"greet": ToolPolicy(tool_id="greet", allowed=True)},
        )
        result = executor.execute(self._context(), plan, state, stage.stage_id)
        self.assertEqual(result.status, "success")
        self.assertEqual(invoker.requests[0].arguments["value"], "boom")
        # Absent error information is an explicit absence, not an empty value.
        result, invoker = self._run_fixture_stage("fa08_error_reference.chord")
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.reference.unresolved_path")

    # ── FA-AC-06 / FA-AC-07 / FA-AC-08 ────────────────────────────────────

    def test_fa_ac_06_runtime_negatives_have_executable_tests(self) -> None:
        ws3a_suite = (_PROJECT_ROOT / "tests" / "unit" / "test_ws3a_binding_realisation.py").read_text()
        required_tests = (
            # Unknown reference root.
            "test_unknown_root_fails_with_supported_vocabulary",
            # Missing reference path.
            "test_c8a_02_unknown_reference_fails_before_execution",
            # Prohibited binding access.
            "test_c8a_08_prohibited_reference_refused_by_governance",
            # Missing governance context (fail closed on malformed metadata).
            "test_gov1_08_malformed_permissions_fail_closed",
            # Reserved internal key access.
            "test_gov1_03_reserved_keys_not_author_accessible",
            # Reference failure before tool execution.
            "test_gov1_04_refusal_prevents_dependent_invocation",
        )
        for test_name in required_tests:
            self.assertIn(f"def {test_name}", ws3a_suite, f"runtime-negative test {test_name} must exist")

    def test_fa_ac_07_system_probe_evidence_remains_linked(self) -> None:
        sp_suite = (_PROJECT_ROOT / "tests" / "unit" / "test_ws3a_system_probe_sp_a.py").read_text()
        for marker in ("test_sp_a1_hosted_input_reaches_subprocess", "greet", "system_name", "probe@0.1.0"):
            self.assertIn(marker, sp_suite)

    def test_fa_ac_08_no_grammar_or_parser_change(self) -> None:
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
