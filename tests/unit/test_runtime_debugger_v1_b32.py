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
    EnvelopeInspectionEngine,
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
        name="RuntimeDebuggerPipeline",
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


def _sample_timeline() -> list[dict[str, object]]:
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
                "error_family": "E-RECOVERY-RETRY",
                "error_code": "E-RECOVERY-RETRY-DETERMINISTIC",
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


def _sample_replay_chain() -> list[dict[str, object]]:
    timeline = _sample_timeline()
    replay = [
        {
            "event_id": event["event_id"],
            "event_kind": event["event_kind"],
            "logical_time": event["logical_time"],
            "metadata": dict(event["metadata"]),
        }
        for event in timeline
    ]
    return replay


class TestB32Stepping(unittest.TestCase):
    def test_deterministic_step_sequence_for_equivalent_traces(self) -> None:
        timeline = _sample_timeline()
        engine = SteppingEngine()

        a = []
        b = []
        cursor_a = 0
        cursor_b = 0
        for _ in range(4):
            cursor_a = engine.next_index(command="step_in", current_index=cursor_a, timeline=timeline)
            cursor_b = engine.next_index(command="step_in", current_index=cursor_b, timeline=timeline)
            a.append(cursor_a)
            b.append(cursor_b)

        self.assertEqual(a, b)

    def test_step_to_specific_boundaries(self) -> None:
        timeline = _sample_timeline()
        engine = SteppingEngine()

        evaluator_idx = engine.next_index(
            command="step_to_next_evaluator_call",
            current_index=0,
            timeline=timeline,
        )
        transition_idx = engine.next_index(
            command="step_to_next_runtime_transition",
            current_index=0,
            timeline=timeline,
        )
        distributed_idx = engine.next_index(
            command="step_to_next_distributed_event",
            current_index=0,
            timeline=timeline,
        )

        self.assertEqual(evaluator_idx, 2)
        self.assertEqual(transition_idx, 3)
        self.assertEqual(distributed_idx, 4)

    def test_step_to_error(self) -> None:
        timeline = _sample_timeline()
        engine = SteppingEngine()

        error_idx = engine.next_index(command="step_to_error", current_index=0, timeline=timeline)
        self.assertEqual(error_idx, 6)

    def test_replay_mismatch_boundary_blocks_step_without_ack(self) -> None:
        timeline = _sample_timeline()
        engine = SteppingEngine()

        blocked = {5}
        without_ack = engine.next_index(
            command="step_to_error",
            current_index=0,
            timeline=timeline,
            blocked_mismatch_indices=blocked,
            allow_cross_mismatch=False,
        )
        with_ack = engine.next_index(
            command="step_to_error",
            current_index=0,
            timeline=timeline,
            blocked_mismatch_indices=blocked,
            allow_cross_mismatch=True,
        )

        self.assertEqual(without_ack, 5)
        self.assertEqual(with_ack, 6)


