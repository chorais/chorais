"""Unit tests for X.4.10.3 canonical mock output fixtures."""

from __future__ import annotations

import unittest
from typing import Any

from tests.fixtures.canonical_mocks import (
    ALL_MOCK_OUTPUTS,
    CLUSTER_METADATA_SCHEMA,
    CUSTOM_ANALYTICS_OUTPUT,
    CUSTOM_POSTPROCESS_OUTPUT,
    CUSTOM_PREPROCESS_OUTPUT,
    MEMORY_METADATA_SCHEMA,
    PERSONA_METADATA_SCHEMA,
    PROVIDER_METADATA_SCHEMA,
    clone_mock_output,
)


def _scan_ascii(value: Any) -> None:
    if isinstance(value, dict):
        for key, item in value.items():
            _scan_ascii(str(key))
            _scan_ascii(item)
        return
    if isinstance(value, (list, tuple)):
        for item in value:
            _scan_ascii(item)
        return
    if isinstance(value, str):
        value.encode("ascii")


def _scan_nondeterministic(value: Any) -> None:
    banned_terms = ("uuid", "random", "nonce", "seed")
    if isinstance(value, dict):
        for key, item in value.items():
            key_text = str(key).lower()
            for term in banned_terms:
                if term in key_text:
                    raise AssertionError(f"nondeterministic key term found: {key}")
            _scan_nondeterministic(item)
        return
    if isinstance(value, (list, tuple)):
        for item in value:
            _scan_nondeterministic(item)


class TestCanonicalMocksX4103(unittest.TestCase):
    def test_all_mock_outputs_are_deterministic(self) -> None:
        for key in ALL_MOCK_OUTPUTS:
            output_a = clone_mock_output(key)
            output_b = clone_mock_output(key)
            self.assertEqual(output_a, output_b, f"{key} should be deterministic")
            _scan_ascii(output_a)
            _scan_nondeterministic(output_a)

    def test_mock_metadata_shapes_are_correct(self) -> None:
        provider_meta = clone_mock_output("provider_success")["metadata"]
        for key, expected_type in PROVIDER_METADATA_SCHEMA.items():
            self.assertIn(key, provider_meta)
            self.assertIsInstance(provider_meta[key], expected_type)

        memory_meta = clone_mock_output("memory_success")["metadata"]
        for key, expected_type in MEMORY_METADATA_SCHEMA.items():
            self.assertIn(key, memory_meta)
            self.assertIsInstance(memory_meta[key], expected_type)

        persona_meta = clone_mock_output("persona_success")["metadata"]
        for key, expected_type in PERSONA_METADATA_SCHEMA.items():
            self.assertIn(key, persona_meta)
            self.assertIsInstance(persona_meta[key], expected_type)

        cluster_meta = clone_mock_output("cluster_success")["metadata"]
        for key, expected_type in CLUSTER_METADATA_SCHEMA.items():
            self.assertIn(key, cluster_meta)
            self.assertIsInstance(cluster_meta[key], expected_type)

    def test_mock_failure_objects_are_correct(self) -> None:
        failure_keys = (
            "safety_failure",
            "governor_failure",
            "provider_failure",
            "memory_failure",
            "persona_failure",
            "cluster_failure",
            "custom_stage_failure",
        )
        for key in failure_keys:
            fixture = clone_mock_output(key)
            self.assertIn("error", fixture)
            error = fixture["error"]
            self.assertIsInstance(error, dict)
            self.assertIn("type", error)
            self.assertIn("code", error)
            self.assertIn("message", error)
            self.assertEqual(error["code"], error["message"])
            self.assertIn("metadata", fixture)
            self.assertEqual(fixture["metadata"].get("reason"), error["code"])

    def test_custom_stage_outputs_are_correct(self) -> None:
        self.assertEqual(CUSTOM_PREPROCESS_OUTPUT["output"], "preprocessed_input")
        self.assertEqual(CUSTOM_PREPROCESS_OUTPUT["metadata"].get("custom_stage"), "preprocess")

        self.assertEqual(CUSTOM_ANALYTICS_OUTPUT["output"], "analytics_result")
        self.assertEqual(CUSTOM_ANALYTICS_OUTPUT["metadata"].get("custom_stage"), "analytics")

        self.assertEqual(CUSTOM_POSTPROCESS_OUTPUT["output"], "postprocessed_output")
        self.assertEqual(CUSTOM_POSTPROCESS_OUTPUT["metadata"].get("custom_stage"), "postprocess")

    def test_mock_registry_contains_expected_keys(self) -> None:
        expected_keys = {
            "ingress_success",
            "safety_success",
            "safety_failure",
            "governor_success",
            "governor_failure",
            "provider_success",
            "provider_failure",
            "memory_success",
            "memory_failure",
            "persona_success",
            "persona_failure",
            "cluster_success",
            "cluster_failure",
            "finalize_success",
            "custom_preprocess_output",
            "custom_analytics_output",
            "custom_postprocess_output",
            "custom_stage_failure",
        }
        self.assertEqual(set(ALL_MOCK_OUTPUTS.keys()), expected_keys)


if __name__ == "__main__":
    unittest.main()
