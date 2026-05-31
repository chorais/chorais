"""Unit tests for X.4.9.8 — Custom Stage Integration (Core + Custom Pipeline).

This module validates deterministic integration of custom stages before, between,
and after core stages in the full-pipeline orchestrator harness.
"""

from __future__ import annotations

import unittest
from datetime import datetime, timezone

from chorais.orchestrator.models import OrchestratorSignal

from tests.fixtures.canonical_scenarios import clone_scenario
from tests.fixtures.canonical_signals import CUSTOM_STAGE_SIGNAL
from tests.full_pipeline.harness import (
    assert_full_pipeline_equal,
    build_test_context,
    build_test_orchestrator,
    run_full_pipeline,
)


def _custom_pipeline_signal() -> OrchestratorSignal:
    """Canonical deterministic signal for custom-stage full-pipeline runs."""
    return OrchestratorSignal(
        text=CUSTOM_STAGE_SIGNAL,
        source="user",
        metadata={
            "token_usage": {
                "input_tokens": 4,
                "output_tokens": 0,
                "total_tokens": 4,
                "provider_name": "mock-provider",
            }
        },
        timestamp=datetime(2026, 1, 1, tzinfo=timezone.utc),
    )


def _custom_integration_scena() -> dict[str, object]:
    """Canonical custom+core pipeline scena for X.4.9.8."""
    return clone_scenario("custom_stage")


class TestCustomStageIntegrationX498(unittest.TestCase):
    """X.4.9.8 full-pipeline custom stage integration tests."""

    def test_custom_stages_execute_in_correct_order(self) -> None:
        run = run_full_pipeline(
            build_test_orchestrator(),
            build_test_context(),
            _custom_pipeline_signal(),
            _custom_integration_scena(),
        )

        self.assertEqual(
            [result.stage.stage_type for result in run.decision.stage_results],
            [
                "custom:preprocess",
                "ingress",
                "safety",
                "governor",
                "provider",
                "custom:analytics",
                "memory",
                "persona",
                "cluster",
                "custom:postprocess",
                "finalize",
            ],
        )

    def test_custom_stages_produce_correct_outputs_and_metadata(self) -> None:
        run = run_full_pipeline(
            build_test_orchestrator(),
            build_test_context(),
            _custom_pipeline_signal(),
            _custom_integration_scena(),
        )

        stage_by_type = {result.stage.stage_type: result for result in run.decision.stage_results}

        preprocess_output = stage_by_type["custom:preprocess"].output
        self.assertIsInstance(preprocess_output, dict)
        self.assertEqual(preprocess_output.get("preprocess"), "preprocessed_input")

        analytics_output = stage_by_type["custom:analytics"].output
        self.assertIsInstance(analytics_output, dict)
        self.assertEqual(analytics_output.get("analytics"), "analytics_result")

        postprocess_output = stage_by_type["custom:postprocess"].output
        self.assertIsInstance(postprocess_output, dict)
        self.assertEqual(postprocess_output.get("postprocess"), "postprocessed_output")

        preprocess_meta = run.context.metadata.get("custom:preprocess", {})
        self.assertEqual(preprocess_meta.get("custom_stage"), "preprocess")
        self.assertEqual(preprocess_meta.get("call_count"), 1)
        self.assertEqual(preprocess_meta.get("output"), "preprocessed_input")
        self.assertTrue(isinstance(preprocess_meta.get("timestamp"), str) and preprocess_meta.get("timestamp"))

        analytics_meta = run.context.metadata.get("custom:analytics", {})
        self.assertEqual(analytics_meta.get("custom_stage"), "analytics")
        self.assertEqual(analytics_meta.get("call_count"), 1)
        self.assertEqual(analytics_meta.get("output"), "analytics_result")
        self.assertTrue(isinstance(analytics_meta.get("timestamp"), str) and analytics_meta.get("timestamp"))

        postprocess_meta = run.context.metadata.get("custom:postprocess", {})
        self.assertEqual(postprocess_meta.get("custom_stage"), "postprocess")
        self.assertEqual(postprocess_meta.get("call_count"), 1)
        self.assertEqual(postprocess_meta.get("output"), "postprocessed_output")
        self.assertTrue(isinstance(postprocess_meta.get("timestamp"), str) and postprocess_meta.get("timestamp"))

    def test_custom_stage_outputs_influence_downstream_stages(self) -> None:
        context = build_test_context()
        run = run_full_pipeline(
            build_test_orchestrator(),
            context,
            _custom_pipeline_signal(),
            _custom_integration_scena(),
        )

        ingress_meta = context.metadata.get("ingress", {})
        self.assertEqual(ingress_meta.get("routed_text"), "preprocessed_input|ingress")

        memory_meta = context.metadata.get("memory", {})
        self.assertEqual(memory_meta.get("query"), "analytics_result")
        self.assertEqual(memory_meta.get("source"), "custom:analytics")

        persona_meta = context.metadata.get("persona", {})
        self.assertEqual(persona_meta.get("analytics"), "analytics_result")
        cluster_meta = context.metadata.get("cluster", {})
        self.assertEqual(cluster_meta.get("analytics"), "analytics_result")

        self.assertEqual(run.payload.get("output"), "postprocessed_output")

    def test_custom_stage_pipeline_is_deterministic(self) -> None:
        scena = _custom_integration_scena()
        signal = _custom_pipeline_signal()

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


if __name__ == "__main__":
    unittest.main()
