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
        name="RuntimeDebuggerDark",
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


class TestB321DarkDriftAndMismatch(unittest.TestCase):
    def test_ordering_drift_mismatch_domain_is_deterministic(self) -> None:
        _, runtime_env = _sample_envelopes()
        replay = _replay_chain()
        replay[3]["event_kind"] = "unexpected_kind"

        engine = ReplayAlignmentEngine()
        first = engine.align(
            timeline=_timeline(),
            replay_event_chain=replay,
            evaluator_runtime_envelope=runtime_env,
            prior_equivalence_report={"equivalent": False},
        )
        second = engine.align(
            timeline=_timeline(),
            replay_event_chain=replay,
            evaluator_runtime_envelope=runtime_env,
            prior_equivalence_report={"equivalent": False},
        )

        self.assertIn("ordering", first.mismatch_domains)
        self.assertIn("replay_cursor", first.mismatch_domains)
        self.assertEqual(first.mismatch_domains, second.mismatch_domains)

    def test_metadata_and_digest_drift(self) -> None:
        _, runtime_env = _sample_envelopes()
        broken_env = dict(runtime_env)
        broken_meta = dict(broken_env.get("metadata", {}))
        broken_meta["replay"] = {
            "mode": "strict",
            "semantic_digest": "",
            "ordering_digest": "",
            "transition_vector_digest": "",
        }
        broken_meta["determinism_profile"] = {
            "profile_id": "determinism.debugger.v1",
            "ordering_profile": "source-order+lexical",
            "canonicalization_version": "1.0",
            "semantic_digest": "",
            "metadata_digest": "",
        }
        broken_env["metadata"] = broken_meta

        engine = ReplayAlignmentEngine()
        report = engine.align(
            timeline=_timeline(),
            replay_event_chain=_replay_chain(),
            evaluator_runtime_envelope=broken_env,
            prior_equivalence_report={"equivalent": True},
        )

        self.assertIn("metadata", report.mismatch_domains)
        self.assertFalse(report.digest_equal)

    def test_distributed_drift_and_divergence(self) -> None:
        engine = DistributedDebuggingEngine()
        replay = _replay_chain()
        replay[4]["event_id"] = "drifted"

        first = engine.distributed_replay_alignment(_timeline(), replay)
        second = engine.distributed_replay_alignment(_timeline(), replay)

        self.assertFalse(first)
        self.assertEqual(first, second)


class TestB321DarkInvalidEnvelopes(unittest.TestCase):
    def test_missing_persona_capability_and_determinism_markers(self) -> None:
        inspector = EnvelopeInspectionEngine()
        scena_env, runtime_env = _sample_envelopes()

        broken_scena = dict(scena_env)
        broken_scena_meta = dict(broken_scena["metadata"])
        del broken_scena_meta["persona"]
        del broken_scena_meta["capability"]
        broken_scena["metadata"] = broken_scena_meta

        broken_runtime = dict(runtime_env)
        broken_runtime_meta = dict(broken_runtime["metadata"])
        del broken_runtime_meta["determinism_profile"]
        del broken_runtime_meta["distributed"]
        broken_runtime["metadata"] = broken_runtime_meta

        scena_report = inspector.inspect_scena_evaluator(broken_scena)
        runtime_report = inspector.inspect_evaluator_runtime(broken_runtime)

        self.assertFalse(scena_report.required_fields_present)
        self.assertIn("persona", scena_report.missing_fields)
        self.assertIn("capability", scena_report.missing_fields)
        self.assertFalse(runtime_report.required_fields_present)
        self.assertIn("determinism_profile", runtime_report.missing_fields)
        self.assertIn("distributed", runtime_report.missing_fields)

    def test_malformed_error_envelope_is_reported_deterministically(self) -> None:
        inspector = EnvelopeInspectionEngine()
        malformed = {"code": "E-RUNTIME-STATE-TRANSITION", "message": "broken"}

        first = inspector.inspect_error_envelope(malformed)
        second = inspector.inspect_error_envelope(malformed)

        self.assertFalse(first.required_fields_present)
        self.assertEqual(first.missing_fields, second.missing_fields)
        self.assertIn("origin_phase", first.missing_fields)


