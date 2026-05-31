"""Unit tests for X.4.9.7 — Persona & Cluster Transition Integration.

This module validates deterministic persona/cluster transitions in the
full orchestrator pipeline, including transition metadata, decision/payload
projection, downstream finalization influence, custom-stage transition hints,
and deterministic replay.
"""

from __future__ import annotations

import unittest
from datetime import datetime, timezone

from chorais.orchestrator.models import OrchestratorSignal

from tests.fixtures.canonical_scenarios import clone_scenario
from tests.fixtures.canonical_signals import PERSONA_CLUSTER_TRANSITION_SIGNAL
from tests.full_pipeline.fixtures.mocks import FailureConfig
from tests.full_pipeline.harness import (
    assert_full_pipeline_equal,
    build_test_context,
    build_test_orchestrator,
    run_full_pipeline,
)


def _transition_signal(*, enable_transition_formatting: bool = False) -> OrchestratorSignal:
    """Canonical signal that triggers transition-aware full-pipeline behavior."""
    metadata: dict[str, object] = {
        "token_usage": {
            "input_tokens": 5,
            "output_tokens": 0,
            "total_tokens": 5,
            "provider_name": "mock-provider",
        }
    }
    if enable_transition_formatting:
        metadata["enable_transition_formatting"] = True

    return OrchestratorSignal(
        text=PERSONA_CLUSTER_TRANSITION_SIGNAL,
        source="user",
        metadata=metadata,
        timestamp=datetime(2026, 1, 1, tzinfo=timezone.utc),
    )


def _canonical_transition_scena() -> dict[str, object]:
    """Canonical deterministic transition scena with standard 8 stages."""
    return clone_scenario("persona_cluster_transition")


def _custom_hint_transition_scena() -> dict[str, object]:
    """Transition scena using custom-stage handler hints before persona/cluster."""
    scena = clone_scenario("persona_cluster_transition")
    scena["name"] = "PersonaClusterCustomHintScena"
    scena["custom_stage_ranks"] = {"custom:transition_hint": 550}
    scena["stages"] = [
        {"name": "ingress", "stage_type": "ingress"},
        {"name": "safety", "stage_type": "safety"},
        {"name": "governor", "stage_type": "governor"},
        {"name": "provider", "stage_type": "provider"},
        {"name": "memory", "stage_type": "memory"},
        {"name": "transition_hint", "stage_type": "custom:transition_hint"},
        {"name": "persona", "stage_type": "persona", "metadata": {"transition_from": "default"}},
        {"name": "cluster", "stage_type": "cluster", "metadata": {"transition_from": "default"}},
        {"name": "finalize", "stage_type": "finalize"},
    ]
    scena["transitions"] = {
        "ingress": ["safety"],
        "safety": ["governor"],
        "governor": ["provider"],
        "provider": ["memory"],
        "memory": ["transition_hint"],
        "transition_hint": ["persona"],
        "persona": ["cluster"],
        "cluster": ["finalize"],
        "finalize": [],
    }
    return scena


def _persona_failure_scena(*, continue_on_error: bool) -> dict[str, object]:
    """Transition scena with explicit persona failure policy."""
    scena = _canonical_transition_scena()
    scena["name"] = "PersonaFailureContinueScena" if continue_on_error else "PersonaFailureHaltScena"
    scena["persona"] = {"continue_on_error": True} if continue_on_error else {"halt_on_error": True}
    return scena


def _cluster_failure_scena(*, continue_on_error: bool) -> dict[str, object]:
    """Transition scena with explicit cluster failure policy."""
    scena = _canonical_transition_scena()
    scena["name"] = "ClusterFailureContinueScena" if continue_on_error else "ClusterFailureHaltScena"
    scena["cluster"] = {"continue_on_error": True} if continue_on_error else {"halt_on_error": True}
    return scena


