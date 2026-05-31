"""X.4.11.4 cross-validation between runtime, expected outputs, and replay oracles."""

from __future__ import annotations

from copy import deepcopy
from pprint import pformat
import unittest
from typing import Any, Callable

from tests.fixtures.canonical_expected_outputs import EXPECTED_OUTPUTS
from tests.fixtures.canonical_replay_independent import INDEPENDENT_REPLAY_SNAPSHOTS
from tests.fixtures.canonical_replay_snapshots import REPLAY_SNAPSHOTS, canonicalize_snapshot, serialize_snapshot
from tests.full_pipeline.assertions import (
    assert_replay_snapshot_equal,
    assert_replay_snapshot_matches_expected_output,
    assert_replay_snapshot_schema_valid,
    extract_replay_snapshot,
)
from tests.full_pipeline.fixtures.mocks import FailureConfig, ViolationConfig
from tests.full_pipeline.harness import build_test_context, build_test_orchestrator, run_full_pipeline
from tests.full_pipeline.test_custom_stage_integration_x498 import _custom_integration_scena, _custom_pipeline_signal
from tests.full_pipeline.test_deterministic_replay_x499 import _deterministic_core_scena, _deterministic_signal
from tests.full_pipeline.test_error_storm_x4912 import _error_storm_scena, _error_storm_signal
from tests.full_pipeline.test_governor_blocked_pipeline_x494 import _governor_block_scena, _governor_violating_signal
from tests.full_pipeline.test_memory_failure_halt_vs_continue_x496 import (
    _memory_failing_signal,
    _memory_failure_continue_scena,
    _memory_failure_halt_scena,
)
from tests.full_pipeline.test_metadata_volume_stress_x4913 import _metadata_volume_scena, _metadata_volume_signal
from tests.full_pipeline.test_multi_turn_memory_persona_x492 import _multi_turn_scena, _signal_turn1, _signal_turn2, _signal_turn3
from tests.full_pipeline.test_persona_cluster_transitions_x497 import (
    _canonical_transition_scena,
    _cluster_failure_scena,
    _persona_failure_scena,
    _transition_signal,
)
from tests.full_pipeline.test_provider_failure_halt_vs_continue_x495 import (
    _provider_failing_signal,
    _provider_failure_continue_scena,
    _provider_failure_halt_scena,
)
from tests.full_pipeline.test_safety_blocked_pipeline_x493 import _safety_block_scena, _safety_violating_signal
from tests.full_pipeline.test_single_turn_happy_path_x491 import _happy_path_scena, _signal


RunFactory = Callable[[], Any]


