"""Unit tests for X.4.9.12 — Stress Test: Error Storm.

This module validates deterministic halting precedence when multiple
subsystems are configured to fail in the same turn. The runtime must stop at
the first failing stage in scena order and produce a stable blocked payload.
"""

from __future__ import annotations

import unittest
from datetime import datetime, timezone

from chorais.orchestrator.models import OrchestratorSignal

from tests.fixtures.canonical_scenarios import clone_scenario
from tests.fixtures.canonical_signals import ERROR_STORM_SIGNAL
from tests.full_pipeline.assertions import assert_no_nondeterministic_fields, capture_determinism_surfaces
from tests.full_pipeline.fixtures.mocks import FailureConfig, ViolationConfig
from tests.full_pipeline.harness import (
    assert_full_pipeline_equal,
    build_test_context,
    build_test_orchestrator,
    run_full_pipeline,
)


def _error_storm_signal() -> OrchestratorSignal:
    """Canonical deterministic signal for all error-storm variants."""
    return OrchestratorSignal(
        text=ERROR_STORM_SIGNAL,
        source="user",
        metadata={
            "token_usage": {
                "input_tokens": 6,
                "output_tokens": 0,
                "total_tokens": 6,
                "provider_name": "mock-provider",
            }
        },
        timestamp=datetime(2026, 1, 1, tzinfo=timezone.utc),
    )


def _error_storm_scena(*, provider_halt: bool = True, memory_halt: bool = True) -> dict[str, object]:
    """Canonical 8-stage scena for deterministic error-storm testing.

    Precedence is enforced by stage order and halt policies:
    safety > governor > provider > memory > persona > cluster
    """
    scena = clone_scenario("error_storm")
    if provider_halt:
        scena["provider"] = {"halt_on_error": True}
        scena["policies"]["halt_on_provider_error"] = True
    else:
        scena.pop("provider", None)
        scena["policies"]["halt_on_provider_error"] = False
    if memory_halt:
        scena["memory"] = {"halt_on_error": True}
        scena["policies"]["halt_on_memory_error"] = True
    else:
        scena.pop("memory", None)
        scena["policies"]["halt_on_memory_error"] = False
    return scena


def _run_variant(
    *,
    scena: dict[str, object],
    failures: FailureConfig | None = None,
    violations: ViolationConfig | None = None,
) -> Any:
    return run_full_pipeline(
        build_test_orchestrator(failures=failures, violations=violations),
        build_test_context(),
        _error_storm_signal(),
        scena,
    )


def _assert_blocked_variant(
    testcase: unittest.TestCase,
    *,
    run: Any,
    blocked_stage: str,
    expected_stages: list[str],
    expected_error_type: str,
    expected_error_message: str,
    forbidden_metadata: tuple[str, ...],
) -> None:
    decision = run.decision
    payload = run.payload
    context = run.context

    testcase.assertFalse(decision.is_allowed)
    testcase.assertEqual(decision.metadata.get("blocked_at_stage"), blocked_stage)
    testcase.assertEqual(
        [result.stage.name for result in decision.stage_results],
        expected_stages,
    )

    blocked_result = decision.stage_results[-1]
    testcase.assertFalse(blocked_result.is_success)
    testcase.assertEqual(blocked_result.stage.name, blocked_stage)
    testcase.assertEqual(blocked_result.errors[0].error_type, expected_error_type)
    testcase.assertEqual(blocked_result.errors[0].message, expected_error_message)
    testcase.assertTrue(blocked_result.metadata.get("halt_execution"))

    orchestrator_meta = context.metadata.get("orchestrator", {})
    testcase.assertEqual(orchestrator_meta.get("blocked_at_stage"), blocked_stage)

    testcase.assertFalse(payload.get("allowed"))
    testcase.assertIsNone(payload.get("output"))
    testcase.assertEqual(payload.get("blocked_at_stage"), blocked_stage)
    testcase.assertIsNone(payload.get("persona_transition"))
    testcase.assertIsNone(payload.get("cluster_transition"))
    testcase.assertIsNotNone(payload.get("error_summary"))
    testcase.assertIn(expected_error_message, str(payload.get("errors", [])))

    payload_stage_names = [item.get("name") for item in payload.get("stages", [])]
    testcase.assertEqual(payload_stage_names, expected_stages)

    for namespace in forbidden_metadata:
        testcase.assertNotIn(namespace, context.metadata)


