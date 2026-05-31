"""Unit tests for X.4.9.10 — Stress Test: Long Pipelines & High Stage Count.

This module validates deterministic execution, metadata integrity, and replay
stability for long full-pipeline scenas with many custom stages.
"""

from __future__ import annotations

import unittest
from datetime import datetime, timezone

from chorais.orchestrator.models import OrchestratorSignal

from tests.fixtures.canonical_scenarios import clone_scenario
from tests.fixtures.canonical_signals import LONG_PIPELINE_SIGNAL
from tests.full_pipeline.harness import (
    assert_full_pipeline_equal,
    build_test_context,
    build_test_orchestrator,
    run_full_pipeline,
)


def _stress_signal() -> OrchestratorSignal:
    """Canonical deterministic signal for long-pipeline stress tests."""
    return OrchestratorSignal(
        text=LONG_PIPELINE_SIGNAL,
        source="user",
        metadata={
            "token_usage": {
                "input_tokens": 5,
                "output_tokens": 0,
                "total_tokens": 5,
                "provider_name": "mock-provider",
            }
        },
        timestamp=datetime(2026, 1, 1, tzinfo=timezone.utc),
    )


def _long_pipeline_scena() -> dict[str, object]:
    """Canonical 24-stage stress scena with interleaved custom stages."""
    return clone_scenario("long_pipeline")


def _expected_stage_types() -> list[str]:
    return [
        "custom:preprocess",
        "custom:preprocess",
        "ingress",
        "safety",
        "custom:analytics",
        "custom:analytics",
        "governor",
        "custom:preprocess",
        "provider",
        "custom:analytics",
        "custom:analytics",
        "custom:analytics",
        "memory",
        "custom:analytics",
        "persona",
        "custom:analytics",
        "cluster",
        "custom:postprocess",
        "custom:postprocess",
        "custom:analytics",
        "custom:preprocess",
        "custom:postprocess",
        "custom:analytics",
        "finalize",
    ]


class TestLongPipelineStressX4910(unittest.TestCase):
    """X.4.9.10 full-pipeline stress tests for long stage counts."""

    def test_long_pipeline_executes_all_stages_in_order(self) -> None:
        run = run_full_pipeline(
            build_test_orchestrator(),
            build_test_context(),
            _stress_signal(),
            _long_pipeline_scena(),
        )

        actual_types = [result.stage.stage_type for result in run.decision.stage_results]
        expected_types = _expected_stage_types()
        self.assertEqual(len(actual_types), len(expected_types))
        self.assertEqual(actual_types, expected_types)

        stage_names = [result.stage.name for result in run.decision.stage_results]
        self.assertEqual(len(stage_names), len(set(stage_names)))

    def test_long_pipeline_metadata_is_correct_and_isolated(self) -> None:
        run = run_full_pipeline(
            build_test_orchestrator(),
            build_test_context(),
            _stress_signal(),
            _long_pipeline_scena(),
        )
        metadata = run.context.metadata

        for namespace in ("ingress", "safety", "governor", "provider", "memory", "persona", "cluster", "orchestrator"):
            self.assertIn(namespace, metadata)
            self.assertIsInstance(metadata.get(namespace), dict)

        custom_entries = metadata.get("custom_stages", {})
        self.assertIsInstance(custom_entries, dict)
        self.assertEqual(len(custom_entries), 16)

        for name, item in custom_entries.items():
            self.assertTrue(name.startswith("custom_") or name.startswith("preprocess_"))
            self.assertIsInstance(item, dict)
            self.assertIn("stage_type", item)
            self.assertIn("output", item)

        for namespace in ("custom:preprocess", "custom:analytics", "custom:postprocess"):
            self.assertIn(namespace, metadata)
            ns = metadata.get(namespace, {})
            self.assertIsInstance(ns, dict)
            self.assertIn("call_count", ns)
            self.assertIn("output", ns)
            self.assertIn("timestamp", ns)

    def test_long_pipeline_outputs_are_deterministic(self) -> None:
        run = run_full_pipeline(
            build_test_orchestrator(),
            build_test_context(),
            _stress_signal(),
            _long_pipeline_scena(),
        )

        for result in run.decision.stage_results:
            stage_type = result.stage.stage_type
            if stage_type == "custom:preprocess":
                self.assertEqual(result.output.get("preprocess"), "preprocessed_input")
            elif stage_type == "custom:analytics":
                self.assertEqual(result.output.get("analytics"), "analytics_result")
            elif stage_type == "custom:postprocess":
                self.assertEqual(result.output.get("postprocess"), "postprocessed_output")
            elif stage_type in {"ingress", "safety", "governor", "provider", "memory", "persona", "cluster", "finalize"}:
                self.assertTrue(result.is_success)

        memory_meta = run.context.metadata.get("memory", {})
        self.assertEqual(memory_meta.get("query"), "analytics_result")
        self.assertEqual(memory_meta.get("source"), "custom:analytics")

    def test_long_pipeline_finalization_is_correct(self) -> None:
        run = run_full_pipeline(
            build_test_orchestrator(),
            build_test_context(),
            _stress_signal(),
            _long_pipeline_scena(),
        )

        payload = run.payload
        self.assertTrue(payload.get("allowed"))
        self.assertEqual(payload.get("persona_transition"), "Persona@Stress")
        self.assertEqual(payload.get("cluster_transition"), "Cluster@Stress")
        self.assertEqual(payload.get("output"), "postprocessed_output")

        stages = payload.get("stages", [])
        self.assertEqual(len(stages), len(_expected_stage_types()))

    def test_long_pipeline_is_deterministic_across_runs(self) -> None:
        scena = _long_pipeline_scena()
        signal = _stress_signal()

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
