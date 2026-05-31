from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from chord.ir.types import (
    InvocationIR,
    MapIR,
    MetadataIR,
    RunChorusIR,
    ScenaIR,
    StageIR,
    StringIR,
    TransitionIR,
)
from chord.pipeline_v2 import compile_scena_ir_v2
from chorais.cli.debug_cli import DebugCliSession, OutputRenderer, RenderConfig, _dispatch_line
from chorais.runtime.runtime_debugger_v1 import RuntimeDebuggerSessionV1


def _metadata_ir() -> MetadataIR:
    return MetadataIR(
        values={
            "schema_version": StringIR("effective-ir-v2/1.0"),
            "persona": MapIR(
                entries={
                    "persona_id": StringIR("runtime.debugger"),
                    "policy_version": StringIR("v1"),
                    "scope": StringIR("runtime"),
                }
            ),
            "capability": MapIR(
                entries={
                    "capability_id": StringIR("runtime.debugger.inspect"),
                    "provider_candidates": StringIR("builtin"),
                }
            ),
            "distributed": MapIR(
                entries={
                    "partition_key": StringIR("partition.alpha"),
                    "lease_key": StringIR("lease.alpha"),
                    "commit_key": StringIR("commit.alpha"),
                    "reconcile_key": StringIR("reconcile.alpha"),
                    "replay_collector": StringIR("collector.alpha"),
                }
            ),
            "determinism": MapIR(
                entries={
                    "profile_id": StringIR("determinism.debugger.v1"),
                    "ordering_profile": StringIR("source-order+lexical"),
                    "canonicalization_version": StringIR("1.0"),
                    "replay_mode": StringIR("strict"),
                }
            ),
            "replay": MapIR(entries={"schema": StringIR("replay-v2")}),
            "governance": MapIR(entries={"policy": StringIR("strict")}),
        }
    )


def _sample_scena_ir() -> ScenaIR:
    return ScenaIR(
        name="RuntimeDebuggerCliDark",
        version="1.0.0",
        run=RunChorusIR(name="Suite", version="1.0"),
        metadata=_metadata_ir(),
        stages={
            "scena__0": StageIR(
                id="scena__0",
                name="Scena",
                source_order=0,
                invocations=[InvocationIR(kind="tool", target="inspect", arguments={}, source_order=0)],
                transitions=[TransitionIR(kind="goto", target_stage="ir__1", source_order=0)],
            ),
            "ir__1": StageIR(
                id="ir__1",
                name="IR",
                source_order=1,
                invocations=[InvocationIR(kind="memory", target="cache", arguments={}, source_order=0)],
                transitions=[TransitionIR(kind="goto", target_stage="effective__2", source_order=0)],
            ),
            "effective__2": StageIR(
                id="effective__2",
                name="Effective",
                source_order=2,
                invocations=[InvocationIR(kind="tool", target="emit", arguments={}, source_order=0)],
                transitions=[],
            ),
        },
        entry_stage="scena__0",
    )


def _sample_envelopes() -> tuple[dict[str, object], dict[str, object]]:
    result = compile_scena_ir_v2(_sample_scena_ir())
    return result.scena_evaluator_envelope, result.evaluator_runtime_envelope


def _timeline() -> list[dict[str, object]]:
    return [
        {
            "event_id": "e0",
            "event_kind": "runtime_loop_start",
            "source": "runtime_loop",
            "logical_time": 0,
            "metadata": {"stage_id": "scena__0", "stack_depth": 0, "layer": "runtime"},
        },
        {
            "event_id": "e1",
            "event_kind": "stage_execution_start",
            "source": "runtime_loop",
            "logical_time": 1,
            "metadata": {"stage_id": "scena__0", "stack_depth": 0, "layer": "scena"},
        },
        {
            "event_id": "e2",
            "event_kind": "tool_invocation_start",
            "source": "stage_executor",
            "logical_time": 2,
            "metadata": {"stage_id": "scena__0", "stack_depth": 1, "layer": "evaluator"},
        },
        {
            "event_id": "e3",
            "event_kind": "transition_decision",
            "source": "router",
            "logical_time": 3,
            "metadata": {"stage_id": "ir__1", "stack_depth": 0, "layer": "ir"},
        },
        {
            "event_id": "e4",
            "event_kind": "routing_selected",
            "source": "router",
            "logical_time": 4,
            "metadata": {
                "stage_id": "effective__2",
                "stack_depth": 0,
                "layer": "effective_ir",
                "kind": "partition",
                "partition_key": "partition.alpha",
            },
        },
        {
            "event_id": "e5",
            "event_kind": "routing_observability",
            "source": "router",
            "logical_time": 5,
            "metadata": {
                "stage_id": "effective__2",
                "stack_depth": 0,
                "kind": "lease",
                "lease_key": "lease.alpha",
            },
        },
        {
            "event_id": "e6",
            "event_kind": "error_raised",
            "source": "runtime_loop",
            "logical_time": 6,
            "metadata": {
                "stage_id": "effective__2",
                "stack_depth": 0,
                "error_family": "E-RUNTIME-STATE",
                "error_code": "E-RUNTIME-STATE-TRANSITION",
            },
        },
        {
            "event_id": "e7",
            "event_kind": "error_handled",
            "source": "runtime_loop",
            "logical_time": 7,
            "metadata": {
                "stage_id": "effective__2",
                "stack_depth": 0,
                "kind": "reconcile",
                "reconcile_key": "reconcile.alpha",
            },
        },
        {
            "event_id": "e8",
            "event_kind": "runtime_loop_terminated",
            "source": "runtime_loop",
            "logical_time": 8,
            "metadata": {
                "stage_id": "effective__2",
                "stack_depth": 0,
                "kind": "commit",
                "commit_key": "commit.alpha",
            },
        },
    ]


