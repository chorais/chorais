"""Unit tests for X.4.9.14 — Full Pipeline Regression Suite.

This module provides the canonical single-entry regression battery for all
major X.4.9 full-pipeline scenarios.
"""

from __future__ import annotations

import unittest
from collections import OrderedDict
from typing import Any, Callable

from tests.fixtures.canonical_replay_snapshots import iter_stages
from tests.full_pipeline.assertions import (
    extract_replay_snapshot,
    assert_replay_snapshot_equal,
    assert_replay_snapshot_matches_expected_output,
    assert_replay_snapshot_schema_valid,
)
from tests.full_pipeline.fixtures.mocks import FailureConfig, ViolationConfig
from tests.full_pipeline.harness import (
    build_test_context,
    build_test_orchestrator,
    run_full_pipeline,
)
from tests.full_pipeline.test_custom_stage_integration_x498 import (
    _custom_integration_scena,
    _custom_pipeline_signal,
)
from tests.full_pipeline.test_deterministic_replay_x499 import (
    _deterministic_core_scena,
    _deterministic_signal,
)
from tests.full_pipeline.test_error_storm_x4912 import (
    _error_storm_scena,
    _error_storm_signal,
)
from tests.full_pipeline.test_governor_blocked_pipeline_x494 import (
    _governor_block_scena,
    _governor_violating_signal,
)
from tests.full_pipeline.test_long_pipeline_stress_x4910 import (
    _long_pipeline_scena,
    _stress_signal,
)
from tests.full_pipeline.test_memory_failure_halt_vs_continue_x496 import (
    _memory_failing_signal,
    _memory_failure_continue_scena,
    _memory_failure_halt_scena,
)
from tests.full_pipeline.test_metadata_volume_stress_x4913 import (
    _metadata_volume_scena,
    _metadata_volume_signal,
)
from tests.full_pipeline.test_multi_turn_memory_persona_x492 import (
    _multi_turn_scena,
    _signal_turn1,
    _signal_turn2,
    _signal_turn3,
)
from tests.full_pipeline.test_multi_turn_multi_persona_cluster_x4911 import (
    _canonical_signals,
    _multi_turn_multi_persona_cluster_scena,
)
from tests.full_pipeline.test_persona_cluster_transitions_x497 import (
    _canonical_transition_scena,
    _transition_signal,
)
from tests.full_pipeline.test_provider_failure_halt_vs_continue_x495 import (
    _provider_failing_signal,
    _provider_failure_continue_scena,
    _provider_failure_halt_scena,
)
from tests.full_pipeline.test_safety_blocked_pipeline_x493 import (
    _safety_block_scena,
    _safety_violating_signal,
)
from tests.full_pipeline.test_single_turn_happy_path_x491 import _happy_path_scena, _signal


ScenarioFn = Callable[[unittest.TestCase], list[Any]]


def _run_single(
    *,
    signal: Any,
    scena: dict[str, object],
    failures: FailureConfig | None = None,
    violations: ViolationConfig | None = None,
) -> Any:
    return run_full_pipeline(
        build_test_orchestrator(failures=failures, violations=violations),
        build_test_context(),
        signal,
        scena,
    )


def _run_multi_turn(
    *,
    signals: list[Any],
    scena: dict[str, object],
    failures: FailureConfig | None = None,
    violations: ViolationConfig | None = None,
) -> list[Any]:
    orchestrator = build_test_orchestrator(failures=failures, violations=violations)
    context = build_test_context()
    return [run_full_pipeline(orchestrator, context, signal, scena) for signal in signals]


def _scenario_happy_path(testcase: unittest.TestCase) -> list[Any]:
    run = _run_single(signal=_signal(), scena=_happy_path_scena())
    testcase.assertTrue(run.decision.is_allowed)
    testcase.assertEqual(
        [result.stage.name for result in run.decision.stage_results],
        ["ingress", "safety", "governor", "provider", "memory", "persona", "cluster", "finalize"],
    )
    return [run]


def _scenario_multi_turn_memory_persona(testcase: unittest.TestCase) -> list[Any]:
    runs = _run_multi_turn(
        signals=[_signal_turn1(), _signal_turn2(), _signal_turn3()],
        scena=_multi_turn_scena(),
    )
    testcase.assertEqual(len(runs), 3)
    testcase.assertEqual(runs[-1].context.metadata.get("memory", {}).get("call_count"), 3)
    testcase.assertEqual(runs[-1].decision.persona_transition, "Persona@Engaged")
    return runs


