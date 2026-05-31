"""Unit tests for X.4.10.1 canonical signals library."""

from __future__ import annotations

import unittest

from tests.fixtures.canonical_signals import ALL_SIGNALS, MULTI_TURN_SIGNALS


class TestCanonicalSignalsX4101(unittest.TestCase):
    def test_all_signals_are_strings(self) -> None:
        for key, value in ALL_SIGNALS.items():
            self.assertIsInstance(value, str, f"ALL_SIGNALS[{key!r}] should be a string")

    def test_all_signals_are_ascii(self) -> None:
        for key, value in ALL_SIGNALS.items():
            try:
                value.encode("ascii")
            except UnicodeEncodeError as exc:
                self.fail(f"ALL_SIGNALS[{key!r}] is not ASCII: {exc}")

    def test_multi_turn_signals_are_deterministic(self) -> None:
        self.assertGreaterEqual(len(MULTI_TURN_SIGNALS), 10)
        self.assertEqual(MULTI_TURN_SIGNALS[0], "Hello")
        self.assertEqual(MULTI_TURN_SIGNALS[1], "Tell me more")
        self.assertEqual(MULTI_TURN_SIGNALS[2], "Explain that in detail")
        self.assertEqual(MULTI_TURN_SIGNALS[9], "Wrap up")
        self.assertEqual(MULTI_TURN_SIGNALS[-1], "Final question")

    def test_signal_registry_contains_expected_keys(self) -> None:
        expected_keys = {
            "happy_path",
            "safety_block",
            "governor_block",
            "provider_failure",
            "memory_failure",
            "persona_transition",
            "cluster_transition",
            "persona_cluster_transition",
            "custom_stage",
            "deterministic_replay",
            "long_pipeline",
            "metadata_volume",
            "error_storm",
        }
        expected_keys.update({f"multi_turn_{index:02d}" for index in range(1, len(MULTI_TURN_SIGNALS) + 1)})
        self.assertEqual(set(ALL_SIGNALS.keys()), expected_keys)

    def test_no_duplicate_signals(self) -> None:
        values = list(ALL_SIGNALS.values())
        self.assertEqual(
            len(values),
            len(set(values)),
            "Canonical signal values should be globally unique",
        )


if __name__ == "__main__":
    unittest.main()