class TestB32Breakpoints(unittest.TestCase):
    def test_location_breakpoints_across_layers(self) -> None:
        engine = BreakpointEngine()
        engine.add(Breakpoint(breakpoint_id="bp-scena", kind="scena"))
        engine.add(Breakpoint(breakpoint_id="bp-ir", kind="ir"))
        engine.add(Breakpoint(breakpoint_id="bp-effective", kind="effective_ir"))
        engine.add(Breakpoint(breakpoint_id="bp-evaluator", kind="evaluator"))
        engine.add(Breakpoint(breakpoint_id="bp-runtime", kind="runtime"))

        timeline = _sample_timeline()
        self.assertTrue(any(hit.breakpoint_id == "bp-scena" for hit in engine.matching_hits(timeline[1], 1)))
        self.assertTrue(any(hit.breakpoint_id == "bp-evaluator" for hit in engine.matching_hits(timeline[2], 2)))
        self.assertTrue(any(hit.breakpoint_id == "bp-ir" for hit in engine.matching_hits(timeline[3], 3)))
        self.assertTrue(any(hit.breakpoint_id == "bp-effective" for hit in engine.matching_hits(timeline[4], 4)))
        self.assertTrue(any(hit.breakpoint_id == "bp-runtime" for hit in engine.matching_hits(timeline[0], 0)))

    def test_conditional_and_metadata_breakpoints(self) -> None:
        engine = BreakpointEngine()
        engine.add(
            Breakpoint(
                breakpoint_id="bp-meta",
                kind="metadata",
                metadata_path="partition_key",
                expected_value="partition.alpha",
            )
        )
        engine.add(
            Breakpoint(
                breakpoint_id="bp-cond",
                kind="conditional",
                condition={"stage_id": "effective__2", "kind": "partition"},
            )
        )

        hits = engine.matching_hits(_sample_timeline()[4], 4)
        self.assertEqual([hit.breakpoint_id for hit in hits], ["bp-meta", "bp-cond"])

    def test_error_breakpoint_family_and_code(self) -> None:
        engine = BreakpointEngine()
        engine.add(Breakpoint(breakpoint_id="bp-family", kind="error", error_family="E-RUNTIME"))
        engine.add(Breakpoint(breakpoint_id="bp-code", kind="error", error_code="E-RUNTIME-STATE-TRANSITION"))

        hits = engine.matching_hits(_sample_timeline()[6], 6)
        self.assertEqual([hit.breakpoint_id for hit in hits], ["bp-code", "bp-family"])

    def test_deterministic_breakpoint_resolution(self) -> None:
        engine = BreakpointEngine()
        engine.add(Breakpoint(breakpoint_id="z-conditional", kind="conditional", condition={"stage_id": "effective__2"}))
        engine.add(Breakpoint(breakpoint_id="a-metadata", kind="metadata", metadata_path="stage_id", expected_value="effective__2"))

        hits_a = [hit.breakpoint_id for hit in engine.matching_hits(_sample_timeline()[4], 4)]
        hits_b = [hit.breakpoint_id for hit in engine.matching_hits(_sample_timeline()[4], 4)]
        self.assertEqual(hits_a, hits_b)


class TestB32StateCapture(unittest.TestCase):
    def test_snapshot_domains_and_schema(self) -> None:
        scena_env, runtime_env = _sample_envelopes()
        engine = StateCaptureEngine()

        evaluator_snapshots = engine.capture(
            event=_sample_timeline()[2],
            event_index=2,
            scena_evaluator_envelope=scena_env,
            evaluator_runtime_envelope=runtime_env,
        )
        domains = {snapshot.domain for snapshot in evaluator_snapshots}
        self.assertIn("evaluator", domains)
        self.assertIn("replay", domains)

        distributed_snapshots = engine.capture(
            event=_sample_timeline()[4],
            event_index=4,
            scena_evaluator_envelope=scena_env,
            evaluator_runtime_envelope=runtime_env,
        )
        distributed_domains = {snapshot.domain for snapshot in distributed_snapshots}
        self.assertIn("distributed", distributed_domains)

    def test_snapshot_digest_stability(self) -> None:
        scena_env, runtime_env = _sample_envelopes()
        engine = StateCaptureEngine()
        event = _sample_timeline()[4]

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

        self.assertEqual([item.digest for item in first], [item.digest for item in second])

    def test_snapshot_payload_is_canonicalized(self) -> None:
        scena_env, runtime_env = _sample_envelopes()
        engine = StateCaptureEngine()
        event = {
            "event_id": "x",
            "event_kind": "runtime_loop_start",
            "source": "runtime_loop",
            "logical_time": 0,
            "metadata": {"z": 1, "a": 2, "stage_id": "s"},
        }

        snapshots = engine.capture(
            event=event,
            event_index=0,
            scena_evaluator_envelope=scena_env,
            evaluator_runtime_envelope=runtime_env,
        )
        runtime_snapshot = next(item for item in snapshots if item.domain == "runtime")
        keys = list(runtime_snapshot.payload["event"]["metadata"].keys())
        self.assertEqual(keys, sorted(keys))


