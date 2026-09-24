"""Unit tests for X.4.9.0 full-pipeline harness and scaffolding."""

from __future__ import annotations

import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

from chorais.orchestrator.models import OrchestratorSignal

from tests.fixtures.canonical_scenarios import clone_scenario
from tests.fixtures.canonical_signals import HAPPY_PATH_SIGNAL
from tests.full_pipeline.fixtures.clock import DEFAULT_FIXED_TIME, FixedClock, IncrementingClock
from tests.full_pipeline.fixtures.registry import build_deterministic_registry_fixture
from tests.full_pipeline.fixtures.scena_loader import load_scena
from tests.full_pipeline.harness import (
    assert_full_pipeline_equal,
    build_test_context,
    build_test_orchestrator,
    run_full_pipeline,
)


def _signal() -> OrchestratorSignal:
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


def _base_scena() -> dict[str, object]:
    scena = clone_scenario("happy_path")
    scena["custom_stage_ranks"] = {"custom:analytics": 4}
    return scena


class TestFullPipelineHarnessX490(unittest.TestCase):
    def test_harness_construction_wires_deterministic_runtime(self) -> None:
        orchestrator = build_test_orchestrator()
        self.assertIsNotNone(orchestrator)
        self.assertTrue(hasattr(orchestrator, "ingress"))
        self.assertTrue(hasattr(orchestrator, "safety"))
        self.assertTrue(hasattr(orchestrator, "governor"))
        self.assertTrue(hasattr(orchestrator, "provider"))
        self.assertTrue(hasattr(orchestrator, "memory"))

        registry_fixture = build_deterministic_registry_fixture()
        self.assertEqual(
            registry_fixture.hub.categories(),
            [
                "clusters",
                "governors",
                "ingress",
                "memory",
                "personas",
                "pipe_chains",
                "pipes",
                "providers",
                "safety",
                "scenas",
                "workspace",
            ],
        )
        self.assertEqual(registry_fixture.providers.list(), ["mock-provider"])
        self.assertEqual(registry_fixture.memory.list(), ["mock-memory"])
        self.assertEqual(registry_fixture.safety.list(), ["mock-safety"])

    def test_fixed_and_incrementing_clock_behaviour(self) -> None:
        fixed = FixedClock(DEFAULT_FIXED_TIME)
        self.assertEqual(fixed.now(), DEFAULT_FIXED_TIME)
        self.assertEqual(fixed.now(), DEFAULT_FIXED_TIME)

        inc = IncrementingClock(DEFAULT_FIXED_TIME)
        self.assertEqual(inc.now(), DEFAULT_FIXED_TIME)
        self.assertEqual(inc.now(), DEFAULT_FIXED_TIME + timedelta(seconds=1))
        self.assertEqual(inc.now(), DEFAULT_FIXED_TIME + timedelta(seconds=2))

    def test_scena_loading_json_and_injection(self) -> None:
        scena = _base_scena()
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "scena.json"
            path.write_text(__import__("json").dumps(scena), encoding="utf-8")
            loaded = load_scena(
                path,
                custom_stages=[{"name": "analytics", "stage_type": "custom:analytics", "rank": 4}],
                scena_policies={"orchestrator_response_mode": "structured"},
            )

        stage_names = [stage["name"] for stage in loaded["stages"]]
        self.assertIn("analytics", stage_names)
        self.assertEqual(loaded["orchestrator_response_mode"], "structured")

    def test_scena_loading_yaml(self) -> None:
        yaml_text = """
name: MainScena
stages:
  - name: ingress
    stage_type: ingress
  - name: finalize
    stage_type: finalize
transitions:
  ingress: [finalize]
  finalize: []
entrypoint: ingress
"""
        try:
            loaded = load_scena(yaml_text)
        except ValueError as exc:
            if "PyYAML" in str(exc):
                self.skipTest("PyYAML is not available in this environment")
            raise
        self.assertEqual(loaded["name"], "MainScena")
        self.assertEqual(loaded["entrypoint"], "ingress")

    def test_full_pipeline_execution_returns_decision_payload_context(self) -> None:
        orchestrator = build_test_orchestrator(clock=FixedClock(DEFAULT_FIXED_TIME))
        context = build_test_context()

        run = run_full_pipeline(orchestrator, context, _signal(), _base_scena())

        self.assertTrue(hasattr(run.decision, "to_dict"))
        self.assertIsInstance(run.payload, dict)
        self.assertIs(run.context, context)
        self.assertIn("orchestrator", context.metadata)
        self.assertIn("ingress", context.metadata)
        self.assertIn("safety", context.metadata)
        self.assertIn("governor", context.metadata)
        self.assertIn("provider", context.metadata)
        self.assertIn("memory", context.metadata)

    def test_assert_full_pipeline_equal_detects_equal_and_unequal_runs(self) -> None:
        scena = _base_scena()

        run1 = run_full_pipeline(
            build_test_orchestrator(clock=FixedClock(DEFAULT_FIXED_TIME)),
            build_test_context(),
            _signal(),
            scena,
        )
        run2 = run_full_pipeline(
            build_test_orchestrator(clock=FixedClock(DEFAULT_FIXED_TIME)),
            build_test_context(),
            _signal(),
            scena,
        )

        assert_full_pipeline_equal(run1, run2)

        run2.payload["output"] = "mutated"
        with self.assertRaises(AssertionError):
            assert_full_pipeline_equal(run1, run2)


if __name__ == "__main__":
    unittest.main()
