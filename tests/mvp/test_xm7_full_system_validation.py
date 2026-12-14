from __future__ import annotations

import io
import json
import tempfile
import unittest
import warnings
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

from chord.bootstrap.run_chord import (
    _build_executable_plan,
    _to_persona_runtime_context,
    run_chord_source,
)
from chord.bootstrap.chord_to_scena import chord_to_scena
from chord.cli import main as chord_cli_main
from chord.emitter import emit_chorus_developer, emit_scena_developer
from chord.errors import (
    ChordIRError,
    ChordParseError,
    ChordRuntimeError,
    ChordScenaValidationError,
)
from chord.ir.builder import IRBuilder
from chord.ir.effective_builder import EffectiveIRBuilder
from chord.ir.types import AssemblyRefIR, ChorusIR, RunChorusIR, ScenaIR
from chord.parser.ast import parse_chord_text
from chord.stdlib.loader import StandardLibrary, discover_standard_library
from chorais.execution.admission import RuntimeRegistryHubBuilder
from chorais.execution.factory import ExecutionEngineFactory
from chorais.execution.mock_engine import MockExecutionEngine, MockProviderRegistry
from chorais.execution.registry import ProviderRegistry
from chorais.execution.sync_engine import SyncExecutionEngine
from chorais.runtime.context_builder import build_runtime_context
from chorais.runtime.runtime_classes import to_canonical_dict
from chorais.runtime.surface_fence import UnsupportedRuntimeSurfaceError
from chorais.scena.ast import ScenaAST
from chorais.scena.canonicalisation.api import canonicalise
from chorais.scena.expansion.api import expand_scena
from chorais.scena.validation.api import validate_scena
from tests.fastlane._fastlane_helpers import digest, run_x8_conformance_report, run_admission_golden_report

ROOT = Path(__file__).resolve().parents[2]
GOLDEN_ROOT = ROOT / "tests" / "golden"
ERROR_ROOT = GOLDEN_ROOT / "errors"
MVP_FIXTURES = ROOT / "tests" / "fixtures" / "mvp"


class _MinimalRegistry(ProviderRegistry):
    def get_backend(self, provider: str):
        raise NotImplementedError()

    def get_persona_payload(self, name: str, version: str) -> dict:
        return {}

    def get_cluster_payload(self, name: str, version: str) -> dict:
        return {}


class _BootstrapRegistry:
    def __init__(self, choruses: dict[str, object]):
        self.choruses = choruses

    def get_chorus(self, key: str) -> object | None:
        return self.choruses.get(key)

    def merged_registry_entries(self) -> dict[str, object]:
        return {}


def _load_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def _load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def _stable(value: object) -> str:
    return json.dumps(value, sort_keys=True, indent=2)


def _build_effective_ir(source: str, *, filename: str) -> object:
    ast = parse_chord_text(source, filename=filename)
    file_ir = IRBuilder().build_file_ir(ast)
    scena_ir = next(iter(file_ir.scenas.values()))
    registry = _BootstrapRegistry(dict(file_ir.choruses))
    return EffectiveIRBuilder(file_ir).build_scena_effective_ir(scena_ir, registry)


def _run_unified_pipeline(source: str, *, filename: str) -> dict[str, object]:
    effective_ir = _build_effective_ir(source, filename=filename)
    scena_ast = ScenaAST.from_effective_ir(effective_ir)
    validated = validate_scena(scena_ast, registry=None)

    hard_errors = [err for err in validated.errors if err.severity == "error"]
    if hard_errors:
        raise AssertionError(f"validation produced hard errors: {[e.code for e in hard_errors]}")

    expanded = expand_scena(validated, registry=None)
    canonical = canonicalise(expanded)
    runtime_context = build_runtime_context(canonical, filename=filename)
    executable_plan = _build_executable_plan(runtime_context, canonical)
    runtime_result = run_chord_source(source, filename=filename)

    return {
        "canonical_scena": to_canonical_dict(canonical),
        "effective_ir": to_canonical_dict(effective_ir),
        "scena_ast": to_canonical_dict(scena_ast),
        "runtime_context": runtime_context.to_dict(),
        "executable_plan": to_canonical_dict(executable_plan),
        "runtime_result": to_canonical_dict(runtime_result),
    }