def _replay_chain() -> list[dict[str, object]]:
    return [
        {
            "event_id": item["event_id"],
            "event_kind": item["event_kind"],
            "logical_time": item["logical_time"],
            "metadata": dict(item["metadata"]),
        }
        for item in _timeline()
    ]


def _build_cli_session() -> DebugCliSession:
    scena_env, runtime_env = _sample_envelopes()
    session = RuntimeDebuggerSessionV1(
        timeline=tuple(_timeline()),
        scena_evaluator_envelope=scena_env,
        evaluator_runtime_envelope=runtime_env,
        replay_event_chain=tuple(_replay_chain()),
    )
    session.dispatch("debug.start")
    return DebugCliSession(
        assembly="test-assembly",
        session=session,
        renderer=OutputRenderer(RenderConfig(fmt="json")),
        format_config=RenderConfig(fmt="json"),
    )


def _run_json(cli: DebugCliSession, command: str) -> dict[str, object] | list[dict[str, object]]:
    return json.loads(_dispatch_line(cli, command))


class TestB341DarkDriftAndMismatch(unittest.TestCase):
    def test_replay_drift_reporting_is_deterministic(self) -> None:
        cli = _build_cli_session()
        drifted = _replay_chain()
        drifted[3]["event_kind"] = "unexpected_kind"

        with tempfile.TemporaryDirectory() as td:
            trace = Path(td) / "replay-drift.json"
            trace.write_text(json.dumps(drifted, sort_keys=True), encoding="utf-8")
            _run_json(cli, f"replay align {trace}")
            first = _run_json(cli, "replay drift")
            second = _run_json(cli, "replay drift")

        self.assertEqual(first, second)
        self.assertTrue(first["ordering_drift"])

    def test_determinism_digest_mismatch_surfaces_stably(self) -> None:
        cli = _build_cli_session()
        broken = dict(cli.session.evaluator_runtime_envelope)
        metadata = dict(broken["metadata"])
        metadata["replay"] = {
            "schema": "replay-v2",
            "semantic_digest": "",
            "ordering_digest": "",
            "transition_vector_digest": "",
        }
        metadata["determinism_profile"] = {
            "profile_id": "determinism.debugger.v1",
            "ordering_profile": "source-order+lexical",
            "canonicalization_version": "1.0",
            "semantic_digest": "",
            "metadata_digest": "",
        }
        broken["metadata"] = metadata
        cli.session.evaluator_runtime_envelope = broken

        first = _run_json(cli, "determinism show")
        second = _run_json(cli, "determinism show")
        self.assertEqual(first, second)
        self.assertFalse(first["all_present"])

    def test_distributed_drift_detected_deterministically(self) -> None:
        cli = _build_cli_session()
        replay = _replay_chain()
        replay[4]["event_id"] = "drifted-partition"

        with tempfile.TemporaryDirectory() as td:
            trace = Path(td) / "replay-distributed-drift.json"
            trace.write_text(json.dumps(replay, sort_keys=True), encoding="utf-8")
            _run_json(cli, f"replay align {trace}")
            diff_a = _run_json(cli, "distributed diff")
            diff_b = _run_json(cli, "distributed diff")

        self.assertEqual(diff_a, diff_b)
        self.assertFalse(diff_a["aligned"])