class TestB321DarkBreakpointConflicts(unittest.TestCase):
    def test_overlapping_breakpoints_are_deterministically_ordered(self) -> None:
        engine = BreakpointEngine()
        event = _timeline()[4]
        engine.add(Breakpoint(breakpoint_id="bp-z", kind="distributed"))
        engine.add(Breakpoint(breakpoint_id="bp-a", kind="metadata", metadata_path="partition_key", expected_value="partition.alpha"))
        engine.add(Breakpoint(breakpoint_id="bp-b", kind="conditional", condition={"stage_id": "effective__2", "kind": "partition"}))

        hits_first = [hit.breakpoint_id for hit in engine.matching_hits(event, 4)]
        hits_second = [hit.breakpoint_id for hit in engine.matching_hits(event, 4)]

        self.assertEqual(hits_first, hits_second)
        self.assertEqual(hits_first, ["bp-z", "bp-a", "bp-b"])

    def test_conflicting_metadata_breakpoints(self) -> None:
        engine = BreakpointEngine()
        event = _timeline()[4]
        engine.add(Breakpoint(breakpoint_id="bp-match", kind="metadata", metadata_path="partition_key", expected_value="partition.alpha"))
        engine.add(Breakpoint(breakpoint_id="bp-no-match", kind="metadata", metadata_path="partition_key", expected_value="partition.beta"))

        hits = [hit.breakpoint_id for hit in engine.matching_hits(event, 4)]
        self.assertEqual(hits, ["bp-match"])

    def test_ambiguous_distributed_breakpoints(self) -> None:
        engine = BreakpointEngine()
        event = _timeline()[7]
        engine.add(Breakpoint(breakpoint_id="bp-dist-a", kind="distributed"))
        engine.add(Breakpoint(breakpoint_id="bp-dist-b", kind="distributed"))

        hits = [hit.breakpoint_id for hit in engine.matching_hits(event, 7)]
        self.assertEqual(hits, ["bp-dist-a", "bp-dist-b"])


class TestB321DarkCursorBehavior(unittest.TestCase):
    def test_mismatch_blocks_cursor_until_ack(self) -> None:
        scena_env, runtime_env = _sample_envelopes()

        replay = _replay_chain()[:3]
        session = RuntimeDebuggerSessionV1(
            timeline=tuple(_timeline()),
            scena_evaluator_envelope=scena_env,
            evaluator_runtime_envelope=runtime_env,
            replay_event_chain=tuple(replay),
            replay_equivalence_report={"equivalent": False},
        )

        session.dispatch("debug.start")
        report = session.dispatch("debug.compareReplay")
        self.assertTrue(report.mismatch_domains)

        session.cursor_index = 2
        blocked = session.dispatch("debug.stepIn")
        allowed = session.dispatch("debug.stepIn", {"allow_cross_mismatch": True})

        self.assertEqual(blocked, 3)
        self.assertEqual(allowed, 4)


class TestB321DarkDistributedDivergence(unittest.TestCase):
    def test_lineage_divergence_reconcile_mismatch_partition_drift(self) -> None:
        engine = DistributedDebuggingEngine()
        timeline = _timeline()
        replay = _replay_chain()
        replay[4]["metadata"]["partition_key"] = "partition.beta"
        replay[7]["metadata"]["reconcile_key"] = "reconcile.beta"
        replay[8]["metadata"]["commit_key"] = "commit.beta"
        replay[4]["event_id"] = "e4-drift"

        timeline_lanes = engine.build_lineage_lanes(timeline)
        replay_lanes = engine.build_lineage_lanes(replay)  # type: ignore[arg-type]
        self.assertNotEqual(
            timeline_lanes["partition"][0].metadata.get("partition_key"),
            replay_lanes["partition"][0].metadata.get("partition_key"),
        )

        aligned_first = engine.distributed_replay_alignment(timeline, replay)
        aligned_second = engine.distributed_replay_alignment(timeline, replay)

        self.assertFalse(aligned_first)
        self.assertEqual(aligned_first, aligned_second)


if __name__ == "__main__":
    unittest.main()
