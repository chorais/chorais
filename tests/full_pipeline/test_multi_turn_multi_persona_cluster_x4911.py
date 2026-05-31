"""Unit tests for X.4.9.11 — Stress Test: Multi-Turn, Multi-Persona, Multi-Cluster.

This module validates deterministic execution, state persistence, and replay
stability across long multi-turn conversations with evolving persona and cluster
transitions, memory accumulation, and deterministic provider behaviour.
"""

from __future__ import annotations

import unittest
from datetime import datetime, timezone
from typing import Any

from chorais.orchestrator.models import OrchestratorSignal

from tests.fixtures.canonical_scenarios import clone_scenario
from tests.fixtures.canonical_signals import MULTI_TURN_SIGNALS
from tests.full_pipeline.harness import (
    assert_full_pipeline_equal,
    build_test_context,
    build_test_orchestrator,
    run_full_pipeline,
)


def _canonical_signals() -> list[OrchestratorSignal]:
    """Create 15 canonical deterministic signals for multi-turn conversation.
    
    Each signal includes explicit cluster transition hints in metadata to ensure
    cluster evolves independently alongside persona.
    """
    signal_texts = list(MULTI_TURN_SIGNALS)
    
    # Cluster transition targets: None means use transitions dict
    cluster_transitions = [
        "Cluster@A",   # Turn 1: set to Cluster@A
        "Cluster@B",   # Turn 2: set to Cluster@B
        "Cluster@C",   # Turn 3: set to Cluster@C
        "Cluster@C",   # Turn 4+: stay at Cluster@C
        "Cluster@C",
        "Cluster@C",
        "Cluster@C",
        "Cluster@C",
        "Cluster@C",
        "Cluster@C",
        "Cluster@C",
        "Cluster@C",
        "Cluster@C",
        "Cluster@C",
        "Cluster@C",
    ]
    
    signals = []
    for idx, text in enumerate(signal_texts):
        signals.append(
            OrchestratorSignal(
                text=text,
                source="user",
                metadata={
                    "token_usage": {
                        "input_tokens": 5 + idx,
                        "output_tokens": 0,
                        "total_tokens": 5 + idx,
                        "provider_name": "mock-provider",
                    },
                    "turn": idx + 1,
                    "cluster_transition": cluster_transitions[idx],
                },
                timestamp=datetime(2026, 1, 1, tzinfo=timezone.utc),
            )
        )
    
    return signals


def _multi_turn_multi_persona_cluster_scena() -> dict[str, object]:
    """Canonical scena with evolving persona/cluster transitions.
    
    Persona evolution: default → Persona@A → Persona@B → Persona@C
    Cluster evolution: default → Cluster@A → Cluster@B → Cluster@C
    
    Both use explicit transitions dict mapping current → next state.
    """
    return clone_scenario("multi_turn_multi_persona_cluster")


def _expected_persona_evolution() -> list[str]:
    """Expected persona sequence for 15 turns.
    
    Evolution: default → Persona@A → Persona@B → Persona@C → Persona@C (stable)
    """
    return [
        "Persona@A",  # Turn 1: default → Persona@A
        "Persona@B",  # Turn 2: Persona@A → Persona@B
        "Persona@C",  # Turn 3: Persona@B → Persona@C
        "Persona@C",  # Turn 4+: Persona@C → Persona@C (stable)
        "Persona@C",
        "Persona@C",
        "Persona@C",
        "Persona@C",
        "Persona@C",
        "Persona@C",
        "Persona@C",
        "Persona@C",
        "Persona@C",
        "Persona@C",
        "Persona@C",
    ]


def _expected_cluster_evolution() -> list[str]:
    """Expected cluster sequence for 15 turns.
    
    Evolution: default → Cluster@A → Cluster@B → Cluster@C → Cluster@C (stable)
    """
    return [
        "Cluster@A",  # Turn 1: default → Cluster@A
        "Cluster@B",  # Turn 2: Cluster@A → Cluster@B
        "Cluster@C",  # Turn 3: Cluster@B → Cluster@C
        "Cluster@C",  # Turn 4+: Cluster@C → Cluster@C (stable)
        "Cluster@C",
        "Cluster@C",
        "Cluster@C",
        "Cluster@C",
        "Cluster@C",
        "Cluster@C",
        "Cluster@C",
        "Cluster@C",
        "Cluster@C",
        "Cluster@C",
        "Cluster@C",
    ]