class TestB341DarkInvalidEnvelopes(unittest.TestCase):
    def test_missing_persona_capability_markers(self) -> None:
        cli = _build_cli_session()
        broken = dict(cli.session.scena_evaluator_envelope)
        metadata = dict(broken["metadata"])
        metadata.pop("persona", None)
        metadata.pop("capability", None)
        broken["metadata"] = metadata
        cli.session.scena_evaluator_envelope = broken

        report = _run_json(cli, "inspect evaluator")
        self.assertFalse(report["required_fields_present"])
        self.assertIn("persona", report["missing_fields"])
        self.assertIn("capability", report["missing_fields"])

    def test_missing_determinism_and_distributed_markers(self) -> None:
        cli = _build_cli_session()
        broken = dict(cli.session.evaluator_runtime_envelope)
        metadata = dict(broken["metadata"])
        metadata.pop("determinism_profile", None)
        metadata.pop("distributed", None)
        broken["metadata"] = metadata
        cli.session.evaluator_runtime_envelope = broken

        report = _run_json(cli, "inspect runtime")
        self.assertFalse(report["required_fields_present"])
        self.assertIn("determinism_profile", report["missing_fields"])
        self.assertIn("distributed", report["missing_fields"])

    def test_malformed_error_envelope_reporting(self) -> None:
        cli = _build_cli_session()
        malformed = _run_json(cli, "inspect error")
        self.assertEqual(malformed["inspection"]["envelope_type"], "error")
        self.assertTrue(malformed["inspection"]["required_fields_present"])
        self.assertEqual(malformed["inspection"]["sections"]["code"], "")


class TestB341DarkBreakpointConflicts(unittest.TestCase):
    def test_overlapping_breakpoints_are_deterministic(self) -> None:
        first_cli = _build_cli_session()
        second_cli = _build_cli_session()
        for cli in (first_cli, second_cli):
            _run_json(cli, "break add distributed")
            _run_json(cli, "break add --metadata partition_key=partition.alpha")
            _run_json(cli, "break add --conditional stage_id=effective__2,kind=partition")

        first = _run_json(first_cli, "step-to-distributed")
        second = _run_json(second_cli, "step-to-distributed")
        self.assertEqual(first["breakpoint_hits"], second["breakpoint_hits"])
        self.assertEqual(first["breakpoint_hits"], ["bp-001", "bp-002", "bp-003"])

    def test_conflicting_metadata_breakpoints(self) -> None:
        cli = _build_cli_session()
        _run_json(cli, "break add --metadata partition_key=partition.alpha")
        _run_json(cli, "break add --metadata partition_key=partition.beta")

        step = _run_json(cli, "step-to-distributed")
        self.assertEqual(step["breakpoint_hits"], ["bp-001"])

    def test_ambiguous_distributed_breakpoints_have_stable_order(self) -> None:
        cli = _build_cli_session()
        _run_json(cli, "break add distributed")
        _run_json(cli, "break add distributed")

        step = _run_json(cli, "step-to-distributed")
        self.assertEqual(step["breakpoint_hits"], ["bp-001", "bp-002"])


class TestB341DarkDistributedDivergence(unittest.TestCase):
    def test_reconcile_and_commit_drift(self) -> None:
        cli = _build_cli_session()
        replay = _replay_chain()
        replay[7]["event_id"] = "reconcile-drift"
        replay[8]["event_id"] = "commit-drift"

        with tempfile.TemporaryDirectory() as td:
            trace = Path(td) / "replay-divergence.json"
            trace.write_text(json.dumps(replay, sort_keys=True), encoding="utf-8")
            _run_json(cli, f"replay align {trace}")
            diff = _run_json(cli, "distributed diff")

        lanes = {item["lane"]: item for item in diff["lanes"]}
        self.assertFalse(lanes["reconcile"]["equal"])
        self.assertFalse(lanes["commit"]["equal"])

    def test_mismatch_gated_cursor_behavior(self) -> None:
        cli = _build_cli_session()
        short_replay = _replay_chain()[:3]
        with tempfile.TemporaryDirectory() as td:
            trace = Path(td) / "replay-short.json"
            trace.write_text(json.dumps(short_replay, sort_keys=True), encoding="utf-8")
            _run_json(cli, f"replay align {trace}")

        blocked = _run_json(cli, "step")
        allowed = _run_json(cli, "step --allow-cross-mismatch")
        self.assertLessEqual(blocked["cursor_index"], allowed["cursor_index"])


if __name__ == "__main__":
    unittest.main()
