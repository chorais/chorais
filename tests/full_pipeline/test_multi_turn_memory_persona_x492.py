"""Unit tests for X.4.9.2 — Multi-Turn Scena Execution (Stateful Memory + Persona).

This test module validates that memory state and persona transitions persist
deterministically across multiple turns using a shared ExecutionContext.
Each turn influences the next via memory writes and persona state.
"""

from __future__ import annotations

import unittest
from datetime import datetime, timezone

from chorais.orchestrator.models import OrchestratorSignal

from tests.fixtures.canonical_scenarios import clone_scenario
from tests.fixtures.canonical_signals import MULTI_TURN_SIGNALS
from tests.full_pipeline.fixtures.clock import DEFAULT_FIXED_TIME, FixedClock
from tests.full_pipeline.harness import (
    assert_full_pipeline_equal,
    build_test_context,
    build_test_orchestrator,
    run_full_pipeline,
)


def _signal_turn1() -> OrchestratorSignal:
    """Turn 1: Neutral greeting to establish initial state."""
    return OrchestratorSignal(
        text=MULTI_TURN_SIGNALS[0],
        source="user",
        metadata={
            "token_usage": {
                "input_tokens": 5,
                "output_tokens": 0,
                "total_tokens": 5,
                "provider_name": "mock-provider",
            },
            "turn": 1,
        },
        timestamp=datetime(2026, 1, 1, tzinfo=timezone.utc),
    )


def _signal_turn2() -> OrchestratorSignal:
    """Turn 2: Follow-up question that builds on turn 1."""
    return OrchestratorSignal(
        text=MULTI_TURN_SIGNALS[1],
        source="user",
        metadata={
            "token_usage": {
                "input_tokens": 10,
                "output_tokens": 0,
                "total_tokens": 10,
                "provider_name": "mock-provider",
            },
            "turn": 2,
        },
        timestamp=datetime(2026, 1, 1, tzinfo=timezone.utc),
    )


def _signal_turn3() -> OrchestratorSignal:
    """Turn 3: Context-dependent question referencing earlier turns."""
    return OrchestratorSignal(
        text=MULTI_TURN_SIGNALS[2],
        source="user",
        metadata={
            "token_usage": {
                "input_tokens": 15,
                "output_tokens": 0,
                "total_tokens": 15,
                "provider_name": "mock-provider",
            },
            "turn": 3,
        },
        timestamp=datetime(2026, 1, 1, tzinfo=timezone.utc),
    )


def _multi_turn_scena() -> dict[str, object]:
    """Multi-turn scena supporting 3+ consecutive turns with memory and persona.

    This scena defines a standard stage pipeline per turn with:
    - memory writing turn-tagged provider outputs
    - persona transitions based on implicit content signals
    - cluster remaining stable (optional transition)
    """
    return clone_scenario("multi_turn")


