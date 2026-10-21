from __future__ import annotations

from tests.fixtures.debugger_payloads import debugger_envelope_payloads as _sample_envelopes
from chorais.runtime.runtime_debugger_v1 import (
    Breakpoint,
    RuntimeDebuggerSessionV1,
    StateCaptureEngine,
)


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
                "partition_key": "partition.fastlane",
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
                "lease_key": "lease.fastlane",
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
                "reconcile_key": "reconcile.fastlane",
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
                "commit_key": "commit.fastlane",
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


def _build_session() -> RuntimeDebuggerSessionV1:
    scena_env, runtime_env = _sample_envelopes()
    return RuntimeDebuggerSessionV1(
        timeline=tuple(_timeline()),
        scena_evaluator_envelope=scena_env,
        evaluator_runtime_envelope=runtime_env,
        replay_event_chain=tuple(_replay_chain()),
    )


def test_fastlane_debugger_stability_step_and_breakpoint_sequence() -> None:
    a = _build_session()
    b = _build_session()

    for session in (a, b):
        session.dispatch("debug.start")
        session.dispatch(
            "debug.addBreakpoint",
            {
                "breakpoint_id": "bp-error",
                "kind": "error",
                "error_family": "E-RUNTIME",
            },
        )

    seq_a = [
        a.dispatch("debug.stepIn"),
        a.dispatch("debug.stepToEvaluatorCall"),
        a.dispatch("debug.stepToRuntimeTransition"),
        a.dispatch("debug.stepToDistributedEvent"),
        a.dispatch("debug.stepToError"),
    ]
    seq_b = [
        b.dispatch("debug.stepIn"),
        b.dispatch("debug.stepToEvaluatorCall"),
        b.dispatch("debug.stepToRuntimeTransition"),
        b.dispatch("debug.stepToDistributedEvent"),
        b.dispatch("debug.stepToError"),
    ]

    assert seq_a == seq_b


def test_fastlane_debugger_stability_snapshot_digests() -> None:
    scena_env, runtime_env = _sample_envelopes()
    capture_engine = StateCaptureEngine()
    event = _timeline()[4]

    first = capture_engine.capture(
        event=event,
        event_index=4,
        scena_evaluator_envelope=scena_env,
        evaluator_runtime_envelope=runtime_env,
    )
    second = capture_engine.capture(
        event=event,
        event_index=4,
        scena_evaluator_envelope=scena_env,
        evaluator_runtime_envelope=runtime_env,
    )

    assert [item.digest for item in first] == [item.digest for item in second]


def test_fastlane_debugger_stability_replay_alignment_and_diff() -> None:
    a = _build_session()
    b = _build_session()

    a.dispatch("debug.start")
    b.dispatch("debug.start")

    report_a = a.dispatch("debug.compareReplay")
    report_b = b.dispatch("debug.compareReplay")

    assert report_a.aligned_cursor == report_b.aligned_cursor
    assert report_a.mismatch_domains == report_b.mismatch_domains

    diff_a = a.dispatch("debug.diffEnvelope")
    diff_b = b.dispatch("debug.diffEnvelope")
    assert diff_a == diff_b


def test_fastlane_debugger_stability_distributed_lanes() -> None:
    session = _build_session()
    session.dispatch("debug.start")
    pane = session.pane_bundle()

    assert [e.event_id for e in pane.distributed.lanes["partition"]] == ["e4"]
    assert [e.event_id for e in pane.distributed.lanes["lease"]] == ["e5"]
    assert [e.event_id for e in pane.distributed.lanes["reconcile"]] == ["e7"]
    assert [e.event_id for e in pane.distributed.lanes["commit"]] == ["e8"]


def test_fastlane_debugger_stability_dark_mismatch_gate_behavior() -> None:
    scena_env, runtime_env = _sample_envelopes()
    replay_short = tuple(_replay_chain()[:3])

    a = RuntimeDebuggerSessionV1(
        timeline=tuple(_timeline()),
        scena_evaluator_envelope=scena_env,
        evaluator_runtime_envelope=runtime_env,
        replay_event_chain=replay_short,
        replay_equivalence_report={"equivalent": False},
    )
    b = RuntimeDebuggerSessionV1(
        timeline=tuple(_timeline()),
        scena_evaluator_envelope=scena_env,
        evaluator_runtime_envelope=runtime_env,
        replay_event_chain=replay_short,
        replay_equivalence_report={"equivalent": False},
    )

    for session in (a, b):
        session.dispatch("debug.start")
        session.dispatch("debug.compareReplay")
        session.cursor_index = 2

    blocked_a = a.dispatch("debug.stepIn")
    blocked_b = b.dispatch("debug.stepIn")
    allowed_a = a.dispatch("debug.stepIn", {"allow_cross_mismatch": True})
    allowed_b = b.dispatch("debug.stepIn", {"allow_cross_mismatch": True})

    assert (blocked_a, allowed_a) == (blocked_b, allowed_b)