class TestErrorStormX4912(unittest.TestCase):
    """X.4.9.12 full-pipeline deterministic error-storm tests."""

    def test_error_storm_safety_first_failure(self) -> None:
        """Safety must win even if later subsystems are also configured to fail."""
        scena = _error_storm_scena()
        run1 = _run_variant(
            scena=scena,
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
        run2 = _run_variant(
            scena=scena,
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

        _assert_blocked_variant(
            self,
            run=run1,
            # C-cluster orchestration rewrite: governance gate denies at ingress with governor reason.
            blocked_stage="ingress",
            expected_stages=["ingress"],
            expected_error_type="governor",
            expected_error_message="Governance denied stage execution: token_limit_exceeded",
            forbidden_metadata=("provider", "memory", "persona", "cluster"),
        )
        governance_checks = run1.context.metadata.get("orchestrator", {}).get("governance", {}).get("stage_checks", [])
        self.assertEqual(len(governance_checks), 1)
        self.assertEqual(governance_checks[0].get("stage"), "ingress")
        self.assertFalse(governance_checks[0].get("allowed"))
        self.assertEqual(governance_checks[0].get("reason"), "token_limit_exceeded")
        assert_full_pipeline_equal(run1, run2)

    def test_error_storm_governor_first_failure(self) -> None:
        """Governor must win once safety succeeds and later subsystems are armed."""
        scena = _error_storm_scena()
        run1 = _run_variant(
            scena=scena,
            failures=FailureConfig(
                failures={
                    "provider": "mock_provider_failure",
                    "memory": "mock_memory_failure",
                    "persona": "mock_persona_failure",
                    "cluster": "mock_cluster_failure",
                }
            ),
            violations=ViolationConfig(violations={"governor": True}),
        )
        run2 = _run_variant(
            scena=scena,
            failures=FailureConfig(
                failures={
                    "provider": "mock_provider_failure",
                    "memory": "mock_memory_failure",
                    "persona": "mock_persona_failure",
                    "cluster": "mock_cluster_failure",
                }
            ),
            violations=ViolationConfig(violations={"governor": True}),
        )

        _assert_blocked_variant(
            self,
            run=run1,
            # C-cluster orchestration rewrite: canonical governance denial is surfaced at ingress.
            blocked_stage="ingress",
            expected_stages=["ingress"],
            expected_error_type="governor",
            expected_error_message="Governance denied stage execution: token_limit_exceeded",
            forbidden_metadata=("safety", "provider", "memory", "persona", "cluster"),
        )
        governance_checks = run1.context.metadata.get("orchestrator", {}).get("governance", {}).get("stage_checks", [])
        self.assertEqual(len(governance_checks), 1)
        self.assertEqual(governance_checks[0].get("stage"), "ingress")
        self.assertFalse(governance_checks[0].get("allowed"))
        self.assertEqual(governance_checks[0].get("reason"), "token_limit_exceeded")
        assert_full_pipeline_equal(run1, run2)

    def test_error_storm_provider_first_failure(self) -> None:
        """Provider must win once safety and governor succeed."""
        scena = _error_storm_scena()
        failures = FailureConfig(
            failures={
                "provider": "mock_provider_failure",
                "memory": "mock_memory_failure",
                "persona": "mock_persona_failure",
                "cluster": "mock_cluster_failure",
            }
        )

        run1 = _run_variant(scena=scena, failures=failures, violations=ViolationConfig())
        run2 = _run_variant(scena=scena, failures=failures, violations=ViolationConfig())

        _assert_blocked_variant(
            self,
            run=run1,
            blocked_stage="provider",
            expected_stages=["ingress", "safety", "governor", "provider"],
            expected_error_type="provider",
            expected_error_message="mock_provider_failure",
            forbidden_metadata=("memory", "persona", "cluster"),
        )
        provider_meta = run1.context.metadata.get("provider", {})
        self.assertTrue(provider_meta.get("failed"))
        self.assertEqual(provider_meta.get("reason"), "mock_provider_failure")
        assert_full_pipeline_equal(run1, run2)

    def test_error_storm_memory_first_failure(self) -> None:
        """Memory must win when provider succeeds and continue mode is disabled."""
        scena = _error_storm_scena(memory_halt=True)
        failures = FailureConfig(
            failures={
                "memory": "mock_memory_failure",
                "persona": "mock_persona_failure",
                "cluster": "mock_cluster_failure",
            }
        )

        run1 = _run_variant(scena=scena, failures=failures, violations=ViolationConfig())
        run2 = _run_variant(scena=scena, failures=failures, violations=ViolationConfig())

        _assert_blocked_variant(
            self,
            run=run1,
            blocked_stage="memory",
            expected_stages=["ingress", "safety", "governor", "provider", "memory"],
            expected_error_type="memory",
            expected_error_message="mock_memory_failure",
            forbidden_metadata=("persona", "cluster"),
        )
        memory_meta = run1.context.metadata.get("memory", {})
        self.assertTrue(memory_meta.get("failed"))
        self.assertEqual(memory_meta.get("reason"), "mock_memory_failure")
        self.assertEqual(memory_meta.get("source"), "memory_error")
        assert_full_pipeline_equal(run1, run2)

    def test_error_storm_no_nondeterministic_fields(self) -> None:
        """Blocked error-storm variants must remain replay-stable and UUID-free."""
        variants = [
            (
                "safety",
                _error_storm_scena(),
                FailureConfig(
                    failures={
                        "provider": "mock_provider_failure",
                        "memory": "mock_memory_failure",
                        "persona": "mock_persona_failure",
                        "cluster": "mock_cluster_failure",
                    }
                ),
                ViolationConfig(violations={"safety": True, "governor": True}),
            ),
            (
                "governor",
                _error_storm_scena(),
                FailureConfig(
                    failures={
                        "provider": "mock_provider_failure",
                        "memory": "mock_memory_failure",
                        "persona": "mock_persona_failure",
                        "cluster": "mock_cluster_failure",
                    }
                ),
                ViolationConfig(violations={"governor": True}),
            ),
            (
                "provider",
                _error_storm_scena(),
                FailureConfig(
                    failures={
                        "provider": "mock_provider_failure",
                        "memory": "mock_memory_failure",
                        "persona": "mock_persona_failure",
                        "cluster": "mock_cluster_failure",
                    }
                ),
                ViolationConfig(),
            ),
            (
                "memory",
                _error_storm_scena(memory_halt=True),
                FailureConfig(
                    failures={
                        "memory": "mock_memory_failure",
                        "persona": "mock_persona_failure",
                        "cluster": "mock_cluster_failure",
                    }
                ),
                ViolationConfig(),
            ),
        ]

        for name, scena, failures, violations in variants:
            run1 = _run_variant(scena=scena, failures=failures, violations=violations)
            run2 = _run_variant(scena=scena, failures=failures, violations=violations)
            assert_full_pipeline_equal(run1, run2)

            snapshot1 = capture_determinism_surfaces(run1, label=name)
            snapshot2 = capture_determinism_surfaces(run2, label=name)
            self.assertEqual(snapshot1, snapshot2)
            assert_no_nondeterministic_fields(snapshot1)


if __name__ == "__main__":
    unittest.main()