"""Tests for X.4.10.7 canonical multi-turn conversation fixtures.

Validates determinism, correctness, and internal consistency of all multi-turn
fixture sequences defined in canonical_multi_turn.py.
"""

import unittest

from tests.fixtures.canonical_multi_turn import (
    CLUSTER_EVOLUTION_10,
    CLUSTER_EVOLUTION_20,
    MEMORY_ACCUMULATION_10,
    MEMORY_ACCUMULATION_20,
    MULTI_TURN_10,
    MULTI_TURN_20,
    MULTI_TURN_FIXTURES,
    MULTI_TURN_LIBRARY_VERSION,
    PERSONA_EVOLUTION_10,
    PERSONA_EVOLUTION_20,
    PROVIDER_OUTPUTS_10,
    PROVIDER_OUTPUTS_20,
)
from tests.fixtures.canonical_transitions import (
    CLUSTER_A,
    CLUSTER_B,
    CLUSTER_C,
    PERSONA_A,
    PERSONA_B,
    PERSONA_C,
)


class TestMultiTurnSignalsDeterministic(unittest.TestCase):
    """X.4.10.7 — signals are deterministic and ordered."""

    def test_multi_turn_signals_are_deterministic(self):
        # 10-turn sequence is stable and ASCII-only
        self.assertEqual(len(MULTI_TURN_10), 10)
        self.assertEqual(MULTI_TURN_10[0], "Hello")
        self.assertEqual(MULTI_TURN_10[-1], "Wrap up")
        for signal in MULTI_TURN_10:
            self.assertTrue(signal.isascii(), f"Non-ASCII signal: {signal!r}")

        # 20-turn sequence extends 10-turn cleanly
        self.assertEqual(len(MULTI_TURN_20), 20)
        self.assertEqual(MULTI_TURN_20[:10], list(MULTI_TURN_10))
        self.assertEqual(MULTI_TURN_20[-1], "Conclude the discussion")
        for signal in MULTI_TURN_20:
            self.assertTrue(signal.isascii(), f"Non-ASCII signal: {signal!r}")

        # Idempotent on repeated access
        self.assertEqual(MULTI_TURN_10, MULTI_TURN_10)
        self.assertEqual(MULTI_TURN_20, MULTI_TURN_20)


class TestPersonaEvolutionMatchesTransitionMaps(unittest.TestCase):
    """X.4.10.7 — persona evolution aligns with X.4.10.6 rules."""

    def test_persona_evolution_matches_transition_maps(self):
        self.assertEqual(len(PERSONA_EVOLUTION_10), 10)
        self.assertEqual(len(PERSONA_EVOLUTION_20), 20)

        # Turns 1-2 → PERSONA_A, turns 3-4 → PERSONA_B, turns 5-10 → PERSONA_C
        self.assertEqual(PERSONA_EVOLUTION_10[0], PERSONA_A)
        self.assertEqual(PERSONA_EVOLUTION_10[1], PERSONA_A)
        self.assertEqual(PERSONA_EVOLUTION_10[2], PERSONA_B)
        self.assertEqual(PERSONA_EVOLUTION_10[3], PERSONA_B)
        for turn in range(4, 10):
            self.assertEqual(PERSONA_EVOLUTION_10[turn], PERSONA_C)

        # Turns 11-20 remain stable at PERSONA_C
        for turn in range(10, 20):
            self.assertEqual(PERSONA_EVOLUTION_20[turn], PERSONA_C)

        # First 10 of the 20-turn sequence match the 10-turn sequence exactly
        self.assertEqual(PERSONA_EVOLUTION_20[:10], list(PERSONA_EVOLUTION_10))

        # All values are known persona IDs
        known = {PERSONA_A, PERSONA_B, PERSONA_C}
        for p in PERSONA_EVOLUTION_20:
            self.assertIn(p, known)


class TestClusterEvolutionMatchesTransitionMaps(unittest.TestCase):
    """X.4.10.7 — cluster evolution aligns with X.4.10.6 rules."""

    def test_cluster_evolution_matches_transition_maps(self):
        self.assertEqual(len(CLUSTER_EVOLUTION_10), 10)
        self.assertEqual(len(CLUSTER_EVOLUTION_20), 20)

        # Turns 1-2 → CLUSTER_A, turns 3-4 → CLUSTER_B, turns 5-10 → CLUSTER_C
        self.assertEqual(CLUSTER_EVOLUTION_10[0], CLUSTER_A)
        self.assertEqual(CLUSTER_EVOLUTION_10[1], CLUSTER_A)
        self.assertEqual(CLUSTER_EVOLUTION_10[2], CLUSTER_B)
        self.assertEqual(CLUSTER_EVOLUTION_10[3], CLUSTER_B)
        for turn in range(4, 10):
            self.assertEqual(CLUSTER_EVOLUTION_10[turn], CLUSTER_C)

        # Turns 11-20 remain stable at CLUSTER_C
        for turn in range(10, 20):
            self.assertEqual(CLUSTER_EVOLUTION_20[turn], CLUSTER_C)

        # First 10 of the 20-turn sequence match the 10-turn sequence exactly
        self.assertEqual(CLUSTER_EVOLUTION_20[:10], list(CLUSTER_EVOLUTION_10))

        # All values are known cluster IDs
        known = {CLUSTER_A, CLUSTER_B, CLUSTER_C}
        for c in CLUSTER_EVOLUTION_20:
            self.assertIn(c, known)