class TestB32ReplayAlignment(unittest.TestCase):
    def test_replay_cursor_alignment(self) -> None:
        _, runtime_env = _sample_envelopes()
        engine = ReplayAlignmentEngine()

        report = engine.align(
            timeline=_sample_timeline(),
            replay_event_chain=_sample_replay_chain(),
            evaluator_runtime_envelope=runtime_env,
            prior_equivalence_report={"equivalent": True},
        )

        self.assertEqual(report.aligned_cursor, len(_sample_timeline()) - 1)
        self.assertEqual(report.mismatch_domains, ())

    def test_mismatch_domain_detection(self) -> None:
        _, runtime_env = _sample_envelopes()
        engine = ReplayAlignmentEngine()
        replay = _sample_replay_chain()
        replay[3]["event_kind"] = "different"

        report = engine.align(
            timeline=_sample_timeline(),
            replay_event_chain=replay,
            evaluator_runtime_envelope=runtime_env,
            prior_equivalence_report={"equivalent": False},
        )

        self.assertIn("ordering", report.mismatch_domains)
        self.assertIn("replay_cursor", report.mismatch_domains)

    def test_envelope_diff_determinism(self) -> None:
        scena_env, runtime_env = _sample_envelopes()
        engine = ReplayAlignmentEngine()

        a = engine.diff_envelopes(scena_env, runtime_env)
        b = engine.diff_envelopes(scena_env, runtime_env)
        self.assertEqual(a, b)


class TestB32DistributedDebugging(unittest.TestCase):
    def test_lineage_lane_ordering(self) -> None:
        engine = DistributedDebuggingEngine()
        lanes = engine.build_lineage_lanes(_sample_timeline())

        self.assertEqual([item.event_id for item in lanes["partition"]], ["e4"])
        self.assertEqual([item.event_id for item in lanes["lease"]], ["e5"])
        self.assertEqual([item.event_id for item in lanes["reconcile"]], ["e7"])
        self.assertEqual([item.event_id for item in lanes["commit"]], ["e8"])

    def test_distributed_replay_alignment(self) -> None:
        engine = DistributedDebuggingEngine()
        aligned = engine.distributed_replay_alignment(_sample_timeline(), _sample_replay_chain())
        self.assertTrue(aligned)

    def test_distributed_replay_mismatch(self) -> None:
        engine = DistributedDebuggingEngine()
        replay = _sample_replay_chain()
        replay[4]["event_id"] = "different"
        aligned = engine.distributed_replay_alignment(_sample_timeline(), replay)
        self.assertFalse(aligned)


class TestB32ErrorRecoveryDebugging(unittest.TestCase):
    def test_error_breakpoint_and_recovery_step(self) -> None:
        scena_env, runtime_env = _sample_envelopes()
        session = RuntimeDebuggerSessionV1(
            timeline=tuple(_sample_timeline()),
            scena_evaluator_envelope=scena_env,
            evaluator_runtime_envelope=runtime_env,
            replay_event_chain=tuple(_sample_replay_chain()),
        )

        session.dispatch("debug.start")
        session.dispatch(
            "debug.addBreakpoint",
            {
                "breakpoint_id": "bp-error",
                "kind": "error",
                "error_family": "E-RUNTIME",
            },
        )

        idx = session.dispatch("debug.stepToError")
        self.assertEqual(idx, 6)

        recovery_idx = session.dispatch("debug.stepIn", {"allow_cross_mismatch": True})
        self.assertEqual(recovery_idx, 7)

    def test_error_envelope_inspection(self) -> None:
        inspector = EnvelopeInspectionEngine()
        report = inspector.inspect_error_envelope(
            {
                "code": "E-RUNTIME-STATE-TRANSITION",
                "message": "failure",
                "origin_phase": "execute",
                "transition_id": "t1",
                "route_id": "r1",
                "determinism_profile_id": "determinism.v1",
                "metadata": {"a": 1},
            }
        )
        self.assertTrue(report.required_fields_present)

    def test_distributed_error_inspection_with_session_panes(self) -> None:
        scena_env, runtime_env = _sample_envelopes()
        session = RuntimeDebuggerSessionV1(
            timeline=tuple(_sample_timeline()),
            scena_evaluator_envelope=scena_env,
            evaluator_runtime_envelope=runtime_env,
            replay_event_chain=tuple(_sample_replay_chain()),
        )
        session.dispatch("debug.start")
        pane_bundle = session.pane_bundle()

        self.assertIn("reconcile", pane_bundle.distributed.lanes)
        self.assertTrue(pane_bundle.envelope.scena_evaluator.required_fields_present)
        self.assertTrue(pane_bundle.envelope.evaluator_runtime.required_fields_present)


if __name__ == "__main__":
    unittest.main()
