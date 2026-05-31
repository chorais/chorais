"""X.4.11.2 canonical persona/cluster failure assertions."""

from __future__ import annotations

import unittest
from datetime import datetime, timezone
from types import SimpleNamespace

from chorais.execution.orchestrator import FixedClock, OrchestratorFinalizationRuntime, ScenaOrchestratorRuntime
from tests.full_pipeline.assertions import (
    assert_replay_snapshot_equal,
    assert_replay_snapshot_matches_expected_output,
    assert_replay_snapshot_schema_valid,
    extract_replay_snapshot,
)
from tests.unit.test_orchestrator_cross_subsystem_progression_x486 import (
    _Context,
    _DeterministicGovernorRuntime,
    _DeterministicIngressRuntime,
    _DeterministicMemoryRuntime,
    _DeterministicProviderRuntime,
    _DeterministicSafetyRuntime,
    _build_graph,
    _signal,
)


def _build_runtime() -> ScenaOrchestratorRuntime:
    calls: list[str] = []
    fixed_time = datetime(2026, 1, 1, 0, 0, tzinfo=timezone.utc)
    return ScenaOrchestratorRuntime(
        ingress_runtime=_DeterministicIngressRuntime(calls),
        safety_runtime=_DeterministicSafetyRuntime(calls),
        governor_runtime=_DeterministicGovernorRuntime(calls),
        provider_runtime=_DeterministicProviderRuntime(calls),
        memory_runtime=_DeterministicMemoryRuntime(calls),
        clock=FixedClock(fixed_time),
    )


def _run_case(*, fail_persona: bool = False, fail_cluster: bool = False) -> SimpleNamespace:
    runtime = _build_runtime()
    finalizer = OrchestratorFinalizationRuntime()
    context = _Context(fail_persona=fail_persona, fail_cluster=fail_cluster)
    decision = runtime.run(context, _signal(), _build_graph())
    payload = finalizer.finalize(context, decision)
    return SimpleNamespace(decision=decision, payload=payload, context=context)


class TestCanonicalPersonaClusterFailureX4112(unittest.TestCase):
    def test_persona_failure_matches_canonical_expected_output(self) -> None:
        run = _run_case(fail_persona=True)
        snapshot = extract_replay_snapshot(run, "persona_failure")
        assert_replay_snapshot_matches_expected_output(snapshot, "persona_failure")

    def test_cluster_failure_matches_canonical_expected_output(self) -> None:
        run = _run_case(fail_cluster=True)
        snapshot = extract_replay_snapshot(run, "cluster_failure")
        assert_replay_snapshot_matches_expected_output(snapshot, "cluster_failure")

    def test_persona_failure_replay_snapshot_matches_canon(self) -> None:
        run = _run_case(fail_persona=True)
        snapshot = extract_replay_snapshot(run, "persona_failure")
        assert_replay_snapshot_schema_valid(snapshot)
        assert_replay_snapshot_equal(snapshot, "persona_failure")

    def test_cluster_failure_replay_snapshot_matches_canon(self) -> None:
        run = _run_case(fail_cluster=True)
        snapshot = extract_replay_snapshot(run, "cluster_failure")
        assert_replay_snapshot_schema_valid(snapshot)
        assert_replay_snapshot_equal(snapshot, "cluster_failure")

    def test_persona_cluster_failure_is_ordering_independent(self) -> None:
        persona_after_cluster = _run_case(fail_persona=True)
        cluster_after_persona = _run_case(fail_cluster=True)

        cluster_then_persona = _run_case(fail_cluster=True)
        persona_then_cluster = _run_case(fail_persona=True)

        first_persona_snapshot = extract_replay_snapshot(persona_after_cluster, "persona_failure")
        second_persona_snapshot = extract_replay_snapshot(persona_then_cluster, "persona_failure")
        self.assertEqual(first_persona_snapshot, second_persona_snapshot)

        first_cluster_snapshot = extract_replay_snapshot(cluster_after_persona, "cluster_failure")
        second_cluster_snapshot = extract_replay_snapshot(cluster_then_persona, "cluster_failure")
        self.assertEqual(first_cluster_snapshot, second_cluster_snapshot)

    def test_persona_cluster_failure_does_not_mutate_state(self) -> None:
        persona_run = _run_case(fail_persona=True)
        self.assertEqual(persona_run.context.persona_id, "Persona@A")
        self.assertEqual(persona_run.context.cluster_id, "Cluster@A")

        cluster_run = _run_case(fail_cluster=True)
        self.assertEqual(cluster_run.context.persona_id, "Persona@B")
        self.assertEqual(cluster_run.context.cluster_id, "Cluster@A")


if __name__ == "__main__":
    unittest.main()
