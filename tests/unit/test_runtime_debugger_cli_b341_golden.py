from __future__ import annotations

import json
import os
import subprocess
import sys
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
from chorais.cli.debug_cli import (
    DebugCliSession,
    OutputRenderer,
    RenderConfig,
    _dispatch_line,
    build_debug_session,
)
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
        name="RuntimeDebuggerCliGolden",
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
                "origin_phase": "execute",
                "transition_id": "t1",
                "route_id": "r1",
                "determinism_profile_id": "determinism.debugger.v1",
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


class TestB341GoldenSessionLifecycle(unittest.TestCase):
    def test_startup_from_assembly_payload_is_deterministic(self) -> None:
        payload = {
            "timeline": _timeline(),
            "scena_evaluator_envelope": _sample_envelopes()[0],
            "evaluator_runtime_envelope": _sample_envelopes()[1],
        }
        with tempfile.TemporaryDirectory() as td:
            assembly = Path(td) / "assembly.json"
            assembly.write_text(json.dumps(payload, sort_keys=True), encoding="utf-8")
            first = build_debug_session(str(assembly), "json")
            second = build_debug_session(str(assembly), "json")

        self.assertEqual(first.session.cursor_index, 0)
        self.assertEqual(second.session.cursor_index, 0)
        self.assertEqual(len(first.session.timeline), len(second.session.timeline))

    def test_attach_detach_quit_are_deterministic(self) -> None:
        cli = _build_cli_session()
        attach_a = _run_json(cli, "debug.attach token")
        attach_b = _run_json(cli, "debug.attach token")
        detach = _run_json(cli, "debug.detach")
        quit_payload = _run_json(cli, "debug.quit")

        self.assertEqual(attach_a, attach_b)
        self.assertEqual(attach_a["status"], "attached")
        self.assertEqual(detach["status"], "detached")
        self.assertEqual(quit_payload["status"], "terminated")


class TestB341GoldenSteppingCommands(unittest.TestCase):
    def test_all_stepping_commands_move_cursor_deterministically(self) -> None:
        first = _build_cli_session()
        second = _build_cli_session()
        commands = [
            "step",
            "step-in",
            "step-out",
            "step-over",
            "step-to-evaluator",
            "step-to-runtime",
            "step-to-distributed",
            "step-to-error",
        ]
        seq_a = [_run_json(first, cmd)["cursor_index"] for cmd in commands]
        seq_b = [_run_json(second, cmd)["cursor_index"] for cmd in commands]
        self.assertEqual(seq_a, seq_b)

    def test_stepping_output_fields_are_stable(self) -> None:
        cli = _build_cli_session()
        payload = _run_json(cli, "step-to-runtime")
        self.assertIn("cursor_index", payload)
        self.assertIn("event_id", payload)
        self.assertIn("event_kind", payload)
        self.assertIn("stage_id", payload)
        self.assertIn("replay_cursor", payload)
        self.assertIn("blocked_by_mismatch", payload)


class TestB341GoldenBreakpointCommands(unittest.TestCase):
    def test_breakpoint_add_list_remove_clear_across_families(self) -> None:
        cli = _build_cli_session()
        _run_json(cli, "break add scena:scena__0")
        _run_json(cli, "break add ir:ir__1")
        _run_json(cli, "break add effective:effective__2")
        _run_json(cli, "break add evaluator:tool_invocation_start")
        _run_json(cli, "break add runtime:runtime_loop_start")
        _run_json(cli, "break add distributed:partition")
        _run_json(cli, "break add --metadata partition_key=partition.alpha")
        _run_json(cli, "break add --conditional stage_id=effective__2,kind=partition")

        listed = _run_json(cli, "break list")
        self.assertEqual(len(listed), 8)
        listed_again = _run_json(cli, "break list")
        self.assertEqual(listed, listed_again)

        removed = _run_json(cli, "break remove bp-001")
        self.assertEqual(removed["status"], "removed")
        cleared = _run_json(cli, "break clear")
        self.assertEqual(cleared["status"], "cleared")
        self.assertEqual(_run_json(cli, "break list"), [])


class TestB341GoldenSnapshotCommands(unittest.TestCase):
    def test_snapshot_create_show_diff_are_deterministic(self) -> None:
        cli = _build_cli_session()
        _run_json(cli, "step-to-distributed")
        created = _run_json(cli, "snapshot")
        self.assertGreaterEqual(len(created), 2)
        first_id = created[0]["snapshot_id"]
        second_id = created[1]["snapshot_id"]

        shown = _run_json(cli, f"snapshot show {first_id}")
        self.assertEqual(shown["snapshot_id"], first_id)
        self.assertTrue(shown["digest"])

        diff_a = _run_json(cli, f"snapshot diff {first_id} {second_id}")
        diff_b = _run_json(cli, f"snapshot diff {first_id} {second_id}")
        self.assertEqual(diff_a, diff_b)