def _project_artifacts() -> dict[str, object]:
    source_path = GOLDEN_ROOT / "simple" / "input.chord"
    source = _load_text(source_path)
    pipeline = _run_unified_pipeline(source, filename=str(source_path))

    x8 = run_x8_conformance_report()
    _admission_payload, admission_replay, admission_report = run_admission_golden_report()

    return {
        "canonical_scena": {
            "name": pipeline["canonical_scena"]["name"],
            "schema_version": pipeline["canonical_scena"]["schema_version"],
            "stage_ids": [stage["id"] for stage in pipeline["canonical_scena"]["stages"]],
            "transition_count": len(pipeline["canonical_scena"]["transitions"]),
            "hash": pipeline["canonical_scena"]["hash"],
            "fingerprint": digest(pipeline["canonical_scena"]),
        },
        "effective_ir": {
            "name": pipeline["effective_ir"]["name"],
            "version": pipeline["effective_ir"]["version"],
            "entry_stage": pipeline["effective_ir"]["entry_stage"],
            "stage_ids": sorted(pipeline["effective_ir"]["stages"].keys()),
            "profiles": pipeline["effective_ir"]["governance_envelope"]["profiles"],
            "fingerprint": digest(pipeline["effective_ir"]),
        },
        "runtime_context": {
            "scena_id": pipeline["runtime_context"]["scena_id"],
            "initial_stage_id": pipeline["runtime_context"]["initial_stage_id"],
            "stage_ids": sorted(pipeline["runtime_context"]["stage_graph"].keys()),
            "tool_registry_keys": sorted(pipeline["runtime_context"]["tool_registry"].keys()),
            "fingerprint": digest(pipeline["runtime_context"]),
        },
        "executable_plan": {
            "entry_stage_id": pipeline["executable_plan"]["entry_stage_id"],
            "stage_ids": sorted(pipeline["executable_plan"]["stages_by_id"].keys()),
            "transition_graph_keys": sorted(pipeline["executable_plan"]["transition_graph"].keys()),
            "tool_policy_keys": sorted(pipeline["executable_plan"]["tool_policies"].keys()),
            "fingerprint": digest(pipeline["executable_plan"]),
        },
        "runtime_result": {
            "status": pipeline["runtime_result"]["status"],
            "termination_reason": pipeline["runtime_result"]["termination_reason"],
            "final_stage_id": pipeline["runtime_result"]["final_stage_id"],
            "trace_event_count": len(pipeline["runtime_result"]["trace"]),
            "trace_event_kinds": [event["event_kind"] for event in pipeline["runtime_result"]["trace"]],
            "fingerprint": digest(pipeline["runtime_result"]),
        },
        "x8_conformance_report": {
            "section": x8.get("section"),
            "status": x8.get("status"),
            "contract_status": x8.get("contract_status"),
            "summary_hash": x8.get("summary_hash"),
            "fingerprint": digest(x8),
        },
        "admission_replay_log": {
            "decision_count": len(admission_replay.get("enforcement_decisions") or []),
            "diagnostic_count": len(admission_replay.get("enforcement_diagnostics") or []),
            "decision_codes": sorted(
                {item.get("enforcement_code") for item in (admission_replay.get("enforcement_decisions") or [])}
            ),
            "fingerprint": digest(admission_replay),
        },
        "admission_conformance_report": {
            "schema_version": admission_report.get("schema_version"),
            "decision_count": admission_report.get("decision_count"),
            "status": admission_report.get("status"),
            "fingerprint": digest(admission_report),
        },
    }