def _scenario_safety_block(testcase: unittest.TestCase) -> list[Any]:
    run = _run_single(
        signal=_safety_violating_signal(),
        scena=_safety_block_scena(),
        violations=ViolationConfig(violations={"safety": True}),
    )
    testcase.assertFalse(run.decision.is_allowed)
    testcase.assertEqual(run.decision.metadata.get("blocked_at_stage"), "safety")
    testcase.assertEqual([result.stage.name for result in run.decision.stage_results], ["ingress", "safety"])
    return [run]


def _scenario_governor_block(testcase: unittest.TestCase) -> list[Any]:
    run = _run_single(
        signal=_governor_violating_signal(),
        scena=_governor_block_scena(),
        violations=ViolationConfig(violations={"governor": True}),
    )
    testcase.assertFalse(run.decision.is_allowed)
    testcase.assertEqual(run.decision.metadata.get("blocked_at_stage"), "ingress")
    testcase.assertEqual([result.stage.name for result in run.decision.stage_results], ["ingress"])
    return [run]


def _scenario_provider_failure_halt(testcase: unittest.TestCase) -> list[Any]:
    run = _run_single(
        signal=_provider_failing_signal(),
        scena=_provider_failure_halt_scena(),
        failures=FailureConfig(failures={"provider": "mock_provider_failure"}),
    )
    testcase.assertFalse(run.decision.is_allowed)
    testcase.assertEqual(run.decision.metadata.get("blocked_at_stage"), "provider")
    testcase.assertEqual(
        [result.stage.name for result in run.decision.stage_results],
        ["ingress", "safety", "governor", "provider"],
    )
    return [run]


def _scenario_provider_failure_continue(testcase: unittest.TestCase) -> list[Any]:
    run = _run_single(
        signal=_provider_failing_signal(),
        scena=_provider_failure_continue_scena(),
        failures=FailureConfig(failures={"provider": "mock_provider_failure"}),
    )
    testcase.assertTrue(run.decision.is_allowed)
    testcase.assertEqual(len(run.decision.stage_results), 8)
    testcase.assertEqual(run.payload.get("output"), "provider_error_fallback")
    return [run]


def _scenario_memory_failure_halt(testcase: unittest.TestCase) -> list[Any]:
    run = _run_single(
        signal=_memory_failing_signal(),
        scena=_memory_failure_halt_scena(),
        failures=FailureConfig(failures={"memory": "mock_memory_failure"}),
    )
    testcase.assertFalse(run.decision.is_allowed)
    testcase.assertEqual(run.decision.metadata.get("blocked_at_stage"), "memory")
    testcase.assertEqual(
        [result.stage.name for result in run.decision.stage_results],
        ["ingress", "safety", "governor", "provider", "memory"],
    )
    return [run]


def _scenario_memory_failure_continue(testcase: unittest.TestCase) -> list[Any]:
    run = _run_single(
        signal=_memory_failing_signal(),
        scena=_memory_failure_continue_scena(),
        failures=FailureConfig(failures={"memory": "mock_memory_failure"}),
    )
    testcase.assertTrue(run.decision.is_allowed)
    testcase.assertEqual(len(run.decision.stage_results), 8)
    testcase.assertEqual(run.payload.get("output"), "memory_error_fallback")
    return [run]


def _scenario_persona_cluster_transitions(testcase: unittest.TestCase) -> list[Any]:
    run = _run_single(
        signal=_transition_signal(enable_transition_formatting=True),
        scena=_canonical_transition_scena(),
    )
    testcase.assertTrue(run.decision.is_allowed)
    testcase.assertEqual(run.decision.persona_transition, "Persona@A")
    testcase.assertEqual(run.decision.cluster_transition, "Cluster@A")
    return [run]


def _scenario_custom_stage_integration(testcase: unittest.TestCase) -> list[Any]:
    run = _run_single(
        signal=_custom_pipeline_signal(),
        scena=_custom_integration_scena(),
    )
    testcase.assertTrue(run.decision.is_allowed)
    testcase.assertEqual(run.decision.persona_transition, "Persona@Custom")
    testcase.assertEqual(run.decision.cluster_transition, "Cluster@Custom")
    testcase.assertIn("custom_stages", run.context.metadata)
    return [run]


def _scenario_deterministic_core_replay(testcase: unittest.TestCase) -> list[Any]:
    run = _run_single(
        signal=_deterministic_signal(),
        scena=_deterministic_core_scena(),
    )
    testcase.assertTrue(run.decision.is_allowed)
    testcase.assertEqual(
        [result.stage.stage_type for result in run.decision.stage_results],
        ["ingress", "safety", "governor", "provider", "memory", "persona", "cluster", "finalize"],
    )
    return [run]