class TestB341GoldenReplayAndDeterminismCommands(unittest.TestCase):
    def test_replay_align_diff_drift_and_determinism_show(self) -> None:
        cli = _build_cli_session()
        with tempfile.TemporaryDirectory() as td:
            trace = Path(td) / "replay.json"
            trace.write_text(json.dumps(_replay_chain(), sort_keys=True), encoding="utf-8")

            aligned = _run_json(cli, f"replay align {trace}")
            self.assertEqual(aligned["mismatch_domains"], [])
            self.assertTrue(aligned["digest_equal"])

            diff_a = _run_json(cli, "replay diff")
            diff_b = _run_json(cli, "replay diff")
            self.assertEqual(diff_a, diff_b)

            drift = _run_json(cli, "replay drift")
            self.assertFalse(drift["ordering_drift"])
            self.assertFalse(drift["metadata_drift"])

        determinism = _run_json(cli, "determinism show")
        self.assertTrue(determinism["all_present"])


class TestB341GoldenDistributedCommands(unittest.TestCase):
    def test_distributed_lanes_next_diff_are_deterministic(self) -> None:
        cli = _build_cli_session()
        lanes_a = _run_json(cli, "distributed lanes")
        lanes_b = _run_json(cli, "distributed lanes")
        self.assertEqual(lanes_a, lanes_b)
        self.assertEqual(
            [item["lane"] for item in lanes_a],
            ["partition", "lease", "commit", "reconcile"],
        )

        next_payload = _run_json(cli, "distributed next")
        self.assertIn("event_id", next_payload)
        self.assertIn("metadata", next_payload)

        diff = _run_json(cli, "distributed diff")
        self.assertTrue(diff["aligned"])
        self.assertEqual(
            [item["lane"] for item in diff["lanes"]],
            [
                "partition",
                "lease",
                "commit",
                "reconcile",
                "replay_collector",
                "distributed_error_reconcile",
            ],
        )


class TestB341GoldenInspectionCommands(unittest.TestCase):
    def test_inspect_commands_have_schema_aware_stable_output(self) -> None:
        cli = _build_cli_session()
        envelope = _run_json(cli, "inspect envelope")
        evaluator = _run_json(cli, "inspect evaluator")
        runtime = _run_json(cli, "inspect runtime")
        distributed = _run_json(cli, "inspect distributed")

        _run_json(cli, "step-to-error")
        error = _run_json(cli, "inspect error")

        self.assertTrue(envelope["scena_evaluator"]["required_fields_present"])
        self.assertTrue(envelope["evaluator_runtime"]["required_fields_present"])
        self.assertEqual(evaluator["envelope_type"], "scena_evaluator")
        self.assertEqual(runtime["envelope_type"], "evaluator_runtime")
        self.assertIn("lanes", distributed)
        self.assertEqual(error["inspection"]["envelope_type"], "error")
        self.assertTrue(error["inspection"]["required_fields_present"])


class TestB341GoldenOutputAndEnvelopeDeterminism(unittest.TestCase):
    def test_table_mode_is_deterministic(self) -> None:
        cli = _build_cli_session()
        _dispatch_line(cli, "format table")
        first = _dispatch_line(cli, "distributed lanes")
        second = _dispatch_line(cli, "distributed lanes")
        self.assertEqual(first, second)

    def test_ndjson_mode_is_deterministic(self) -> None:
        cli = _build_cli_session()
        _dispatch_line(cli, "format ndjson")
        _dispatch_line(cli, "break add distributed")
        _dispatch_line(cli, "break add --metadata partition_key=partition.alpha")
        first = _dispatch_line(cli, "break list")
        second = _dispatch_line(cli, "break list")
        self.assertEqual(first, second)
        lines = [line for line in first.splitlines() if line.strip()]
        self.assertTrue(lines)
        for line in lines:
            payload = json.loads(line)
            self.assertIn("breakpoint_id", payload)
            self.assertIn("kind", payload)

    def test_unknown_command_error_envelope_is_deterministic(self) -> None:
        cli = _build_cli_session()
        first = _run_json(cli, "bogus-command")
        second = _run_json(cli, "bogus-command")
        self.assertEqual(first, second)
        self.assertEqual(first["code"], "debug.cli.unknown_command")
        self.assertIn("Unknown command", first["message"])
        self.assertIn("help", first["hint"])

    def test_session_token_is_stable_across_processes(self) -> None:
        payload = {
            "timeline": _timeline(),
            "scena_evaluator_envelope": _sample_envelopes()[0],
            "evaluator_runtime_envelope": _sample_envelopes()[1],
        }
        with tempfile.TemporaryDirectory() as td:
            assembly = Path(td) / "assembly.json"
            assembly.write_text(json.dumps(payload, sort_keys=True), encoding="utf-8")

            repo_root = str(Path(__file__).resolve().parents[2])
            env = dict(os.environ)
            env["PYTHONPATH"] = repo_root
            cmd = [
                sys.executable,
                "-m",
                "chorais.cli.main",
                "debug",
                str(assembly),
                "--cmd",
                "debug.attach token",
                "--format",
                "json",
            ]
            first_raw = subprocess.check_output(cmd, text=True, env=env)
            second_raw = subprocess.check_output(cmd, text=True, env=env)

        first = json.loads(first_raw)
        second = json.loads(second_raw)
        self.assertEqual(first["status"], "attached")
        self.assertEqual(first["session"], second["session"])
        self.assertEqual(len(first["session"]), 64)


if __name__ == "__main__":
    unittest.main()