class TestXM7UnifiedPipeline(unittest.TestCase):
    def test_unified_pipeline_covers_mvp_surface(self) -> None:
        source_path = GOLDEN_ROOT / "simple" / "input.chord"
        source = _load_text(source_path)

        payload = _run_unified_pipeline(source, filename=str(source_path))

        self.assertIn("canonical_scena", payload)
        self.assertIn("effective_ir", payload)
        self.assertIn("scena_ast", payload)
        self.assertIn("runtime_context", payload)
        self.assertIn("executable_plan", payload)
        self.assertIn("runtime_result", payload)

        self.assertEqual(payload["runtime_result"]["status"], "terminated")
        self.assertEqual(payload["runtime_context"]["initial_stage_id"], payload["executable_plan"]["entry_stage_id"])

    def test_golden_pipeline_variants_execute(self) -> None:
        # WS-1 EBC-1 loudness (recorded expectation break, batch I-13 step (e)):
        # golden fixtures with invocation-bearing custom stages now fail
        # loudly instead of silently succeeding.
        #
        # simple/governance: single-stage, no outgoing transitions — the
        # pre-existing no-transitions router path still terminates the run
        # normally (run-level status "terminated" despite the loud stage
        # error recorded in canonical_errors; see batch record limitation).
        no_transition_fixtures = ("simple", "governance")
        for fixture in no_transition_fixtures:
            with self.subTest(fixture=fixture):
                source_path = GOLDEN_ROOT / fixture / "input.chord"
                source = _load_text(source_path)
                result = to_canonical_dict(run_chord_source(source, filename=str(source_path)))
                self.assertEqual(result["status"], "terminated")
                self.assertIn("trace", result)

        # expansions: invocation-bearing stage WITH an outgoing transition;
        # the loud 3b stage error now triggers the pre-existing error guard,
        # terminating unhandled_error instead of silently reaching Sink.
        expansions_path = GOLDEN_ROOT / "expansions" / "input.chord"
        expansions_result = to_canonical_dict(
            run_chord_source(_load_text(expansions_path), filename=str(expansions_path))
        )
        self.assertEqual(expansions_result["status"], "error")
        self.assertEqual(expansions_result["termination_reason"], "unhandled_error")
        self.assertIn("trace", expansions_result)

        # Multi-stage fixture previously terminated precedence_conflict — a
        # termination reachable only because Init's invocation was silently
        # no-op'd.  It now fails loudly at Init (runtime.stage.
        # invocations_unexecuted) and the error guard terminates
        # unhandled_error before Process is reached.
        multi_stage_path = GOLDEN_ROOT / "multi_stage" / "input.chord"
        multi_stage_result = to_canonical_dict(
            run_chord_source(_load_text(multi_stage_path), filename=str(multi_stage_path))
        )
        self.assertEqual(multi_stage_result["status"], "error")
        self.assertEqual(multi_stage_result["termination_reason"], "unhandled_error")

    def test_runtime_context_and_plan_are_linked(self) -> None:
        source_path = GOLDEN_ROOT / "simple" / "input.chord"
        canonical = chord_to_scena(_load_text(source_path), filename=str(source_path))
        runtime_context = build_runtime_context(canonical, filename=str(source_path))
        persona_context = _to_persona_runtime_context(runtime_context)
        plan = _build_executable_plan(runtime_context, canonical)

        self.assertEqual(plan.entry_stage_id, runtime_context.initial_stage_id)
        self.assertTrue(persona_context.trace_id.startswith("trace:"))
        self.assertTrue(plan.stages_by_id)