def _scenario_long_pipeline_stress(testcase: unittest.TestCase) -> list[Any]:
    run = _run_single(
        signal=_stress_signal(),
        scena=_long_pipeline_scena(),
    )
    testcase.assertTrue(run.decision.is_allowed)
    testcase.assertEqual(len(run.decision.stage_results), 24)
    testcase.assertIn("custom_stages", run.context.metadata)

    snapshot = extract_replay_snapshot(run)
    testcase.assertEqual(snapshot.get("version"), "1.1")
    testcase.assertIn("stage_sequence", snapshot)
    testcase.assertEqual(len(list(iter_stages(snapshot))), len(snapshot["stage_sequence"]))
    return [run]


def _scenario_multi_turn_multi_persona_cluster(testcase: unittest.TestCase) -> list[Any]:
    runs = _run_multi_turn(
        signals=_canonical_signals(),
        scena=_multi_turn_multi_persona_cluster_scena(),
    )
    testcase.assertEqual(len(runs), 15)
    testcase.assertEqual(runs[-1].decision.persona_transition, "Persona@C")
    testcase.assertEqual(runs[-1].decision.cluster_transition, "Cluster@C")
    testcase.assertEqual(runs[-1].context.metadata.get("memory", {}).get("call_count"), 15)
    return runs


def _scenario_error_storm(testcase: unittest.TestCase) -> list[Any]:
    run = _run_single(
        signal=_error_storm_signal(),
        scena=_error_storm_scena(),
        failures=FailureConfig(
            failures={
                "provider": "mock_provider_failure",
                "memory": "mock_memory_failure",
                "persona": "mock_persona_failure",
                "cluster": "mock_cluster_failure",
            }
        ),
        violations=ViolationConfig(violations={"safety": True, "governor": True}),
    )
    testcase.assertFalse(run.decision.is_allowed)
    testcase.assertEqual(run.decision.metadata.get("blocked_at_stage"), "ingress")
    testcase.assertEqual([result.stage.name for result in run.decision.stage_results], ["ingress"])
    return [run]


def _assert_runs_equal(testcase: unittest.TestCase, name: str, run1: Any, run2: Any) -> None:
    testcase.assertEqual(run1.decision.is_allowed, run2.decision.is_allowed)
    testcase.assertEqual(run1.payload, run2.payload)
    testcase.assertEqual(
        [result.stage.name for result in run1.decision.stage_results],
        [result.stage.name for result in run2.decision.stage_results],
    )
    meta1 = dict(run1.context.metadata)
    meta2 = dict(run2.context.metadata)
    # Orchestrator metadata includes volatile timing values; compare stable namespaces only.
    meta1.pop("orchestrator", None)
    meta2.pop("orchestrator", None)
    testcase.assertEqual(meta1, meta2)


def _scenario_metadata_volume_stress(testcase: unittest.TestCase) -> list[Any]:
    run = _run_single(
        signal=_metadata_volume_signal(),
        scena=_metadata_volume_scena(),
    )
    testcase.assertTrue(run.decision.is_allowed)
    testcase.assertTrue(run.context.metadata.get("metadata_volume"))
    for namespace in ("ingress", "safety", "governor", "provider", "memory", "persona", "cluster"):
        testcase.assertIn("volume", run.context.metadata.get(namespace, {}))
    return [run]


SCENARIOS: OrderedDict[str, ScenarioFn] = OrderedDict(
    (
        ("happy_path", _scenario_happy_path),
        ("multi_turn_memory_persona", _scenario_multi_turn_memory_persona),
        ("safety_block", _scenario_safety_block),
        ("governor_block", _scenario_governor_block),
        ("provider_failure_halt", _scenario_provider_failure_halt),
        ("provider_failure_continue", _scenario_provider_failure_continue),
        ("memory_failure_halt", _scenario_memory_failure_halt),
        ("memory_failure_continue", _scenario_memory_failure_continue),
        ("persona_cluster_transitions", _scenario_persona_cluster_transitions),
        ("custom_stage_integration", _scenario_custom_stage_integration),
        ("deterministic_core_replay", _scenario_deterministic_core_replay),
        ("long_pipeline_stress", _scenario_long_pipeline_stress),
        ("multi_turn_multi_persona_cluster", _scenario_multi_turn_multi_persona_cluster),
        ("error_storm", _scenario_error_storm),
        ("metadata_volume_stress", _scenario_metadata_volume_stress),
    )
)