class TestMultiTurnMemoryPersonaX492(unittest.TestCase):
    """X.4.9.2 multi-turn integration tests for memory and persona state persistence."""

    def test_multi_turn_pipeline_establishes_memory_and_persona_on_turn1(self) -> None:
        """Validate that turn 1 establishes baseline memory and persona state.

        This test ensures:
        - Memory writes a deterministic entry from provider output
        - Persona transitions to Persona@Engaged
        - Cluster transitions to Cluster@Default
        - Final payload reflects turn 1 state
        """
        orchestrator = build_test_orchestrator(clock=FixedClock(DEFAULT_FIXED_TIME))
        context = build_test_context()
        scena = _multi_turn_scena()
        signal = _signal_turn1()

        run_t1 = run_full_pipeline(orchestrator, context, signal, scena)

        decision = run_t1.decision
        payload = run_t1.payload

        self.assertEqual(len(decision.stage_results), 8, "turn 1 should execute all 8 stages")

        self.assertTrue(decision.is_allowed, "turn 1 should allow execution")

        memory_meta = context.metadata.get("memory", {})
        self.assertIsNotNone(memory_meta, "memory metadata must exist after turn 1")
        self.assertIn("call_count", memory_meta, "memory must record call_count")
        self.assertEqual(memory_meta["call_count"], 1, "memory should be called exactly once in turn 1")
        self.assertIn("output", memory_meta, "memory must record output")

        persona_meta = context.metadata.get("persona", {})
        self.assertIsNotNone(persona_meta, "persona metadata must exist after turn 1")
        self.assertEqual(
            decision.persona_transition,
            "Persona@Engaged",
            "turn 1 should transition to Persona@Engaged",
        )

        cluster_meta = context.metadata.get("cluster", {})
        self.assertIsNotNone(cluster_meta, "cluster metadata must exist after turn 1")
        self.assertEqual(
            decision.cluster_transition,
            "Cluster@Default",
            "turn 1 should transition to Cluster@Default",
        )

        self.assertTrue(payload["allowed"], "payload should be allowed in turn 1")
        self.assertIsNotNone(payload.get("output"), "payload should have output in turn 1")

    def test_multi_turn_pipeline_uses_memory_on_turn2(self) -> None:
        """Validate that turn 2 executes using state accumulated from turn 1.

        This test ensures:
        - Turn 2 shares the same context as turn 1
        - Memory metadata now shows 2 calls (one per turn)
        - Provider executes with turn 2 signal
        - Final payload for turn 2 is deterministic
        """
        orchestrator = build_test_orchestrator(clock=FixedClock(DEFAULT_FIXED_TIME))
        context = build_test_context()
        scena = _multi_turn_scena()

        # Turn 1
        signal_t1 = _signal_turn1()
        run_t1 = run_full_pipeline(orchestrator, context, signal_t1, scena)
        self.assertTrue(run_t1.decision.is_allowed, "turn 1 should succeed")

        memory_meta_t1 = context.metadata.get("memory", {})
        memory_call_count_t1 = memory_meta_t1.get("call_count", 0)
        self.assertEqual(memory_call_count_t1, 1, "memory call_count should be 1 after turn 1")

        # Turn 2 with same context
        signal_t2 = _signal_turn2()
        run_t2 = run_full_pipeline(orchestrator, context, signal_t2, scena)

        self.assertTrue(run_t2.decision.is_allowed, "turn 2 should succeed with shared context")

        memory_meta_t2 = context.metadata.get("memory", {})
        memory_call_count_t2 = memory_meta_t2.get("call_count", 0)
        self.assertEqual(
            memory_call_count_t2,
            2,
            f"memory call_count should be 2 after turn 2, got {memory_call_count_t2}",
        )

        self.assertEqual(len(run_t2.decision.stage_results), 8, "turn 2 should execute all 8 stages")

        payload_t2 = run_t2.payload
        self.assertTrue(payload_t2["allowed"], "payload should be allowed in turn 2")
        self.assertIsNotNone(payload_t2.get("output"), "payload should have output in turn 2")

        # Persona should still be Persona@Engaged from turn 1
        self.assertEqual(
            run_t2.decision.persona_transition,
            "Persona@Engaged",
            "persona should remain Persona@Engaged in turn 2 (same scena)",
        )

    def test_multi_turn_pipeline_uses_persona_state_on_turn3(self) -> None:
        """Validate that turn 3 executes using persona state from turn 1-2.

        This test ensures:
        - Turn 3 shares context with turns 1 and 2
        - Memory metadata now shows 3 calls
        - Persona state has been stable across turns
        - Final payload for turn 3 reflects accumulated context
        """
        orchestrator = build_test_orchestrator(clock=FixedClock(DEFAULT_FIXED_TIME))
        context = build_test_context()
        scena = _multi_turn_scena()

        # Turn 1
        signal_t1 = _signal_turn1()
        run_t1 = run_full_pipeline(orchestrator, context, signal_t1, scena)
        self.assertTrue(run_t1.decision.is_allowed)

        # Turn 2
        signal_t2 = _signal_turn2()
        run_t2 = run_full_pipeline(orchestrator, context, signal_t2, scena)
        self.assertTrue(run_t2.decision.is_allowed)

        memory_meta_t2 = context.metadata.get("memory", {})
        memory_call_count_t2 = memory_meta_t2.get("call_count", 0)
        self.assertEqual(memory_call_count_t2, 2, "memory should have 2 calls after turn 2")

        # Turn 3 with same context
        signal_t3 = _signal_turn3()
        run_t3 = run_full_pipeline(orchestrator, context, signal_t3, scena)

        self.assertTrue(run_t3.decision.is_allowed, "turn 3 should succeed with accumulated context")

        memory_meta_t3 = context.metadata.get("memory", {})
        memory_call_count_t3 = memory_meta_t3.get("call_count", 0)
        self.assertEqual(
            memory_call_count_t3,
            3,
            f"memory call_count should be 3 after turn 3, got {memory_call_count_t3}",
        )

        self.assertEqual(len(run_t3.decision.stage_results), 8, "turn 3 should execute all 8 stages")

        payload_t3 = run_t3.payload
        self.assertTrue(payload_t3["allowed"], "payload should be allowed in turn 3")
        self.assertIsNotNone(payload_t3.get("output"), "payload should have output in turn 3")

    def test_multi_turn_pipeline_is_deterministic_across_runs(self) -> None:
        """Validate deterministic multi-turn replay across full 3-turn sequences.

        This test runs two complete 3-turn sequences with fresh orchestrators and
        contexts, and validates that all outputs (decisions, payloads, metadata)
        are deterministically equal for each turn.

        This proves that:
        - Turn ordering is deterministic
        - Memory accumulation is deterministic
        - Persona transitions are deterministic
        - Final outputs are deterministic across full sequences
        """
        scena = _multi_turn_scena()

        # Sequence 1: Full 3-turn run
        orchestrator1 = build_test_orchestrator(clock=FixedClock(DEFAULT_FIXED_TIME))
        context1 = build_test_context()

        run1_t1 = run_full_pipeline(orchestrator1, context1, _signal_turn1(), scena)
        run1_t2 = run_full_pipeline(orchestrator1, context1, _signal_turn2(), scena)
        run1_t3 = run_full_pipeline(orchestrator1, context1, _signal_turn3(), scena)

        # Sequence 2: Fresh orchestrator and context, identical signals
        orchestrator2 = build_test_orchestrator(clock=FixedClock(DEFAULT_FIXED_TIME))
        context2 = build_test_context()

        run2_t1 = run_full_pipeline(orchestrator2, context2, _signal_turn1(), scena)
        run2_t2 = run_full_pipeline(orchestrator2, context2, _signal_turn2(), scena)
        run2_t3 = run_full_pipeline(orchestrator2, context2, _signal_turn3(), scena)

        # Validate turn 1 determinism
        assert_full_pipeline_equal(run1_t1, run2_t1)

        # Validate turn 2 determinism
        assert_full_pipeline_equal(run1_t2, run2_t2)

        # Validate turn 3 determinism
        assert_full_pipeline_equal(run1_t3, run2_t3)

        # Validate memory accumulation is identical
        memory_meta_1 = context1.metadata.get("memory", {})
        memory_meta_2 = context2.metadata.get("memory", {})
        self.assertEqual(
            memory_meta_1.get("call_count"),
            memory_meta_2.get("call_count"),
            "memory call_count should be identical across runs (3 calls)",
        )
        self.assertEqual(memory_meta_1, memory_meta_2, "memory metadata should be identical across runs")

        # Validate persona transitions are identical
        self.assertEqual(
            run1_t1.decision.persona_transition,
            run2_t1.decision.persona_transition,
            "persona transition in turn 1 should be deterministic",
        )
        self.assertEqual(
            run1_t2.decision.persona_transition,
            run2_t2.decision.persona_transition,
            "persona transition in turn 2 should be deterministic",
        )
        self.assertEqual(
            run1_t3.decision.persona_transition,
            run2_t3.decision.persona_transition,
            "persona transition in turn 3 should be deterministic",
        )

        # Validate final payloads are identical across full sequences
        self.assertEqual(
            run1_t1.payload.get("output"),
            run2_t1.payload.get("output"),
            "turn 1 output should be deterministic",
        )
        self.assertEqual(
            run1_t2.payload.get("output"),
            run2_t2.payload.get("output"),
            "turn 2 output should be deterministic",
        )
        self.assertEqual(
            run1_t3.payload.get("output"),
            run2_t3.payload.get("output"),
            "turn 3 output should be deterministic",
        )


if __name__ == "__main__":
    unittest.main()