class TestXM7DarkPipelines(unittest.TestCase):
    def test_dark_parse_ir_validation_errors(self) -> None:
        dark_cases = (
            ("parse_error.chord", ChordParseError),
            ("ir_error.chord", ChordIRError),
            ("scena_validation_error.chord", ChordScenaValidationError),
            ("validation_error.chord", ChordIRError),
        )
        for filename, error_type in dark_cases:
            with self.subTest(filename=filename):
                path = ERROR_ROOT / filename
                with self.assertRaises(error_type):
                    run_chord_source(_load_text(path), filename=str(path))

    def test_dark_governance_metadata_error(self) -> None:
        path = MVP_FIXTURES / "dark" / "governance_metadata_error.chord"
        with self.assertRaises(ChordIRError):
            run_chord_source(_load_text(path), filename=str(path))

    def test_dark_runtime_execution_error(self) -> None:
        source_path = GOLDEN_ROOT / "simple" / "input.chord"
        source = _load_text(source_path)

        with patch("chord.bootstrap.run_chord.DefaultRuntimeLoop.run", side_effect=RuntimeError("runtime exploded")):
            with self.assertRaises(ChordRuntimeError):
                run_chord_source(source, filename="runtime_fail.chord")

    def test_dark_cli_error_surface(self) -> None:
        out = io.StringIO()
        err = io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = chord_cli_main(["run", "does-not-exist.chord"])

        self.assertEqual(code, 1)
        self.assertIn("[error]", out.getvalue())
        self.assertIn("No such file or directory", out.getvalue())
        self.assertIn("does-not-exist.chord", out.getvalue())

    def test_dark_stdlib_loader_error_surface(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            missing = Path(td) / "missing"
            with warnings.catch_warnings(record=True) as caught:
                warnings.simplefilter("always")
                records = discover_standard_library(missing)

        self.assertEqual(records, [])
        self.assertTrue(caught)
        self.assertIn("stdlib load skipped", str(caught[0].message))


class TestXM7Determinism(unittest.TestCase):
    def test_pipeline_artifacts_are_deterministic(self) -> None:
        source_path = GOLDEN_ROOT / "simple" / "input.chord"
        source = _load_text(source_path)

        first = _run_unified_pipeline(source, filename=str(source_path))
        second = _run_unified_pipeline(source, filename=str(source_path))

        for key in (
            "canonical_scena",
            "effective_ir",
            "scena_ast",
            "runtime_context",
            "executable_plan",
            "runtime_result",
        ):
            with self.subTest(key=key):
                self.assertEqual(_stable(first[key]), _stable(second[key]))

    def test_conformance_and_replay_outputs_are_deterministic(self) -> None:
        x8_first = run_x8_conformance_report()
        x8_second = run_x8_conformance_report()
        self.assertEqual(digest(x8_first), digest(x8_second))

        _, replay_first, report_first = run_admission_golden_report()
        _, replay_second, report_second = run_admission_golden_report()
        self.assertEqual(digest(replay_first), digest(replay_second))
        self.assertEqual(digest(report_first), digest(report_second))


class TestXM7RuntimeSurfaceValidation(unittest.TestCase):
    def test_supported_execution_modes_work(self) -> None:
        sync_engine = ExecutionEngineFactory.create(mode="sync", registry=_MinimalRegistry())
        mock_engine = ExecutionEngineFactory.create(mode="mock", registry=MockProviderRegistry())

        self.assertIsInstance(sync_engine, SyncExecutionEngine)
        self.assertIsInstance(mock_engine, MockExecutionEngine)

    def test_fenced_runtime_surfaces_raise_structured_errors(self) -> None:
        # Batch P P1 (C1 unfencing act, P-S1/A3.1): the ChorusExecutor branch
        # was removed — the surface is unfenced and pinned by
        # tests/test_hitl_3_batch_p_p1_unfencing_act.py. The retained fences
        # below still raise structured errors.
        with self.assertRaises(UnsupportedRuntimeSurfaceError) as async_ctx:
            ExecutionEngineFactory.create(mode="async")
        with self.assertRaises(UnsupportedRuntimeSurfaceError) as dist_ctx:
            ExecutionEngineFactory.create(mode="distributed")
        with self.assertRaises(UnsupportedRuntimeSurfaceError) as discovery_ctx:
            RuntimeRegistryHubBuilder().with_distributed_scena_manifest({}, node_id="node-1")

        self.assertEqual(async_ctx.exception.code, "runtime.execution.unsupported_mode")
        self.assertEqual(dist_ctx.exception.code, "runtime.execution.unsupported_mode")
        self.assertEqual(discovery_ctx.exception.code, "runtime.admission.unsupported_mode")


class TestXM7ErgonomicsSurfaces(unittest.TestCase):
    def test_developer_emitters_are_scaffold_free(self) -> None:
        chorus = ChorusIR(
            name="Suite",
            version="1.0",
            assemblies={"main": AssemblyRefIR(alias="main", name="Main", version="1.0")},
        )
        scena = ScenaIR(name="HostEnv", version="1.0", run=RunChorusIR(name="Suite", version="1.0"))

        chorus_rendered = emit_chorus_developer(chorus)
        scena_rendered = emit_scena_developer(scena)

        self.assertNotIn("TODO", chorus_rendered)
        self.assertNotIn("placeholder", chorus_rendered.lower())
        self.assertNotIn("TODO", scena_rendered)
        self.assertNotIn("placeholder", scena_rendered.lower())

    def test_stdlib_probe_alias_is_compatible(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            scena_root = Path(td) / "scena"
            scena_root.mkdir(parents=True, exist_ok=True)

            root = StandardLibrary.scan_scena_root(scena_path=scena_root)
            alias = StandardLibrary.scan_scena_placeholder(scena_path=scena_root)

        self.assertEqual(root, scena_root)
        self.assertEqual(alias, scena_root)


class TestXM7GoldenFixtures(unittest.TestCase):
    def test_mvp_golden_fingerprints_match(self) -> None:
        expected = _load_json(MVP_FIXTURES / "golden_artifact_fingerprints.json")
        actual = _project_artifacts()

        self.assertEqual(actual, expected)


if __name__ == "__main__":
    unittest.main()