CANONICAL_REPLAY_KEYS: dict[str, str] = {
    "happy_path": "happy_path",
    "multi_turn_memory_persona": "multi_turn",
    "safety_block": "safety_block",
    "governor_block": "governor_block",
    "provider_failure_halt": "provider_halt",
    "provider_failure_continue": "provider_continue",
    "memory_failure_halt": "memory_halt",
    "memory_failure_continue": "memory_continue",
    "persona_cluster_transitions": "persona_cluster",
    "custom_stage_integration": "custom_stages",
    "deterministic_core_replay": "replay_snapshot",
    "error_storm": "error_storm",
    "metadata_volume_stress": "metadata_volume",
}


class TestFullPipelineRegressionSuiteX4914(unittest.TestCase):
    """Canonical X.4.9 capstone regression suite across all major scenarios."""

    def _run_all_scenarios(self) -> OrderedDict[str, list[Any]]:
        results: OrderedDict[str, list[Any]] = OrderedDict()
        for name, scenario_fn in SCENARIOS.items():
            with self.subTest(name=name):
                results[name] = scenario_fn(self)
        return results

    def test_regression_suite_runs_all_scenarios(self) -> None:
        results = self._run_all_scenarios()
        self.assertEqual(set(results.keys()), set(SCENARIOS.keys()))
        for name, runs in results.items():
            self.assertGreater(len(runs), 0, f"scenario {name} should return at least one run")

    def test_regression_suite_each_scenario_is_deterministic(self) -> None:
        for name, scenario_fn in SCENARIOS.items():
            with self.subTest(name=name):
                run_set_1 = scenario_fn(self)
                run_set_2 = scenario_fn(self)
                self.assertEqual(len(run_set_1), len(run_set_2))
                for run1, run2 in zip(run_set_1, run_set_2):
                    _assert_runs_equal(self, name, run1, run2)

    def test_regression_suite_global_determinism(self) -> None:
        results_run1 = self._run_all_scenarios()
        results_run2 = self._run_all_scenarios()

        self.assertEqual(list(results_run1.keys()), list(results_run2.keys()))
        for name in results_run1:
            with self.subTest(name=name):
                runs1 = results_run1[name]
                runs2 = results_run2[name]
                self.assertEqual(len(runs1), len(runs2))
                for run1, run2 in zip(runs1, runs2):
                    _assert_runs_equal(self, name, run1, run2)

    def test_regression_suite_no_state_leakage(self) -> None:
        results = self._run_all_scenarios()

        first_context_ids = [id(runs[0].context) for runs in results.values() if runs]
        self.assertEqual(len(first_context_ids), len(set(first_context_ids)))

        for name, runs in results.items():
            with self.subTest(name=name):
                for run in runs:
                    metadata = run.context.metadata
                    if name != "metadata_volume_stress":
                        self.assertFalse(bool(metadata.get("metadata_volume")))
                    if name not in {"custom_stage_integration", "long_pipeline_stress"}:
                        self.assertNotIn("custom_stages", metadata)

    def test_regression_suite_metadata_integrity(self) -> None:
        results = self._run_all_scenarios()

        for name, runs in results.items():
            for index, run in enumerate(runs):
                with self.subTest(name=name, turn=index):
                    metadata = run.context.metadata
                    self.assertIsInstance(metadata, dict)
                    self.assertIn("orchestrator", metadata)
                    self.assertIsInstance(metadata.get("orchestrator"), dict)

                    for namespace, namespace_value in metadata.items():
                        if namespace == "metadata_volume":
                            self.assertIsInstance(namespace_value, bool)
                            continue
                        if isinstance(namespace_value, dict):
                            if "call_count" in namespace_value:
                                self.assertIsInstance(namespace_value["call_count"], int)
                                self.assertGreater(namespace_value["call_count"], 0)
                            continue

                        # Custom-stage helpers intentionally project deterministic scalar outputs.
                        self.assertIn(
                            namespace,
                            {"preprocess_output", "postprocess_output", "analytics_result"},
                        )
                        self.assertIsInstance(namespace_value, str)

                    self.assertGreater(len(run.decision.stage_results), 0)

    def test_regression_suite_uses_canonical_replay_assertions(self) -> None:
        results = self._run_all_scenarios()

        for scenario_name, runs in results.items():
            if scenario_name not in CANONICAL_REPLAY_KEYS:
                continue
            with self.subTest(name=scenario_name):
                replay_key = CANONICAL_REPLAY_KEYS[scenario_name]
                replay_input: Any = runs[0] if len(runs) == 1 else runs
                replay_snapshot = extract_replay_snapshot(replay_input, replay_key)
                assert_replay_snapshot_schema_valid(replay_snapshot)
                assert_replay_snapshot_equal(replay_snapshot, replay_key)
                assert_replay_snapshot_matches_expected_output(replay_snapshot, replay_key)


if __name__ == "__main__":
    unittest.main()