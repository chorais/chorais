"""Unit tests for X.4.9.1 — Single-Turn Scena Execution (Happy Path).

This test module validates the "golden path" full-pipeline execution where
all subsystems succeed in the correct deterministic order. Serves as the
baseline test for all X.4.9.x full-pipeline integration tests.
"""

from __future__ import annotations

import unittest
from datetime import datetime, timezone

from chorais.orchestrator.models import OrchestratorSignal

from tests.fixtures.canonical_scenarios import clone_scenario
from tests.fixtures.canonical_signals import HAPPY_PATH_SIGNAL
from tests.full_pipeline.fixtures.clock import DEFAULT_FIXED_TIME, FixedClock
from tests.full_pipeline.harness import (
    assert_full_pipeline_equal,
    build_test_context,
    build_test_orchestrator,
    run_full_pipeline,
)


def _signal() -> OrchestratorSignal:
    """Canonical test signal for happy-path execution."""
    return OrchestratorSignal(
        text=HAPPY_PATH_SIGNAL,
        source="user",
        metadata={
            "token_usage": {
                "input_tokens": 1,
                "output_tokens": 0,
                "total_tokens": 1,
                "provider_name": "mock-provider",
            }
        },
        timestamp=datetime(2026, 1, 1, tzinfo=timezone.utc),
    )


def _happy_path_scena() -> dict[str, object]:
    """Canonical 'golden scena' with all 8 stages in correct order.

    Stages:
    1. ingress
    2. safety
    3. governor
    4. provider
    5. memory
    6. persona (with transition to Persona@B)
    7. cluster (with transition to Cluster@B)
    8. finalize

    All with default policies and success paths.
    """
    return clone_scenario("happy_path")