class TestMemoryAccumulationIsCorrect(unittest.TestCase):
    """X.4.10.7 — memory accumulates deterministically without mutation."""

    def test_memory_accumulation_is_correct(self):
        self.assertEqual(len(MEMORY_ACCUMULATION_10), 10)
        self.assertEqual(len(MEMORY_ACCUMULATION_20), 20)

        # Each entry has the correct shape
        for i, entry in enumerate(MEMORY_ACCUMULATION_10):
            self.assertIn("turn", entry)
            self.assertIn("value", entry)
            self.assertEqual(entry["turn"], i + 1)
            self.assertEqual(entry["value"], MULTI_TURN_10[i])
            # No extra keys (no metadata leakage)
            self.assertEqual(set(entry.keys()), {"turn", "value"})

        # 20-turn memory extends 10-turn without reordering
        for i in range(10):
            self.assertEqual(MEMORY_ACCUMULATION_20[i], MEMORY_ACCUMULATION_10[i])

        for i, entry in enumerate(MEMORY_ACCUMULATION_20):
            self.assertEqual(entry["turn"], i + 1)
            self.assertEqual(entry["value"], MULTI_TURN_20[i])

        # Entries are independent dicts (no aliasing between 10 and 20)
        MEMORY_ACCUMULATION_20[0]["__test__"] = True
        self.assertNotIn("__test__", MEMORY_ACCUMULATION_10[0])
        del MEMORY_ACCUMULATION_20[0]["__test__"]


class TestProviderOutputsMatchPersonaCluster(unittest.TestCase):
    """X.4.10.7 — provider outputs encode persona/cluster state correctly."""

    def test_provider_outputs_match_persona_cluster(self):
        self.assertEqual(len(PROVIDER_OUTPUTS_10), 10)
        self.assertEqual(len(PROVIDER_OUTPUTS_20), 20)

        # Each output is built from the corresponding persona+cluster
        for i, output in enumerate(PROVIDER_OUTPUTS_10):
            persona = PERSONA_EVOLUTION_10[i]
            cluster = CLUSTER_EVOLUTION_10[i]
            expected = f"provider_output[{persona}][{cluster}]"
            self.assertEqual(output, expected)

        for i, output in enumerate(PROVIDER_OUTPUTS_20):
            persona = PERSONA_EVOLUTION_20[i]
            cluster = CLUSTER_EVOLUTION_20[i]
            expected = f"provider_output[{persona}][{cluster}]"
            self.assertEqual(output, expected)

        # Spot-check deterministic values
        self.assertEqual(PROVIDER_OUTPUTS_10[0], "provider_output[Persona@A][Cluster@A]")
        self.assertEqual(PROVIDER_OUTPUTS_10[2], "provider_output[Persona@B][Cluster@B]")
        self.assertEqual(PROVIDER_OUTPUTS_10[4], "provider_output[Persona@C][Cluster@C]")


class TestMultiTurnRegistryContainsExpectedKeys(unittest.TestCase):
    """X.4.10.7 — registry is complete and structurally sound."""

    def test_multi_turn_registry_contains_expected_keys(self):
        self.assertIn("10_turn", MULTI_TURN_FIXTURES)
        self.assertIn("20_turn", MULTI_TURN_FIXTURES)

        required_keys = {"signals", "persona", "cluster", "memory", "provider"}
        for fixture_key in ("10_turn", "20_turn"):
            fixture = MULTI_TURN_FIXTURES[fixture_key]
            self.assertEqual(set(fixture.keys()), required_keys,
                             msg=f"Missing keys in {fixture_key!r} fixture")

        # Lengths are correct
        self.assertEqual(len(MULTI_TURN_FIXTURES["10_turn"]["signals"]), 10)
        self.assertEqual(len(MULTI_TURN_FIXTURES["10_turn"]["persona"]), 10)
        self.assertEqual(len(MULTI_TURN_FIXTURES["10_turn"]["cluster"]), 10)
        self.assertEqual(len(MULTI_TURN_FIXTURES["10_turn"]["memory"]), 10)
        self.assertEqual(len(MULTI_TURN_FIXTURES["10_turn"]["provider"]), 10)

        self.assertEqual(len(MULTI_TURN_FIXTURES["20_turn"]["signals"]), 20)
        self.assertEqual(len(MULTI_TURN_FIXTURES["20_turn"]["persona"]), 20)
        self.assertEqual(len(MULTI_TURN_FIXTURES["20_turn"]["cluster"]), 20)
        self.assertEqual(len(MULTI_TURN_FIXTURES["20_turn"]["memory"]), 20)
        self.assertEqual(len(MULTI_TURN_FIXTURES["20_turn"]["provider"]), 20)

        # Library version is present
        self.assertEqual(MULTI_TURN_LIBRARY_VERSION, "x4.10.7")


if __name__ == "__main__":
    unittest.main()
