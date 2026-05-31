from __future__ import annotations

import unittest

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
from chorais.runtime.runtime_debugger_v1 import (
    Breakpoint,
    BreakpointEngine,
    DistributedDebuggingEngine,
    ReplayAlignmentEngine,
    RuntimeDebuggerSessionV1,
    StateCaptureEngine,
    SteppingEngine,
)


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
        name="RuntimeDebuggerGolden",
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


def _timeline(with_error: bool = True) -> list[dict[str, object]]:
    events: list[dict[str, object]] = [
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
    ]
    if with_error:
        events.extend(
            [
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
                    "event_kind": "routing_observability",
                    "source": "router",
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
        )
    else:
        events.extend(
            [
                {
                    "event_id": "e6c",
                    "event_kind": "runtime_loop_terminated",
                    "source": "runtime_loop",
                    "logical_time": 6,
                    "metadata": {
                        "stage_id": "effective__2",
                        "stack_depth": 0,
                        "kind": "commit",
                        "commit_key": "commit.alpha",
                    },
                }
            ]
        )
    return events


def _replay_chain(with_error: bool = True) -> list[dict[str, object]]:
    return [
        {
            "event_id": item["event_id"],
            "event_kind": item["event_kind"],
            "logical_time": item["logical_time"],
            "metadata": dict(item["metadata"]),
        }
        for item in _timeline(with_error=with_error)
    ]


class TestB321GoldenStepping(unittest.TestCase):
    def test_scena_ir_effective_evaluator_runtime_stepping(self) -> None:
        timeline = _timeline()
        engine = SteppingEngine()

        idx_scena = engine.next_index(command="step_in", current_index=0, timeline=timeline)
        idx_eval = engine.next_index(command="step_to_next_evaluator_call", current_index=idx_scena, timeline=timeline)
        idx_ir = engine.next_index(command="step_to_next_runtime_transition", current_index=idx_eval, timeline=timeline)
        idx_effective = engine.next_index(command="step_in", current_index=idx_ir, timeline=timeline)

        self.assertEqual(idx_scena, 1)
        self.assertEqual(idx_eval, 2)
        self.assertEqual(idx_ir, 3)
        self.assertEqual(idx_effective, 4)

    def test_deterministic_step_in_out_over(self) -> None:
        timeline = _timeline()
        engine = SteppingEngine()

        a = (
            engine.next_index(command="step_in", current_index=0, timeline=timeline),
            engine.next_index(command="step_over", current_index=2, timeline=timeline),
            engine.next_index(command="step_out", current_index=2, timeline=timeline),
        )
        b = (
            engine.next_index(command="step_in", current_index=0, timeline=timeline),
            engine.next_index(command="step_over", current_index=2, timeline=timeline),
            engine.next_index(command="step_out", current_index=2, timeline=timeline),
        )

        self.assertEqual(a, b)

    def test_step_to_error_on_clean_trace_moves_to_terminal(self) -> None:
        timeline = _timeline(with_error=False)
        engine = SteppingEngine()
        idx = engine.next_index(command="step_to_error", current_index=0, timeline=timeline)
        self.assertEqual(idx, len(timeline) - 1)


class TestB321GoldenBreakpoints(unittest.TestCase):
    def test_all_breakpoint_families(self) -> None:
        timeline = _timeline()
        engine = BreakpointEngine()
        engine.add(Breakpoint(breakpoint_id="bp-scena", kind="scena"))
        engine.add(Breakpoint(breakpoint_id="bp-ir", kind="ir"))
        engine.add(Breakpoint(breakpoint_id="bp-effective", kind="effective_ir"))
        engine.add(Breakpoint(breakpoint_id="bp-evaluator", kind="evaluator"))
        engine.add(Breakpoint(breakpoint_id="bp-runtime", kind="runtime"))
        engine.add(Breakpoint(breakpoint_id="bp-distributed", kind="distributed"))
        engine.add(Breakpoint(breakpoint_id="bp-meta", kind="metadata", metadata_path="partition_key", expected_value="partition.alpha"))
        engine.add(Breakpoint(breakpoint_id="bp-error", kind="error", error_family="E-RUNTIME"))

        self.assertTrue(any(hit.breakpoint_id == "bp-scena" for hit in engine.matching_hits(timeline[1], 1)))
        self.assertTrue(any(hit.breakpoint_id == "bp-ir" for hit in engine.matching_hits(timeline[3], 3)))
        self.assertTrue(any(hit.breakpoint_id == "bp-effective" for hit in engine.matching_hits(timeline[4], 4)))
        self.assertTrue(any(hit.breakpoint_id == "bp-evaluator" for hit in engine.matching_hits(timeline[2], 2)))
        self.assertTrue(any(hit.breakpoint_id == "bp-runtime" for hit in engine.matching_hits(timeline[0], 0)))
        self.assertTrue(any(hit.breakpoint_id == "bp-distributed" for hit in engine.matching_hits(timeline[4], 4)))
        self.assertTrue(any(hit.breakpoint_id == "bp-meta" for hit in engine.matching_hits(timeline[4], 4)))
        self.assertTrue(any(hit.breakpoint_id == "bp-error" for hit in engine.matching_hits(timeline[6], 6)))


class TestB321GoldenStateCapture(unittest.TestCase):
    def test_snapshot_domains_and_digest_equivalence(self) -> None:
        scena_env, runtime_env = _sample_envelopes()
        event = _timeline()[4]
        engine = StateCaptureEngine()

        first = engine.capture(
            event=event,
            event_index=4,
            scena_evaluator_envelope=scena_env,
            evaluator_runtime_envelope=runtime_env,
        )
        second = engine.capture(
            event=event,
            event_index=4,
            scena_evaluator_envelope=scena_env,
            evaluator_runtime_envelope=runtime_env,
        )

        self.assertEqual({item.domain for item in first}, {"runtime", "distributed", "replay"})
        self.assertEqual([item.digest for item in first], [item.digest for item in second])


class TestB321GoldenReplayAlignment(unittest.TestCase):
    def test_replay_alignment_digest_equivalence_and_empty_diff(self) -> None:
        scena_env, runtime_env = _sample_envelopes()
        timeline = _timeline()
        replay = _replay_chain()

        engine = ReplayAlignmentEngine()
        report = engine.align(
            timeline=timeline,
            replay_event_chain=replay,
            evaluator_runtime_envelope=runtime_env,
            prior_equivalence_report={"equivalent": True},
        )
        diffs = engine.diff_envelopes(scena_env, scena_env)

        self.assertEqual(report.aligned_cursor, len(timeline) - 1)
        self.assertEqual(report.mismatch_domains, ())
        self.assertTrue(report.digest_equal)
        self.assertEqual(diffs, ())


class TestB321GoldenDistributedDebugging(unittest.TestCase):
    def test_lineage_lane_ordering_and_alignment(self) -> None:
        timeline = _timeline()
        replay = _replay_chain()
        engine = DistributedDebuggingEngine()

        lanes = engine.build_lineage_lanes(timeline)
        self.assertEqual([item.event_id for item in lanes["partition"]], ["e4"])
        self.assertEqual([item.event_id for item in lanes["lease"]], ["e5"])
        self.assertEqual([item.event_id for item in lanes["reconcile"]], ["e7"])
        self.assertEqual([item.event_id for item in lanes["commit"]], ["e8"])
        self.assertTrue(engine.distributed_replay_alignment(timeline, replay))

    def test_distributed_step_boundaries(self) -> None:
        timeline = _timeline()
        engine = SteppingEngine()

        idx1 = engine.next_index(command="step_to_next_distributed_event", current_index=0, timeline=timeline)
        idx2 = engine.next_index(command="step_to_next_distributed_event", current_index=idx1, timeline=timeline)
        idx3 = engine.next_index(command="step_to_next_distributed_event", current_index=idx2, timeline=timeline)

        self.assertEqual((idx1, idx2, idx3), (4, 5, 7))


class TestB321GoldenSessionModel(unittest.TestCase):
    def test_session_commands_and_panes(self) -> None:
        scena_env, runtime_env = _sample_envelopes()
        session = RuntimeDebuggerSessionV1(
            timeline=tuple(_timeline()),
            scena_evaluator_envelope=scena_env,
            evaluator_runtime_envelope=runtime_env,
            replay_event_chain=tuple(_replay_chain()),
        )

        self.assertEqual(session.dispatch("debug.start"), 0)
        self.assertEqual(session.dispatch("debug.stepToEvaluatorCall"), 2)
        snapshots = session.dispatch("debug.captureSnapshot")
        self.assertTrue(snapshots)
        report = session.dispatch("debug.compareReplay")
        self.assertEqual(report.mismatch_domains, ())
        pane_bundle = session.pane_bundle()
        self.assertTrue(pane_bundle.envelope.scena_evaluator.required_fields_present)
        self.assertTrue(pane_bundle.envelope.evaluator_runtime.required_fields_present)


if __name__ == "__main__":
    unittest.main()