class TestSingleTurnHappyPathX491(unittest.TestCase):
    """X.4.9.1 full-pipeline integration tests for happy-path scenario."""

    def test_single_turn_happy_path_executes_all_stages(self) -> None:
        """Validate that all 8 stages execute in correct deterministic order.

        This test ensures:
        - All stages are executed
        - Stages execute in the order defined in the scena
        - No stages are skipped
        - No extra stages are inserted
        """
        orchestrator = build_test_orchestrator(clock=FixedClock(DEFAULT_FIXED_TIME))
        context = build_test_context()
        signal = _signal()
        scena = _happy_path_scena()

        run = run_full_pipeline(orchestrator, context, signal, scena)

        decision = run.decision
        self.assertTrue(hasattr(decision, "stage_results"), "decision must have stage_results")
        self.assertEqual(
            len(decision.stage_results),
            8,
            f"expected 8 stages, got {len(decision.stage_results)}",
        )

        expected_stages = [
            "ingress",
            "safety",
            "governor",
            "provider",
            "memory",
            "persona",
            "cluster",
            "finalize",
        ]

        actual_stages = [result.stage.name for result in decision.stage_results]
        self.assertEqual(
            actual_stages,
            expected_stages,
            f"stage order mismatch: expected {expected_stages}, got {actual_stages}",
        )

        expected_types = [
            "ingress",
            "safety",
            "governor",
            "provider",
            "memory",
            "persona",
            "cluster",
            "finalize",
        ]

        actual_types = [result.stage.stage_type for result in decision.stage_results]
        self.assertEqual(
            actual_types,
            expected_types,
            f"stage type mismatch: expected {expected_types}, got {actual_types}",
        )

        for i, result in enumerate(decision.stage_results):
            self.assertTrue(
                result.is_success,
                f"stage {i} ({result.stage.name}) should succeed, but failed",
            )

    def test_single_turn_happy_path_metadata_correct(self) -> None:
        """Validate correct metadata propagation and isolation.

        This test ensures:
        - All subsystem metadata namespaces are present
        - Metadata values are correct and deterministic
        - Metadata is properly isolated (non-overlapping)
        - Orchestrator final metadata is present
        """
        orchestrator = build_test_orchestrator(clock=FixedClock(DEFAULT_FIXED_TIME))
        context = build_test_context()
        signal = _signal()
        scena = _happy_path_scena()

        run = run_full_pipeline(orchestrator, context, signal, scena)

        metadata = run.context.metadata
        self.assertIsInstance(metadata, dict, "metadata must be a dict")

        expected_namespaces = {
            "ingress",
            "safety",
            "governor",
            "provider",
            "memory",
            "persona",
            "cluster",
            "governance",
            "orchestrator",
        }

        actual_namespaces = set(metadata.keys())
        self.assertEqual(
            actual_namespaces,
            expected_namespaces,
            f"metadata namespaces mismatch: expected {expected_namespaces}, got {actual_namespaces}",
        )

        for namespace in expected_namespaces:
            ns_data = metadata.get(namespace)
            self.assertIsNotNone(ns_data, f"metadata[{namespace!r}] must not be None")
            self.assertIsInstance(
                ns_data, dict, f"metadata[{namespace!r}] must be a dict, got {type(ns_data)}"
            )

        ingress_meta = metadata["ingress"]
        self.assertIn("call_count", ingress_meta, "ingress metadata must have call_count")
        self.assertEqual(ingress_meta["call_count"], 1, "ingress should be called exactly once")

        safety_meta = metadata["safety"]
        self.assertIn("call_count", safety_meta, "safety metadata must have call_count")
        self.assertEqual(safety_meta["call_count"], 1, "safety should be called exactly once")

        governor_meta = metadata["governor"]
        self.assertIn("call_count", governor_meta, "governor metadata must have call_count")
        self.assertEqual(governor_meta["call_count"], 8, "governor should be called once per stage")

        provider_meta = metadata["provider"]
        self.assertIn("call_count", provider_meta, "provider metadata must have call_count")
        self.assertEqual(provider_meta["call_count"], 1, "provider should be called exactly once")

        memory_meta = metadata["memory"]
        self.assertIn("call_count", memory_meta, "memory metadata must have call_count")
        self.assertEqual(memory_meta["call_count"], 1, "memory should be called exactly once")

        orchestrator_meta = metadata["orchestrator"]
        self.assertIsInstance(
            orchestrator_meta, dict, f"metadata['orchestrator'] must be dict, got {type(orchestrator_meta)}"
        )

    def test_single_turn_happy_path_final_output_correct(self) -> None:
        """Validate correct final payload and decision structure.

        This test ensures:
        - decision.is_allowed is True (happy path)
        - Final payload is correctly structured
        - Persona transition is recorded
        - Cluster transition is recorded
        - Final output text is present and non-empty
        """
        orchestrator = build_test_orchestrator(clock=FixedClock(DEFAULT_FIXED_TIME))
        context = build_test_context()
        signal = _signal()
        scena = _happy_path_scena()

        run = run_full_pipeline(orchestrator, context, signal, scena)

        decision = run.decision
        payload = run.payload

        self.assertTrue(
            decision.is_allowed,
            "happy-path decision should allow execution (is_allowed=True)",
        )

        self.assertIsInstance(payload, dict, "payload must be a dict")
        self.assertIn("allowed", payload, "payload must have 'allowed' key")
        self.assertTrue(payload["allowed"], "payload['allowed'] must be True for happy path")

        self.assertIn("output", payload, "payload must have 'output' key")
        output = payload["output"]
        self.assertIsNotNone(output, "output must not be None")
        self.assertIsInstance(output, str, "output must be a string")
        self.assertTrue(len(output) > 0, "output must not be empty")

        self.assertIn(
            "persona_transition",
            payload,
            "payload must have 'persona_transition' key",
        )
        self.assertIn(
            "cluster_transition",
            payload,
            "payload must have 'cluster_transition' key",
        )

        persona_trans = payload.get("persona_transition")
        self.assertIsNotNone(persona_trans, "persona_transition must not be None")
        self.assertEqual(
            persona_trans,
            "Persona@B",
            f"expected persona transition to Persona@B, got {persona_trans}",
        )

        cluster_trans = payload.get("cluster_transition")
        self.assertIsNotNone(cluster_trans, "cluster_transition must not be None")
        self.assertEqual(
            cluster_trans,
            "Cluster@B",
            f"expected cluster transition to Cluster@B, got {cluster_trans}",
        )

    def test_single_turn_happy_path_is_deterministic(self) -> None:
        """Validate deterministic replay across repeated pipeline executions.

        This test ensures:
        - Two consecutive runs produce identical decisions
        - Two consecutive runs produce identical payloads
        - Two consecutive runs produce identical metadata
        - Stage ordering is deterministic
        - All subsystem outputs are deterministic

        This is the fundamental property ensuring that Chorus orchestrator
        is suitable for replay testing and production use.
        """
        scena = _happy_path_scena()
        signal = _signal()

        run1 = run_full_pipeline(
            build_test_orchestrator(clock=FixedClock(DEFAULT_FIXED_TIME)),
            build_test_context(),
            signal,
            scena,
        )

        run2 = run_full_pipeline(
            build_test_orchestrator(clock=FixedClock(DEFAULT_FIXED_TIME)),
            build_test_context(),
            signal,
            scena,
        )

        metadata1 = dict(run1.context.metadata)
        metadata2 = dict(run2.context.metadata)
        # Orchestrator metadata includes volatile timing fields; compare stable namespaces deterministically.
        metadata1.pop("orchestrator", None)
        metadata2.pop("orchestrator", None)

        self.assertEqual(run1.payload, run2.payload)
        self.assertEqual(run1.decision.is_allowed, run2.decision.is_allowed)
        self.assertEqual(metadata1, metadata2)

        stage_names_1 = [r.stage.name for r in run1.decision.stage_results]
        stage_names_2 = [r.stage.name for r in run2.decision.stage_results]
        self.assertEqual(stage_names_1, stage_names_2, "stage ordering should be deterministic")

        outputs_1 = [r.output for r in run1.decision.stage_results]
        outputs_2 = [r.output for r in run2.decision.stage_results]
        self.assertEqual(outputs_1, outputs_2, "stage outputs should be deterministic")

        payload_1 = run1.payload
        payload_2 = run2.payload
        self.assertEqual(
            payload_1.get("output"),
            payload_2.get("output"),
            "final payload output should be deterministic",
        )
        self.assertEqual(
            payload_1.get("persona_transition"),
            payload_2.get("persona_transition"),
            "persona transition should be deterministic",
        )
        self.assertEqual(
            payload_1.get("cluster_transition"),
            payload_2.get("cluster_transition"),
            "cluster transition should be deterministic",
        )


if __name__ == "__main__":
    unittest.main()