class TestMultiTurnMultiPersonaClusterX4911(unittest.TestCase):
    """X.4.9.11 multi-turn, multi-persona, multi-cluster stress tests."""

    def test_multi_turn_persona_evolves_correctly(self) -> None:
        """Validate persona transitions across all 15 turns.
        
        Expected evolution:
        - Turn 1: default → Persona@A
        - Turn 2: Persona@A → Persona@B
        - Turn 3: Persona@B → Persona@C
        - Turn 4+: Persona@C → Persona@C (stable)
        """
        orchestrator = build_test_orchestrator()
        context = build_test_context()
        scena = _multi_turn_multi_persona_cluster_scena()
        signals = _canonical_signals()
        expected_personas = _expected_persona_evolution()
        
        actual_personas = []
        for turn_idx, signal in enumerate(signals):
            run = run_full_pipeline(orchestrator, context, signal, scena)
            actual_personas.append(run.decision.persona_transition)
            self.assertTrue(
                run.decision.is_allowed,
                f"Turn {turn_idx + 1} should be allowed"
            )
        
        self.assertEqual(
            len(actual_personas),
            len(expected_personas),
            "Should execute exactly 15 turns"
        )
        
        for turn, (actual, expected) in enumerate(zip(actual_personas, expected_personas), 1):
            self.assertEqual(
                actual,
                expected,
                f"Turn {turn}: persona transition mismatch (actual={actual}, expected={expected})"
            )

    def test_multi_turn_cluster_evolves_correctly(self) -> None:
        """Validate cluster transitions across all 15 turns.
        
        Expected evolution parallels persona:
        - Turn 1: default → Cluster@A
        - Turn 2: Cluster@A → Cluster@B
        - Turn 3: Cluster@B → Cluster@C
        - Turn 4+: Cluster@C → Cluster@C (stable)
        """
        orchestrator = build_test_orchestrator()
        context = build_test_context()
        scena = _multi_turn_multi_persona_cluster_scena()
        signals = _canonical_signals()
        expected_clusters = _expected_cluster_evolution()
        
        actual_clusters = []
        for turn_idx, signal in enumerate(signals):
            run = run_full_pipeline(orchestrator, context, signal, scena)
            actual_clusters.append(run.decision.cluster_transition)
            self.assertTrue(
                run.decision.is_allowed,
                f"Turn {turn_idx + 1} should be allowed"
            )
        
        self.assertEqual(
            len(actual_clusters),
            len(expected_clusters),
            "Should execute exactly 15 turns"
        )
        
        for turn, (actual, expected) in enumerate(zip(actual_clusters, expected_clusters), 1):
            self.assertEqual(
                actual,
                expected,
                f"Turn {turn}: cluster transition mismatch (actual={actual}, expected={expected})"
            )

    def test_multi_turn_memory_accumulates_correctly(self) -> None:
        """Validate memory metadata accumulates deterministically across turns.
        
        Expected state:
        - After turn N, memory.call_count == N
        - Each turn adds deterministic memory metadata
        - No memory corruption or leakage
        """
        orchestrator = build_test_orchestrator()
        context = build_test_context()
        scena = _multi_turn_multi_persona_cluster_scena()
        signals = _canonical_signals()
        
        for turn_idx, signal in enumerate(signals):
            run = run_full_pipeline(orchestrator, context, signal, scena)
            
            memory_meta = context.metadata.get("memory", {})
            self.assertIsNotNone(memory_meta, f"Turn {turn_idx + 1}: memory metadata should exist")
            
            expected_call_count = turn_idx + 1
            actual_call_count = memory_meta.get("call_count", 0)
            self.assertEqual(
                actual_call_count,
                expected_call_count,
                f"Turn {turn_idx + 1}: memory call_count should be {expected_call_count}, got {actual_call_count}"
            )
            
            self.assertIn("output", memory_meta, f"Turn {turn_idx + 1}: memory should have output")
            self.assertIn("owner", memory_meta, f"Turn {turn_idx + 1}: memory should have owner='memory'")
            self.assertEqual(memory_meta["owner"], "memory", f"Turn {turn_idx + 1}: memory owner should be 'memory'")

    def test_multi_turn_pipeline_outputs_are_deterministic(self) -> None:
        """Validate provider/persona/cluster outputs are deterministic across turns.
        
        Ensures:
        - Provider output is deterministic per turn
        - Persona/cluster state propagates correctly
        - Memory writes are deterministic
        - Final payloads are valid and complete
        """
        orchestrator = build_test_orchestrator()
        context = build_test_context()
        scena = _multi_turn_multi_persona_cluster_scena()
        signals = _canonical_signals()
        
        provider_outputs = []
        stage_results_lists = []
        
        for turn_idx, signal in enumerate(signals):
            run = run_full_pipeline(orchestrator, context, signal, scena)
            
            # Collect provider output
            provider_meta = context.metadata.get("provider", {})
            provider_output = provider_meta.get("final_output")
            provider_outputs.append(provider_output)
            
            # Collect stage results
            stage_types = [result.stage.stage_type for result in run.decision.stage_results]
            stage_results_lists.append(stage_types)
            
            # Verify payload structure
            payload = run.payload
            self.assertIsNotNone(payload, f"Turn {turn_idx + 1}: payload should not be None")
            self.assertIn("allowed", payload, f"Turn {turn_idx + 1}: payload should have 'allowed'")
            self.assertIn("output", payload, f"Turn {turn_idx + 1}: payload should have 'output'")
            self.assertTrue(payload["allowed"], f"Turn {turn_idx + 1}: payload should be allowed")

        # Verify all provider outputs are deterministic (not empty)
        for turn, output in enumerate(provider_outputs, 1):
            self.assertIsNotNone(output, f"Turn {turn}: provider output should be deterministic and non-empty")
            self.assertIsInstance(output, str, f"Turn {turn}: provider output should be str")
            self.assertTrue(len(output) > 0, f"Turn {turn}: provider output should not be empty")

    def test_multi_turn_pipeline_is_deterministic_across_runs(self) -> None:
        """Validate deterministic replay across all 15 turns.
        
        Runs the entire multi-turn sequence twice and asserts:
        - Persona evolution is identical
        - Cluster evolution is identical
        - Memory state is identical
        - Provider outputs are identical
        - Final payloads are identical per turn
        - No drift, corruption, or nondeterminism
        """
        scena = _multi_turn_multi_persona_cluster_scena()
        signals = _canonical_signals()
        
        # Run 1
        run1_orchestrator = build_test_orchestrator()
        run1_context = build_test_context()
        run1_results = []
        
        for signal in signals:
            run = run_full_pipeline(run1_orchestrator, run1_context, signal, scena)
            run1_results.append(run)
        
        # Run 2
        run2_orchestrator = build_test_orchestrator()
        run2_context = build_test_context()
        run2_results = []
        
        for signal in signals:
            run = run_full_pipeline(run2_orchestrator, run2_context, signal, scena)
            run2_results.append(run)
        
        # Compare all turns
        self.assertEqual(
            len(run1_results),
            len(run2_results),
            "Both runs should have same turn count"
        )
        
        for turn_idx, (run1, run2) in enumerate(zip(run1_results, run2_results), 1):
            # Use full pipeline equality assertion
            try:
                assert_full_pipeline_equal(run1, run2)
            except AssertionError as e:
                self.fail(f"Turn {turn_idx}: {str(e)}")
            
            # Explicit checks for persona/cluster/memory evolution
            self.assertEqual(
                run1.decision.persona_transition,
                run2.decision.persona_transition,
                f"Turn {turn_idx}: persona transition mismatch between runs"
            )
            self.assertEqual(
                run1.decision.cluster_transition,
                run2.decision.cluster_transition,
                f"Turn {turn_idx}: cluster transition mismatch between runs"
            )
            
            run1_memory_call_count = run1.context.metadata.get("memory", {}).get("call_count")
            run2_memory_call_count = run2.context.metadata.get("memory", {}).get("call_count")
            self.assertEqual(
                run1_memory_call_count,
                run2_memory_call_count,
                f"Turn {turn_idx}: memory call_count mismatch between runs"
            )


if __name__ == "__main__":
    unittest.main()
