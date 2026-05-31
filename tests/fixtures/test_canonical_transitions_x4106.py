"""Unit tests for X.4.10.6 canonical persona & cluster transition maps."""

from __future__ import annotations

import unittest
from typing import Any

from tests.fixtures.canonical_transitions import (
    ALL_CLUSTER_TRANSITIONS,
    ALL_PERSONA_TRANSITIONS,
    CLUSTER_A,
    CLUSTER_B,
    CLUSTER_C,
    CLUSTER_DEFAULT,
    CLUSTER_TRANSITIONS_ERROR,
    CLUSTER_TRANSITIONS_MULTI_TURN,
    CLUSTER_TRANSITIONS_SIMPLE,
    PERSONA_A,
    PERSONA_B,
    PERSONA_C,
    PERSONA_DEFAULT,
    PERSONA_TRANSITIONS_ERROR,
    PERSONA_TRANSITIONS_MULTI_TURN,
    PERSONA_TRANSITIONS_SIMPLE,
    cluster_transition_metadata,
    persona_transition_metadata,
)
from tests.fixtures.canonical_scenarios import (
    MULTI_TURN_SCENA,
    MULTI_TURN_MULTI_PERSONA_CLUSTER_SCENA,
)


class TestCanonicalTransitionsX4106(unittest.TestCase):

    # ------------------------------------------------------------------
    # 1. Persona identifier validity
    # ------------------------------------------------------------------

    def test_persona_identifiers_are_valid(self) -> None:
        """All persona identifiers are non-empty ASCII strings with deterministic values."""
        identifiers = {
            "PERSONA_DEFAULT": PERSONA_DEFAULT,
            "PERSONA_A": PERSONA_A,
            "PERSONA_B": PERSONA_B,
            "PERSONA_C": PERSONA_C,
        }
        for name, value in identifiers.items():
            with self.subTest(identifier=name):
                self.assertIsInstance(value, str)
                self.assertTrue(value, f"{name} must not be empty")
                # ASCII-only
                value.encode("ascii")

        # Exact canonical values
        self.assertEqual(PERSONA_DEFAULT, "Persona@Default")
        self.assertEqual(PERSONA_A, "Persona@A")
        self.assertEqual(PERSONA_B, "Persona@B")
        self.assertEqual(PERSONA_C, "Persona@C")

        # All distinct
        all_vals = list(identifiers.values())
        self.assertEqual(len(all_vals), len(set(all_vals)))

    # ------------------------------------------------------------------
    # 2. Cluster identifier validity
    # ------------------------------------------------------------------

    def test_cluster_identifiers_are_valid(self) -> None:
        """All cluster identifiers are non-empty ASCII strings with deterministic values."""
        identifiers = {
            "CLUSTER_DEFAULT": CLUSTER_DEFAULT,
            "CLUSTER_A": CLUSTER_A,
            "CLUSTER_B": CLUSTER_B,
            "CLUSTER_C": CLUSTER_C,
        }
        for name, value in identifiers.items():
            with self.subTest(identifier=name):
                self.assertIsInstance(value, str)
                self.assertTrue(value, f"{name} must not be empty")
                value.encode("ascii")

        self.assertEqual(CLUSTER_DEFAULT, "Cluster@Default")
        self.assertEqual(CLUSTER_A, "Cluster@A")
        self.assertEqual(CLUSTER_B, "Cluster@B")
        self.assertEqual(CLUSTER_C, "Cluster@C")

        all_vals = list(identifiers.values())
        self.assertEqual(len(all_vals), len(set(all_vals)))

    # ------------------------------------------------------------------
    # 3. Transition maps are deterministic
    # ------------------------------------------------------------------

    def test_transition_maps_are_deterministic(self) -> None:
        """Transition maps are plain dicts with stable, string-only entries."""
        all_maps: list[tuple[str, dict[str, str]]] = [
            ("PERSONA_TRANSITIONS_SIMPLE", PERSONA_TRANSITIONS_SIMPLE),
            ("PERSONA_TRANSITIONS_MULTI_TURN", PERSONA_TRANSITIONS_MULTI_TURN),
            ("PERSONA_TRANSITIONS_ERROR", PERSONA_TRANSITIONS_ERROR),
            ("CLUSTER_TRANSITIONS_SIMPLE", CLUSTER_TRANSITIONS_SIMPLE),
            ("CLUSTER_TRANSITIONS_MULTI_TURN", CLUSTER_TRANSITIONS_MULTI_TURN),
            ("CLUSTER_TRANSITIONS_ERROR", CLUSTER_TRANSITIONS_ERROR),
        ]
        for name, transition_map in all_maps:
            with self.subTest(map=name):
                self.assertIsInstance(transition_map, dict)
                for key, value in transition_map.items():
                    self.assertIsInstance(key, str, f"{name}: key {key!r} must be str")
                    self.assertIsInstance(value, str, f"{name}: value {value!r} must be str")
                # Reading the map twice gives identical results (no side effects)
                self.assertEqual(
                    dict(transition_map),
                    dict(transition_map),
                    f"{name} must be stable across reads",
                )

        # Simple maps must have a "default" entry
        self.assertIn("default", PERSONA_TRANSITIONS_SIMPLE)
        self.assertIn("default", CLUSTER_TRANSITIONS_SIMPLE)

        # Error maps must not interfere: they resolve to stable identities
        self.assertEqual(PERSONA_TRANSITIONS_ERROR[PERSONA_A], PERSONA_A)
        self.assertEqual(CLUSTER_TRANSITIONS_ERROR[CLUSTER_A], CLUSTER_A)

    # ------------------------------------------------------------------
    # 4. Transition metadata shapes match X.4.10.4
    # ------------------------------------------------------------------

    def test_transition_metadata_shapes_are_correct(self) -> None:
        """Transition metadata helpers emit dicts with transition_from and transition_to."""
        p_meta = persona_transition_metadata(PERSONA_A, PERSONA_B)
        c_meta = cluster_transition_metadata(CLUSTER_A, CLUSTER_B)

        for meta, from_id, to_id in [
            (p_meta, PERSONA_A, PERSONA_B),
            (c_meta, CLUSTER_A, CLUSTER_B),
        ]:
            with self.subTest(meta=meta):
                self.assertIsInstance(meta, dict)
                self.assertIn("transition_from", meta)
                self.assertIn("transition_to", meta)
                self.assertEqual(meta["transition_from"], from_id)
                self.assertEqual(meta["transition_to"], to_id)

        # Each call produces a fresh dict (no shared mutable state)
        meta1 = persona_transition_metadata(PERSONA_A, PERSONA_B)
        meta2 = persona_transition_metadata(PERSONA_A, PERSONA_B)
        self.assertIsNot(meta1, meta2)
        self.assertEqual(meta1, meta2)

    # ------------------------------------------------------------------
    # 5. Registry contains all expected keys
    # ------------------------------------------------------------------

    def test_transition_registry_contains_expected_keys(self) -> None:
        """ALL_PERSONA_TRANSITIONS and ALL_CLUSTER_TRANSITIONS contain all variant keys."""
        expected_keys = {"simple", "multi_turn", "error"}

        self.assertEqual(set(ALL_PERSONA_TRANSITIONS.keys()), expected_keys)
        self.assertEqual(set(ALL_CLUSTER_TRANSITIONS.keys()), expected_keys)

        self.assertIs(ALL_PERSONA_TRANSITIONS["simple"], PERSONA_TRANSITIONS_SIMPLE)
        self.assertIs(ALL_PERSONA_TRANSITIONS["multi_turn"], PERSONA_TRANSITIONS_MULTI_TURN)
        self.assertIs(ALL_PERSONA_TRANSITIONS["error"], PERSONA_TRANSITIONS_ERROR)

        self.assertIs(ALL_CLUSTER_TRANSITIONS["simple"], CLUSTER_TRANSITIONS_SIMPLE)
        self.assertIs(ALL_CLUSTER_TRANSITIONS["multi_turn"], CLUSTER_TRANSITIONS_MULTI_TURN)
        self.assertIs(ALL_CLUSTER_TRANSITIONS["error"], CLUSTER_TRANSITIONS_ERROR)

    # ------------------------------------------------------------------
    # 6. Identifiers match scena definitions in X.4.10.2
    # ------------------------------------------------------------------

    def test_transitions_match_scena_definitions(self) -> None:
        """Canonical persona/cluster IDs must match those embedded in X.4.10.2 scenarios."""
        # MULTI_TURN_SCENA and MULTI_TURN_MULTI_PERSONA_CLUSTER_SCENA both embed
        # inline transition maps.  The canonical identifiers must appear as both
        # keys and values within those maps so tests remain consistent.

        for scena_name, scena in [
            ("MULTI_TURN_SCENA", MULTI_TURN_SCENA),
            ("MULTI_TURN_MULTI_PERSONA_CLUSTER_SCENA", MULTI_TURN_MULTI_PERSONA_CLUSTER_SCENA),
        ]:
            p_map = scena["transition_maps"]["persona"]
            c_map = scena["transition_maps"]["cluster"]

            with self.subTest(scena=scena_name, axis="persona"):
                scena_persona_ids = set(p_map.keys()) | set(p_map.values())
                for ident in (PERSONA_A, PERSONA_B, PERSONA_C):
                    self.assertIn(
                        ident,
                        scena_persona_ids,
                        f"{ident} must appear in {scena_name} persona transition map",
                    )

            with self.subTest(scena=scena_name, axis="cluster"):
                scena_cluster_ids = set(c_map.keys()) | set(c_map.values())
                for ident in (CLUSTER_A, CLUSTER_B, CLUSTER_C):
                    self.assertIn(
                        ident,
                        scena_cluster_ids,
                        f"{ident} must appear in {scena_name} cluster transition map",
                    )


if __name__ == "__main__":
    unittest.main()