def _run_once(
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


def _runtime_case_factories() -> dict[str, RunFactory]:
    def run_multi_turn() -> list[Any]:
        orchestrator = build_test_orchestrator()
        context = build_test_context()
        scena = _multi_turn_scena()
        return [
            run_full_pipeline(orchestrator, context, _signal_turn1(), scena),
            run_full_pipeline(orchestrator, context, _signal_turn2(), scena),
            run_full_pipeline(orchestrator, context, _signal_turn3(), scena),
        ]

    return {
        "happy_path": lambda: _run_once(signal=_signal(), scena=_happy_path_scena()),
        "safety_block": lambda: _run_once(
            signal=_safety_violating_signal(),
            scena=_safety_block_scena(),
            violations=ViolationConfig(violations={"safety": True}),
        ),
        "governor_block": lambda: _run_once(
            signal=_governor_violating_signal(),
            scena=_governor_block_scena(),
            violations=ViolationConfig(violations={"governor": True}),
        ),
        "provider_halt": lambda: _run_once(
            signal=_provider_failing_signal(),
            scena=_provider_failure_halt_scena(),
            failures=FailureConfig(failures={"provider": "mock_provider_failure"}),
        ),
        "provider_continue": lambda: _run_once(
            signal=_provider_failing_signal(),
            scena=_provider_failure_continue_scena(),
            failures=FailureConfig(failures={"provider": "mock_provider_failure"}),
        ),
        "memory_halt": lambda: _run_once(
            signal=_memory_failing_signal(),
            scena=_memory_failure_halt_scena(),
            failures=FailureConfig(failures={"memory": "mock_memory_failure"}),
        ),
        "memory_continue": lambda: _run_once(
            signal=_memory_failing_signal(),
            scena=_memory_failure_continue_scena(),
            failures=FailureConfig(failures={"memory": "mock_memory_failure"}),
        ),
        "persona_failure": lambda: _run_once(
            signal=_transition_signal(),
            scena=_persona_failure_scena(continue_on_error=False),
            failures=FailureConfig(failures={"persona": "mock_persona_failure"}),
        ),
        "cluster_failure": lambda: _run_once(
            signal=_transition_signal(),
            scena=_cluster_failure_scena(continue_on_error=False),
            failures=FailureConfig(failures={"cluster": "mock_cluster_failure"}),
        ),
        "persona_cluster": lambda: _run_once(
            signal=_transition_signal(enable_transition_formatting=True),
            scena=_canonical_transition_scena(),
        ),
        "custom_stages": lambda: _run_once(signal=_custom_pipeline_signal(), scena=_custom_integration_scena()),
        "replay_snapshot": lambda: _run_once(signal=_deterministic_signal(), scena=_deterministic_core_scena()),
        "multi_turn": run_multi_turn,
        "error_storm": lambda: _run_once(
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
        ),
        "metadata_volume": lambda: _run_once(signal=_metadata_volume_signal(), scena=_metadata_volume_scena()),
    }


def _find_first_diff(expected: Any, actual: Any, path: str = "root") -> tuple[str, Any, Any] | None:
    if type(expected) is not type(actual):
        return (path, expected, actual)

    if isinstance(expected, dict):
        expected_keys = list(expected.keys())
        actual_keys = list(actual.keys())
        if expected_keys != actual_keys:
            return (f"{path}.keys", expected_keys, actual_keys)
        for key in expected_keys:
            diff = _find_first_diff(expected[key], actual[key], f"{path}.{key}")
            if diff is not None:
                return diff
        return None

    if isinstance(expected, list):
        if len(expected) != len(actual):
            return (f"{path}.length", len(expected), len(actual))
        for index, (left, right) in enumerate(zip(expected, actual)):
            diff = _find_first_diff(left, right, f"{path}[{index}]")
            if diff is not None:
                return diff
        return None

    if expected != actual:
        return (path, expected, actual)
    return None


def _raise_oracle_mismatch(*, scenario: str, surface: str, expected: Any, actual: Any, suggestion: str, cause: str) -> None:
    diff = _find_first_diff(expected, actual)
    field, expected_value, actual_value = diff if diff is not None else ("unknown", expected, actual)
    raise AssertionError(
        "\n".join(
            [
                "Replay oracle mismatch:",
                f"  scenario: {scenario}",
                f"  surface: {surface}",
                f"  field: {field}",
                f"  expected: {pformat(expected_value)}",
                f"  actual:   {pformat(actual_value)}",
                f"  suggested_fix: {suggestion}",
                f"  cause: {cause}",
            ]
        )
    )


class TestReplayOracleCrossValidationX4114(unittest.TestCase):
    def test_cross_validation_matrix(self) -> None:
        for scenario, factory in _runtime_case_factories().items():
            with self.subTest(scenario=scenario):
                runtime_value = factory()

                runtime_snapshot = extract_replay_snapshot(runtime_value, scenario)
                assert_replay_snapshot_schema_valid(runtime_snapshot)

                try:
                    assert_replay_snapshot_matches_expected_output(runtime_snapshot, scenario)
                except AssertionError as exc:
                    _raise_oracle_mismatch(
                        scenario=scenario,
                        surface="runtime vs expected_output",
                        expected=EXPECTED_OUTPUTS[scenario],
                        actual=runtime_snapshot,
                        suggestion="fix runtime logic or update expected output canon if the behavior change is intentional",
                        cause=str(exc),
                    )

                try:
                    assert_replay_snapshot_equal(runtime_snapshot, scenario)
                except AssertionError as exc:
                    _raise_oracle_mismatch(
                        scenario=scenario,
                        surface="runtime vs replay_snapshot",
                        expected=REPLAY_SNAPSHOTS[scenario],
                        actual=runtime_snapshot,
                        suggestion="update canonical replay snapshot only if runtime and expected output canons are both correct",
                        cause=str(exc),
                    )

                try:
                    assert_replay_snapshot_matches_expected_output(REPLAY_SNAPSHOTS[scenario], scenario)
                except AssertionError as exc:
                    _raise_oracle_mismatch(
                        scenario=scenario,
                        surface="expected_output vs replay_snapshot",
                        expected=EXPECTED_OUTPUTS[scenario],
                        actual=REPLAY_SNAPSHOTS[scenario],
                        suggestion="align expected output and replay snapshot canons for this scenario",
                        cause=str(exc),
                    )

                canonical_value = deepcopy(REPLAY_SNAPSHOTS[scenario])
                independent_value = deepcopy(INDEPENDENT_REPLAY_SNAPSHOTS[scenario])
                if isinstance(canonical_value, list):
                    if len(canonical_value) != len(independent_value):
                        _raise_oracle_mismatch(
                            scenario=scenario,
                            surface="replay_snapshot vs independent_replay_fixture",
                            expected=independent_value,
                            actual=canonical_value,
                            suggestion="align multi-turn replay fixture lengths between canonical and independent sources",
                            cause="multi-turn fixture length mismatch",
                        )
                    for index, (canonical_item, independent_item) in enumerate(zip(canonical_value, independent_value)):
                        canonical = canonicalize_snapshot(canonical_item)
                        independent = canonicalize_snapshot(independent_item)
                        if serialize_snapshot(canonical) != serialize_snapshot(independent):
                            _raise_oracle_mismatch(
                                scenario=f"{scenario}[{index}]",
                                surface="replay_snapshot vs independent_replay_fixture",
                                expected=independent,
                                actual=canonical,
                                suggestion="update canonical replay snapshot imports or independent fixture data to remove drift",
                                cause="canonical and independent snapshot serializations differ",
                            )
                    continue

                if scenario == "error_storm":
                    for variant, canonical_item in canonical_value.items():
                        independent_item = independent_value[variant]
                        canonical = canonicalize_snapshot(canonical_item)
                        independent = canonicalize_snapshot(independent_item)
                        if serialize_snapshot(canonical) != serialize_snapshot(independent):
                            _raise_oracle_mismatch(
                                scenario=f"{scenario}.{variant}",
                                surface="replay_snapshot vs independent_replay_fixture",
                                expected=independent,
                                actual=canonical,
                                suggestion="update canonical replay snapshot imports or independent fixture data to remove drift",
                                cause="canonical and independent snapshot serializations differ",
                            )
                    continue

                canonical = canonicalize_snapshot(canonical_value)
                independent = canonicalize_snapshot(independent_value)
                if serialize_snapshot(canonical) != serialize_snapshot(independent):
                    _raise_oracle_mismatch(
                        scenario=scenario,
                        surface="replay_snapshot vs independent_replay_fixture",
                        expected=independent,
                        actual=canonical,
                        suggestion="update canonical replay snapshot imports or independent fixture data to remove drift",
                        cause="canonical and independent snapshot serializations differ",
                    )


if __name__ == "__main__":
    unittest.main()