class TestPersonaClusterTransitionsX497(unittest.TestCase):
    """X.4.9.7 full-pipeline persona/cluster transition integration tests."""

    def test_persona_transition_occurs_correctly(self) -> None:
        orchestrator = build_test_orchestrator()
        context = build_test_context()

        run = run_full_pipeline(
            orchestrator,
            context,
            _transition_signal(),
            _canonical_transition_scena(),
        )

        stage_names = [result.stage.name for result in run.decision.stage_results]
        self.assertEqual(
            stage_names,
            ["ingress", "safety", "governor", "provider", "memory", "persona", "cluster", "finalize"],
        )

        persona_result = run.decision.stage_results[5]
        self.assertEqual(persona_result.stage.stage_type, "persona")
        summary = persona_result.metadata.get("summary", {})
        self.assertEqual(summary.get("transition_from"), "default")
        self.assertEqual(summary.get("transition_to"), "Persona@A")

        self.assertEqual(run.decision.persona_transition, "Persona@A")
        self.assertEqual(run.payload.get("persona"), "Persona@A")
        self.assertEqual(run.payload.get("persona_transition"), "Persona@A")
        self.assertEqual(context.persona_id, "Persona@Test")

    def test_cluster_transition_occurs_correctly(self) -> None:
        orchestrator = build_test_orchestrator()
        context = build_test_context()

        run = run_full_pipeline(
            orchestrator,
            context,
            _transition_signal(),
            _canonical_transition_scena(),
        )

        cluster_result = run.decision.stage_results[6]
        self.assertEqual(cluster_result.stage.stage_type, "cluster")
        summary = cluster_result.metadata.get("summary", {})
        self.assertEqual(summary.get("transition_from"), "default")
        self.assertEqual(summary.get("transition_to"), "Cluster@A")

        self.assertEqual(run.decision.cluster_transition, "Cluster@A")
        self.assertEqual(run.payload.get("cluster"), "Cluster@A")
        self.assertEqual(run.payload.get("cluster_transition"), "Cluster@A")
        self.assertEqual(context.cluster_id, "Cluster@Test")

    def test_persona_and_cluster_transitions_influence_finalization(self) -> None:
        orchestrator = build_test_orchestrator()
        context = build_test_context()

        prime_run = run_full_pipeline(
            orchestrator,
            context,
            _transition_signal(),
            _custom_hint_transition_scena(),
        )

        stage_names = [result.stage.name for result in prime_run.decision.stage_results]
        self.assertEqual(
            stage_names,
            [
                "ingress",
                "safety",
                "governor",
                "provider",
                "memory",
                "persona",
                "cluster",
                "finalize",
                "transition_hint",
            ],
        )

        custom_meta = prime_run.context.metadata.get("custom_stages", {})
        self.assertIn("transition_hint", custom_meta)

        run = run_full_pipeline(
            orchestrator,
            context,
            _transition_signal(enable_transition_formatting=True),
            _canonical_transition_scena(),
        )

        self.assertEqual(run.decision.persona_transition, "Persona@B")
        self.assertEqual(run.decision.cluster_transition, "Cluster@B")
        self.assertEqual(run.payload.get("persona"), "Persona@B")
        self.assertEqual(run.payload.get("cluster"), "Cluster@B")

        output = run.payload.get("output")
        self.assertIsInstance(output, str)
        self.assertIn("[Cluster@B]", output)
        self.assertIn("Persona@B", output)

    def test_persona_cluster_transitions_are_deterministic(self) -> None:
        scena = _canonical_transition_scena()
        signal = _transition_signal(enable_transition_formatting=True)

        run1 = run_full_pipeline(
            build_test_orchestrator(),
            build_test_context(),
            signal,
            scena,
        )
        run2 = run_full_pipeline(
            build_test_orchestrator(),
            build_test_context(),
            signal,
            scena,
        )

        assert_full_pipeline_equal(run1, run2)

    def test_persona_failure_halts_pipeline_when_halt_mode_enabled(self) -> None:
        failures = {"persona": "mock_persona_failure"}
        run = run_full_pipeline(
            build_test_orchestrator(failures=FailureConfig(failures=failures)),
            build_test_context(),
            _transition_signal(),
            _persona_failure_scena(continue_on_error=False),
        )

        self.assertFalse(run.decision.is_allowed)
        self.assertEqual(run.decision.metadata.get("blocked_at_stage"), "persona")
        self.assertEqual(
            [result.stage.name for result in run.decision.stage_results],
            ["ingress", "safety", "governor", "provider", "memory", "persona"],
        )

        persona_result = run.decision.stage_results[-1]
        self.assertFalse(persona_result.is_success)
        self.assertEqual(persona_result.errors[0].error_type, "persona")
        self.assertEqual(persona_result.errors[0].message, "mock_persona_failure")
        self.assertTrue(persona_result.metadata.get("halt_execution"))

        persona_meta = run.context.metadata.get("persona", {})
        self.assertTrue(persona_meta.get("failed"))
        self.assertEqual(persona_meta.get("reason"), "mock_persona_failure")
        self.assertNotIn("cluster", run.context.metadata)

        self.assertFalse(run.payload.get("allowed"))
        self.assertEqual(run.payload.get("blocked_at_stage"), "persona")
        self.assertIsNone(run.payload.get("persona_transition"))
        self.assertIsNone(run.payload.get("cluster_transition"))

    def test_persona_failure_continues_pipeline_when_continue_mode_enabled(self) -> None:
        failures = {"persona": "mock_persona_failure"}
        run = run_full_pipeline(
            build_test_orchestrator(failures=FailureConfig(failures=failures)),
            build_test_context(),
            _transition_signal(),
            _persona_failure_scena(continue_on_error=True),
        )

        self.assertTrue(run.decision.is_allowed)
        self.assertEqual(
            [result.stage.name for result in run.decision.stage_results],
            ["ingress", "safety", "governor", "provider", "memory", "persona", "cluster", "finalize"],
        )

        persona_result = run.decision.stage_results[5]
        self.assertFalse(persona_result.is_success)
        self.assertEqual(persona_result.errors[0].error_type, "persona")
        self.assertEqual(persona_result.errors[0].message, "mock_persona_failure")
        self.assertFalse(persona_result.metadata.get("halt_execution"))

        self.assertIsNone(run.decision.persona_transition)
        self.assertEqual(run.decision.cluster_transition, "Cluster@A")

        persona_meta = run.context.metadata.get("persona", {})
        self.assertTrue(persona_meta.get("failed"))
        self.assertEqual(persona_meta.get("reason"), "mock_persona_failure")
        cluster_meta = run.context.metadata.get("cluster", {})
        self.assertEqual(cluster_meta.get("transition_to"), "Cluster@A")

        self.assertTrue(run.payload.get("allowed"))
        self.assertIsNone(run.payload.get("persona_transition"))
        self.assertEqual(run.payload.get("cluster_transition"), "Cluster@A")

    def test_cluster_failure_halts_pipeline_when_halt_mode_enabled(self) -> None:
        failures = {"cluster": "mock_cluster_failure"}
        run = run_full_pipeline(
            build_test_orchestrator(failures=FailureConfig(failures=failures)),
            build_test_context(),
            _transition_signal(),
            _cluster_failure_scena(continue_on_error=False),
        )

        self.assertFalse(run.decision.is_allowed)
        self.assertEqual(run.decision.metadata.get("blocked_at_stage"), "cluster")
        self.assertEqual(
            [result.stage.name for result in run.decision.stage_results],
            ["ingress", "safety", "governor", "provider", "memory", "persona", "cluster"],
        )

        cluster_result = run.decision.stage_results[-1]
        self.assertFalse(cluster_result.is_success)
        self.assertEqual(cluster_result.errors[0].error_type, "cluster")
        self.assertEqual(cluster_result.errors[0].message, "mock_cluster_failure")
        self.assertTrue(cluster_result.metadata.get("halt_execution"))

        self.assertEqual(run.decision.persona_transition, "Persona@A")
        self.assertIsNone(run.decision.cluster_transition)

        cluster_meta = run.context.metadata.get("cluster", {})
        self.assertTrue(cluster_meta.get("failed"))
        self.assertEqual(cluster_meta.get("reason"), "mock_cluster_failure")

        self.assertFalse(run.payload.get("allowed"))
        self.assertEqual(run.payload.get("blocked_at_stage"), "cluster")
        self.assertEqual(run.payload.get("persona_transition"), "Persona@A")
        self.assertIsNone(run.payload.get("cluster_transition"))

    def test_cluster_failure_continues_pipeline_when_continue_mode_enabled(self) -> None:
        failures = {"cluster": "mock_cluster_failure"}
        run = run_full_pipeline(
            build_test_orchestrator(failures=FailureConfig(failures=failures)),
            build_test_context(),
            _transition_signal(),
            _cluster_failure_scena(continue_on_error=True),
        )

        self.assertTrue(run.decision.is_allowed)
        self.assertEqual(
            [result.stage.name for result in run.decision.stage_results],
            ["ingress", "safety", "governor", "provider", "memory", "persona", "cluster", "finalize"],
        )

        cluster_result = run.decision.stage_results[6]
        self.assertFalse(cluster_result.is_success)
        self.assertEqual(cluster_result.errors[0].error_type, "cluster")
        self.assertEqual(cluster_result.errors[0].message, "mock_cluster_failure")
        self.assertFalse(cluster_result.metadata.get("halt_execution"))

        self.assertEqual(run.decision.persona_transition, "Persona@A")
        self.assertIsNone(run.decision.cluster_transition)

        cluster_meta = run.context.metadata.get("cluster", {})
        self.assertTrue(cluster_meta.get("failed"))
        self.assertEqual(cluster_meta.get("reason"), "mock_cluster_failure")

        self.assertTrue(run.payload.get("allowed"))
        self.assertEqual(run.payload.get("persona_transition"), "Persona@A")
        self.assertIsNone(run.payload.get("cluster_transition"))


if __name__ == "__main__":
    unittest.main()
