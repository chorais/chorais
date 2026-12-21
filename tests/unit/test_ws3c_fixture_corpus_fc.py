"""WS3-C fixture-corpus conformance (FC fixtures, FC-AC-01..08).

Implements the mandatory fixture gate of
AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-INTERPOLATOR-REALISATION-01 §11.

Fixtures: tests/fixtures/runtime/ws3c/fc0[1-6]_*.chord

Coverage:
- FC-AC-01 every positive fixture parses.
- FC-AC-02 every positive fixture lowers successfully.
- FC-AC-03 authored reference paths survive lowering as structured IR
  (with the authored filter chain carried on the interpolation).
- FC-AC-04 every fixture is discovered by the chord-sanity checker.
- FC-AC-05 no intended fixture is silently skipped (exact file-set assertion).
- FC-AC-06 runtime-negative scenarios map to executable tests (WS3-C suite).
- FC-AC-07 System Probe execution evidence remains linked (SP-C suite).
- FC-AC-08 no grammar or parser change occurs (pinned parser digest unchanged
  since the WS3-A implementation baseline recorded in the interim XM8 ledger).

The accepted syntax convention is mirrored from the WS3-B corpus suite:
marker-bearing arguments are re-rendered as authored marker text (filters in
pipe form, byte-mirrored with the production renderers) so the executor
resolution locus sees the authored transformation chain exactly as lowering
would deliver it. fc06 is a RUNTIME negative: it parses and lowers (it is not
a parser negative) and must fail explicitly at execution before the dependent
tool invocation.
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
_FIXTURE_DIR = _PROJECT_ROOT / "tests" / "fixtures" / "runtime" / "ws3c"

# FC-AC-03: authored reference paths that must survive lowering per fixture.
_EXPECTED_REFERENCES: dict[str, tuple[tuple[str, ...], ...]] = {
    "fc01_input_reference_transform.chord": (("inputs", "query"),),
    "fc02_chained_transformations.chord": (("inputs", "query"),),
    "fc03_typed_transformation.chord": (("inputs", "query"),),
    "fc04_stage_output_transform.chord": (
        ("stages", "Echo", "delayed_echo", "output_text"),
    ),
    "fc05_join_result_transform.chord": (
        ("joins", "Fan", "participants", "delayed_echo#1", "delayed_echo#1", "output_text"),
    ),
    "fc06_runtime_negative_join_type.chord": (("inputs", "query"),),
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


class WS3CFixtureCorpusFCTest(unittest.TestCase):
    """FC-AC-01..08 conformance plus fixture-linked runtime behaviour."""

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

    def _filters_in(self, ir) -> dict[tuple[str, ...], list[tuple[str, int]]]:
        """Authored filter chains that must survive lowering, keyed by reference."""
        found: dict[tuple[str, ...], list[tuple[str, int]]] = {}

        def walk(obj) -> None:
            if isinstance(obj, InterpolationIR):
                ref = tuple(obj.reference.path)
                found.setdefault(ref, []).extend(
                    (fc.name, len(fc.args)) for fc in (obj.filters or [])
                )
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

    def _context(self, *, initial_payload: dict | None = None) -> PersonaRuntimeContext:
        return PersonaRuntimeContext(
            persona_id="Persona@Test",
            correlation_id="corr-fc",
            governance_profile_id="gov-default",
            capability_profile=CapabilityProfile(tools=(), providers=("probe",), memory_scopes=("notes",)),
            provider_registry_ref="providers:v1",
            randomness_seed="seed-fc",
            runtime_clock=RuntimeClock(logical_time=0),
            trace_id="trace-fc",
            initial_payload=initial_payload if initial_payload is not None else {},
            governance_metadata={},
            provider_bindings={},
        )

    def _stage_from_fixture(self, name: str, *, stage_id: str | None = None) -> ExecutableStage:
        """Lower a fixture and adapt its greet consumer stage to a runtime stage.

        Marker-bearing arguments are re-rendered as authored marker text — the
        same byte-for-byte form production lowering carries to invocation
        arguments — so the executor resolution locus sees the authored
        transformation chain exactly as the parallel lowering would deliver it.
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
            rendered = "${" + ".".join(part.reference.path)
            for filter_call in part.filters or []:
                rendered += " | " + self._render_filter_call(filter_call)
            return rendered + "}"
        return str(part)

    @staticmethod
    def _render_filter_call(filter_call) -> str:
        # Byte-mirror of the production renderers (chorais/scena/ast.py,
        # chorais/runtime/hydration.py): strings and numbers via repr,
        # booleans as true/false, absence as null, args joined with ",".
        arguments = getattr(filter_call, "args", None) or []
        if not arguments:
            return str(filter_call.name)
        rendered_args = ",".join(WS3CFixtureCorpusFCTest._render_filter_argument(a) for a in arguments)
        return f"{filter_call.name}({rendered_args})"

    @staticmethod
    def _render_filter_argument(argument) -> str:
        from chord.ir.types import NullIR

        if isinstance(argument, NullIR):
            return "null"
        value = getattr(argument, "value", argument)
        if isinstance(value, bool):
            return "true" if value else "false"
        return repr(value)

    def _run_fixture_stage(
        self,
        name: str,
        *,
        state: RuntimeState | None = None,
        initial_payload: dict | None = None,
        stage_id: str | None = None,
    ):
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
        if state is None:
            state = RuntimeState(current_stage_id=stage.stage_id)
        result = executor.execute(
            self._context(initial_payload=initial_payload), plan, state, stage.stage_id
        )
        return result, invoker

    def _resolved_metadata(self, result) -> dict:
        resolved = [e for e in result.events if e["event_kind"] == "binding_resolved"]
        self.assertEqual(len(resolved), 1)
        return resolved[0]["metadata"]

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

    # ── FC-AC-01 / FC-AC-02 / FC-AC-03 / FC-AC-05 ─────────────────────────

    def test_fc_ac_01_02_03_05_all_fixtures_parse_lower_and_preserve_references(self) -> None:
        names = self._fixture_names()
        # FC-AC-05: exact file set — no intended fixture silently skipped.
        self.assertEqual(
            names,
            sorted(_EXPECTED_REFERENCES),
            "fixture corpus must contain exactly the six required FC fixtures",
        )
        for name in names:
            with self.subTest(fixture=name):
                ast, ir = self._lower(name)  # FC-AC-01 + FC-AC-02
                self.assertIsNotNone(ast)
                self.assertIsNotNone(ir)
                expected = _EXPECTED_REFERENCES[name]
                actual = set(self._references_in(ir))
                for path in expected:
                    # FC-AC-03: authored reference paths survive lowering.
                    self.assertIn(path, actual, f"{name}: reference {path} must survive lowering")
                # FC-AC-03 (chains): authored filter chains survive lowering
                # on the interpolation that carries the reference.
                chains = self._filters_in(ir)
                for path in expected:
                    self.assertIn(path, chains, f"{name}: filter chain must survive lowering")
                    self.assertGreaterEqual(len(chains[path]), 1, f"{name}: chain must be non-empty")

    # ── FC-AC-04 ──────────────────────────────────────────────────────────

    def test_fc_ac_04_sanity_checker_discovers_every_fixture(self) -> None:
        checker = ChordSanityChecker()
        checker.check_directory(_FIXTURE_DIR)
        summary = checker.get_summary()
        self.assertEqual(summary.files_failed, 0, checker.format_human_readable())
        self.assertEqual(summary.files_passed, len(_EXPECTED_REFERENCES))

    # ── fixture-linked runtime behaviour ──────────────────────────────────

    def test_fc01_input_reference_transform_delivers_transformed_value(self) -> None:
        # FC-01: the composition input resolves through the WS3-A contract
        # and the upper transformation applies before the tool invocation.
        result, invoker = self._run_fixture_stage(
            "fc01_input_reference_transform.chord", initial_payload={"query": "calum"}
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(invoker.requests[0].arguments["value"], "CALUM")
        metadata = self._resolved_metadata(result)
        self.assertEqual(metadata["reference"], "inputs.query")
        self.assertEqual(metadata["authored_marker"], "${inputs.query | upper}")
        self.assertEqual(metadata["transformation"]["output_type"], "str")

    def test_fc02_chained_transformations_apply_in_authored_order(self) -> None:
        # FC-02: trim then upper, declared order, single resolved value.
        result, invoker = self._run_fixture_stage(
            "fc02_chained_transformations.chord", initial_payload={"query": "  calum  "}
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(invoker.requests[0].arguments["value"], "CALUM")
        metadata = self._resolved_metadata(result)
        self.assertEqual(metadata["authored_marker"], "${inputs.query | trim | upper}")
        self.assertEqual(
            [f["name"] for f in metadata["transformation"]["filters"]],
            ["trim", "upper"],
        )

    def test_fc03_typed_transformation_carries_resulting_type(self) -> None:
        # FC-03: length produces an int (5) which is carried to the tool
        # argument with its type recorded in provenance.
        result, invoker = self._run_fixture_stage(
            "fc03_typed_transformation.chord", initial_payload={"query": "calum"}
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(invoker.requests[0].arguments["value"], 5)
        self.assertIsInstance(invoker.requests[0].arguments["value"], int)
        metadata = self._resolved_metadata(result)
        self.assertEqual(metadata["transformation"]["output_type"], "int")

    def test_fc04_stage_output_transform_maps_authored_identity(self) -> None:
        # FC-04: authored stage identity Echo maps to runtime plan identity
        # stage_Echo (RC-WS3A-1 mapping); the recorded output is transformed
        # before reaching the downstream invocation.
        state = RuntimeState(current_stage_id="greet__1")
        state.accumulated_outputs["stage_Echo"] = {"delayed_echo": {"output_text": "alpha payload"}}
        result, invoker = self._run_fixture_stage(
            "fc04_stage_output_transform.chord", state=state, stage_id="greet__1"
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(invoker.requests[0].arguments["value"], "ALPHA PAYLOAD")
        metadata = self._resolved_metadata(result)
        self.assertEqual(metadata["identity_source"], "authored_stage_mapping")
        self.assertEqual(metadata["transformation"]["output_type"], "str")

    def test_fc05_join_result_transform_preserves_eligibility(self) -> None:
        # FC-05: the ANY-selected eligible participant result (delayed_echo#1
        # wins at 0.2s) is transformed and consumed downstream; eligibility
        # derives from join evidence before any filter executes.
        state = RuntimeState(current_stage_id="greet__1")
        state.accumulated_outputs[WS3B_JOIN_RESULTS_KEY] = {
            "Fan": self._join_record(
                "Fan",
                strategy="any",
                decision_kind="winner",
                winner_pid="delayed_echo#1",
                eligible=["delayed_echo#1"],
                selected={"delayed_echo#1": {"delayed_echo#1": {"output_text": "alpha payload"}}},
            )
        }
        result, invoker = self._run_fixture_stage(
            "fc05_join_result_transform.chord", state=state, stage_id="greet__1"
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(invoker.requests[0].arguments["value"], "ALPHA PAYLOAD")
        metadata = self._resolved_metadata(result)
        self.assertEqual(metadata["root"], "joins")
        self.assertEqual(metadata["join_id"], "Fan")
        self.assertEqual(metadata["transformation"]["output_type"], "str")

    def test_fc06_runtime_negative_join_type_fails_before_execution(self) -> None:
        # FC-06 (runtime negative): join requires a list; the resolved string
        # violates its input contract. The runtime must fail explicitly
        # before the dependent tool invocation executes.
        result, invoker = self._run_fixture_stage(
            "fc06_runtime_negative_join_type.chord", initial_payload={"query": "calum"}
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.interpolation.failed")
        metadata = result.errors[0]["metadata"]
        self.assertEqual(metadata["reference"], "inputs.query")
        self.assertEqual(metadata["authored_marker"], "${inputs.query | join}")
        self.assertEqual(invoker.requests, [], "dependent invocation must not execute")

    # ── FC-AC-06 / FC-AC-07 / FC-AC-08 ────────────────────────────────────

    def test_fc_ac_06_runtime_negatives_have_executable_tests(self) -> None:
        ws3c_suite = (_PROJECT_ROOT / "tests" / "unit" / "test_ws3c_interpolator_realisation.py").read_text()
        required_tests = (
            # Invalid input type for the declared filter (INT-04).
            "test_int_04_invalid_input_type",
            # Missing reference before transformation (INT-05).
            "test_int_05_missing_reference_before_transformation",
            # Attributable transformation failure (INT-06 / FC-06 analogue).
            "test_int_06_transformation_failure_attributable",
            # Unknown interpolator refused (INT-09).
            "test_int_09_unknown_interpolator",
            # Malformed filter expression refused (INT-09).
            "test_int_09_malformed_filter_expression",
            # Invalid transformation arguments (INT-10).
            "test_int_10_invalid_regex_argument",
            # Governance refusal before transformation (INT-14).
            "test_int_14_governance_refusal_before_transformation",
            # Ineligible participant not rescued by a transformation (INT-13).
            "test_int_13_ineligible_participant_not_rescued_by_transformation",
        )
        for test_name in required_tests:
            self.assertIn(f"def {test_name}", ws3c_suite, f"runtime-negative test {test_name} must exist")

    def test_fc_ac_07_system_probe_evidence_remains_linked(self) -> None:
        sp_suite = (_PROJECT_ROOT / "tests" / "unit" / "test_ws3c_interpolator_realisation.py").read_text()
        for marker in (
            "test_sp_c1_input_transformation_reaches_subprocess",
            "test_sp_c2_stage_output_transformation_reaches_subprocess",
            "test_sp_c3_join_selected_result_transformation",
            "test_sp_c4_chained_transformations_authored_order",
            "test_sp_c5_invalid_transformation_prevents_subprocess",
            "delayed_echo",
            "probe@0.1.0",
        ):
            self.assertIn(marker, sp_suite)

    def test_fc_ac_08_no_grammar_or_parser_change(self) -> None:
        # The generated parser is an XM8-pinned surface (interim ledger
        # Row 4); equality here asserts no NEW parser change since the
        # last authorised baseline. Baseline moved 2026-12-15 under
        # AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-OUTPUT-ARCHITECTURE-
        # DETERMINATION-01 §5 (authorised Option B Scena-level outputs
        # grammar production + canonical rebuild sequence; AST behaviour
        # preserved). Prior WS3-A baseline was 9d5ba6c2….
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
