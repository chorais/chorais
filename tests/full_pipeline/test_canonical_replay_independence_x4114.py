"""X.4.11.4 tests for replay oracle independence and cross-validation."""

from __future__ import annotations

import ast
from copy import deepcopy
from pathlib import Path
import unittest
from typing import Any

from tests.fixtures.canonical_expected_outputs import EXPECTED_OUTPUTS
from tests.fixtures.canonical_replay_independent import INDEPENDENT_REPLAY_SNAPSHOTS
from tests.fixtures.canonical_replay_snapshots import REPLAY_SNAPSHOTS, snapshots_equal
from tests.full_pipeline.assertions import (
    assert_replay_snapshot_equal,
    assert_replay_snapshot_matches_expected_output,
    assert_replay_snapshot_schema_valid,
    extract_replay_snapshot,
)
from tests.full_pipeline.fixtures.mocks import FailureConfig
from tests.full_pipeline.harness import build_test_context, build_test_orchestrator, run_full_pipeline
from tests.full_pipeline.test_persona_cluster_transitions_x497 import (
    _cluster_failure_scena,
    _persona_failure_scena,
    _transition_signal,
)
from tests.full_pipeline.test_provider_failure_halt_vs_continue_x495 import _provider_failing_signal, _provider_failure_halt_scena
from tests.full_pipeline.test_single_turn_happy_path_x491 import _happy_path_scena, _signal


def _read_import_modules(path: Path) -> set[str]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    modules: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                modules.add(alias.name)
        if isinstance(node, ast.ImportFrom) and node.module:
            modules.add(node.module)
    return modules


class TestCanonicalReplayIndependenceX4114(unittest.TestCase):
    def test_independent_replay_snapshots_are_schema_valid(self) -> None:
        for key, snapshot in INDEPENDENT_REPLAY_SNAPSHOTS.items():
            with self.subTest(key=key):
                assert_replay_snapshot_schema_valid(snapshot)

    def test_canonical_replay_snapshots_match_independent_fixtures(self) -> None:
        self.assertEqual(set(REPLAY_SNAPSHOTS.keys()), set(INDEPENDENT_REPLAY_SNAPSHOTS.keys()))
        for key in REPLAY_SNAPSHOTS:
            with self.subTest(key=key):
                canonical = REPLAY_SNAPSHOTS[key]
                independent = INDEPENDENT_REPLAY_SNAPSHOTS[key]
                if isinstance(canonical, list):
                    self.assertIsInstance(independent, list)
                    self.assertEqual(len(canonical), len(independent))
                    for index, (left, right) in enumerate(zip(canonical, independent)):
                        self.assertTrue(
                            snapshots_equal(left, right),
                            msg=f"canonical replay fixture drift detected for {key}[{index}]",
                        )
                elif isinstance(canonical, dict) and key == "error_storm":
                    self.assertIsInstance(independent, dict)
                    self.assertEqual(set(canonical.keys()), set(independent.keys()))
                    for variant in canonical:
                        self.assertTrue(
                            snapshots_equal(canonical[variant], independent[variant]),
                            msg=f"canonical replay fixture drift detected for {key}.{variant}",
                        )
                else:
                    self.assertTrue(
                        snapshots_equal(canonical, independent),
                        msg=f"canonical replay fixture drift detected for {key}",
                    )

    def test_runtime_matches_expected_outputs(self) -> None:
        cases: dict[str, Any] = {
            "happy_path": run_full_pipeline(build_test_orchestrator(), build_test_context(), _signal(), _happy_path_scena()),
            "provider_halt": run_full_pipeline(
                build_test_orchestrator(failures=FailureConfig(failures={"provider": "mock_provider_failure"})),
                build_test_context(),
                _provider_failing_signal(),
                _provider_failure_halt_scena(),
            ),
            "persona_failure": run_full_pipeline(
                build_test_orchestrator(failures=FailureConfig(failures={"persona": "mock_persona_failure"})),
                build_test_context(),
                _transition_signal(),
                _persona_failure_scena(continue_on_error=False),
            ),
            "cluster_failure": run_full_pipeline(
                build_test_orchestrator(failures=FailureConfig(failures={"cluster": "mock_cluster_failure"})),
                build_test_context(),
                _transition_signal(),
                _cluster_failure_scena(continue_on_error=False),
            ),
        }
        for key, run in cases.items():
            with self.subTest(key=key):
                snapshot = extract_replay_snapshot(run, key)
                assert_replay_snapshot_matches_expected_output(snapshot, key)

    def test_runtime_matches_replay_snapshots(self) -> None:
        run = run_full_pipeline(build_test_orchestrator(), build_test_context(), _signal(), _happy_path_scena())
        snapshot = extract_replay_snapshot(run, "happy_path")
        assert_replay_snapshot_equal(snapshot, "happy_path")

    def test_expected_outputs_match_replay_snapshots(self) -> None:
        comparable_keys = set(EXPECTED_OUTPUTS.keys()) - {"long_pipeline_20", "long_pipeline_50"}
        for key in sorted(comparable_keys):
            with self.subTest(key=key):
                assert_replay_snapshot_matches_expected_output(REPLAY_SNAPSHOTS[key], key)

    def test_no_cross_imports_between_oracles(self) -> None:
        fixtures_root = Path(__file__).resolve().parents[1] / "fixtures"
        expected_path = fixtures_root / "canonical_expected_outputs.py"
        replay_path = fixtures_root / "canonical_replay_snapshots.py"
        independent_path = fixtures_root / "canonical_replay_independent.py"

        expected_imports = _read_import_modules(expected_path)
        replay_imports = _read_import_modules(replay_path)
        independent_imports = _read_import_modules(independent_path)

        self.assertNotIn("tests.fixtures.canonical_replay_snapshots", expected_imports)
        self.assertNotIn("tests.fixtures.canonical_expected_outputs", replay_imports)
        self.assertNotIn("tests.fixtures.canonical_expected_outputs", independent_imports)

    def test_cross_validation_detects_intentional_mismatch(self) -> None:
        snapshot = deepcopy(REPLAY_SNAPSHOTS["provider_halt"])
        snapshot["stages"]["provider"]["output"] = {"output": "provider_output_v2"}

        with self.assertRaisesRegex(AssertionError, r"Replay mismatch at stage 'provider'"):
            assert_replay_snapshot_equal(snapshot, "provider_halt")


if __name__ == "__main__":
    unittest.main()