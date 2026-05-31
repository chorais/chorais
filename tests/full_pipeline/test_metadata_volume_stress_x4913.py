"""Unit tests for X.4.9.13 — Metadata Volume Stress Test.

This module validates deterministic full-pipeline behavior when every core
subsystem emits large, nested metadata structures.
"""

from __future__ import annotations

import unittest
from datetime import datetime, timezone

from chorais.orchestrator.models import OrchestratorSignal

from tests.fixtures.canonical_scenarios import clone_scenario
from tests.fixtures.canonical_signals import METADATA_VOLUME_SIGNAL
from tests.full_pipeline.assertions import assert_no_nondeterministic_fields, capture_determinism_surfaces
from tests.full_pipeline.fixtures.mocks import build_large_metadata_blob
from tests.full_pipeline.harness import (
    assert_full_pipeline_equal,
    build_test_context,
    build_test_orchestrator,
    run_full_pipeline,
)


def _metadata_volume_signal() -> OrchestratorSignal:
    """Canonical deterministic signal for metadata volume stress."""
    return OrchestratorSignal(
        text=METADATA_VOLUME_SIGNAL,
        source="user",
        metadata={
            "metadata_volume": True,
            "token_usage": {
                "input_tokens": 6,
                "output_tokens": 0,
                "total_tokens": 6,
                "provider_name": "mock-provider",
            },
        },
        timestamp=datetime(2026, 1, 1, tzinfo=timezone.utc),
    )


def _metadata_volume_scena() -> dict[str, object]:
    """Canonical core-only scena for metadata volume stress."""
    return clone_scenario("metadata_volume")


class TestMetadataVolumeStressX4913(unittest.TestCase):
    """X.4.9.13 full-pipeline metadata-flood stability tests."""

    def test_metadata_volume_is_correct_and_isolated(self) -> None:
        orchestrator = build_test_orchestrator()
        context = build_test_context()

        run = run_full_pipeline(
            orchestrator,
            context,
            _metadata_volume_signal(),
            _metadata_volume_scena(),
        )

        self.assertTrue(run.decision.is_allowed)
        self.assertEqual(
            [result.stage.stage_type for result in run.decision.stage_results],
            ["ingress", "safety", "governor", "provider", "memory", "persona", "cluster", "finalize"],
        )

        metadata = run.context.metadata
        expected_namespaces = ("ingress", "safety", "governor", "provider", "memory", "persona", "cluster")
        expected_call_counts = {
            "ingress": 1,
            "safety": 1,
            # C-cluster orchestration rewrite: governor is evaluated per-stage under governance hardening.
            "governor": 8,
            "provider": 1,
            "memory": 1,
            "persona": 1,
            "cluster": 1,
        }

        for namespace in expected_namespaces:
            namespace_meta = metadata.get(namespace, {})
            self.assertIsInstance(namespace_meta, dict)
            self.assertIn("call_count", namespace_meta)
            self.assertEqual(namespace_meta.get("call_count"), expected_call_counts[namespace])
            self.assertIn("volume", namespace_meta)
            self.assertEqual(
                namespace_meta.get("volume"),
                build_large_metadata_blob(namespace, call_index=expected_call_counts[namespace]),
            )

            volume = namespace_meta["volume"]
            self.assertEqual(len(volume.get("extra", {})), 240)
            self.assertEqual(len(volume.get("details", {}).get("debug", {}).get("trace", [])), 12)
            self.assertEqual(len(volume.get("arrays", {}).get("samples", [])), 20)
            self.assertEqual(len(volume.get("arrays", {}).get("matrix", [])), 6)
            self.assertTrue(
                volume["extra"]["field_001"].startswith(
                    f"{namespace}_value_{expected_call_counts[namespace]:03d}_"
                )
            )

        self.assertNotEqual(
            metadata["ingress"]["volume"]["extra"]["field_001"],
            metadata["safety"]["volume"]["extra"]["field_001"],
        )
        self.assertNotEqual(
            metadata["provider"]["volume"]["details"]["debug"]["hash"],
            metadata["memory"]["volume"]["details"]["debug"]["hash"],
        )

        orchestrator_meta = metadata.get("orchestrator", {})
        self.assertTrue(orchestrator_meta.get("metadata_volume"))
        self.assertTrue(metadata.get("metadata_volume"))
        governance_checks = orchestrator_meta.get("governance", {}).get("stage_checks", [])
        self.assertEqual(
            [item.get("stage") for item in governance_checks],
            ["ingress", "safety", "governor", "memory", "persona", "cluster", "finalize"],
        )

    def test_metadata_volume_finalization_is_correct(self) -> None:
        run = run_full_pipeline(
            build_test_orchestrator(),
            build_test_context(),
            _metadata_volume_signal(),
            _metadata_volume_scena(),
        )

        payload = run.payload
        self.assertTrue(payload.get("allowed"))
        self.assertEqual(payload.get("output"), "provider:Stress test metadata volume|ingress")
        self.assertEqual(payload.get("persona_transition"), "Persona@Volume")
        self.assertEqual(payload.get("cluster_transition"), "Cluster@Volume")
        self.assertEqual(payload.get("persona"), "Persona@Volume")
        self.assertEqual(payload.get("cluster"), "Cluster@Volume")

        payload_meta = payload.get("metadata", {})
        self.assertEqual(payload_meta.get("scena"), "MainScena")
        self.assertEqual(payload_meta.get("timestamp"), "2026-01-01T12:00:00+00:00")
        governance = payload_meta.get("governance", {})
        self.assertEqual(governance.get("stage_count"), 8)
        self.assertEqual(governance.get("error_count"), 0)

        stages = payload.get("stages", [])
        self.assertEqual(len(stages), 8)
        self.assertEqual(stages[0].get("name"), "ingress")
        self.assertEqual(stages[-1].get("name"), "finalize")
        self.assertTrue(all(item.get("success") for item in stages))

        for namespace in ("ingress", "safety", "governor", "provider", "memory", "persona", "cluster"):
            volume = run.context.metadata[namespace].get("volume", {})
            self.assertEqual(len(volume.get("extra", {})), 240)

    def test_metadata_volume_pipeline_is_deterministic(self) -> None:
        scena = _metadata_volume_scena()
        signal = _metadata_volume_signal()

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

    def test_metadata_volume_no_nondeterministic_fields(self) -> None:
        scena = _metadata_volume_scena()
        signal = _metadata_volume_signal()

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

        snapshot1 = capture_determinism_surfaces(run1, label="metadata-volume-1")
        snapshot2 = capture_determinism_surfaces(run2, label="metadata-volume-2")

        self.assertEqual(snapshot1["replay_snapshot"], snapshot2["replay_snapshot"])
        self.assertEqual(snapshot1["payload"], snapshot2["payload"])
        self.assertEqual(snapshot1["metadata"], snapshot2["metadata"])
        assert_no_nondeterministic_fields(snapshot1)


if __name__ == "__main__":
    unittest.main()