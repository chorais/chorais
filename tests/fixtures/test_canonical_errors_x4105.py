"""Unit tests for X.4.10.5 canonical error fixtures."""

from __future__ import annotations

import unittest
from copy import deepcopy
from typing import Any

from tests.fixtures.canonical_errors import (
    ALL_ERRORS,
    ALL_ERROR_SHAPES,
    CLUSTER_ERROR,
    CLUSTER_ERROR_METADATA,
    CLUSTER_ERROR_SHAPE,
    CUSTOM_STAGE_ERROR,
    CUSTOM_STAGE_ERROR_METADATA,
    CUSTOM_STAGE_ERROR_SHAPE,
    ClusterError,
    CustomStageError,
    GOVERNOR_ERROR,
    GOVERNOR_ERROR_METADATA,
    GOVERNOR_ERROR_SHAPE,
    GovernorError,
    MEMORY_ERROR,
    MEMORY_ERROR_METADATA,
    MEMORY_ERROR_SHAPE,
    MemoryError,
    PERSONA_ERROR,
    PERSONA_ERROR_METADATA,
    PERSONA_ERROR_SHAPE,
    PersonaError,
    PROVIDER_ERROR,
    PROVIDER_ERROR_METADATA,
    PROVIDER_ERROR_SHAPE,
    ProviderError,
    SAFETY_ERROR,
    SAFETY_ERROR_METADATA,
    SAFETY_ERROR_SHAPE,
    SafetyError,
)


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
        return
    if isinstance(value, str):
        value.encode("ascii")


class TestCanonicalErrorsX4105(unittest.TestCase):
    def test_error_objects_are_correct_types(self) -> None:
        self.assertIsInstance(SAFETY_ERROR, SafetyError)
        self.assertIsInstance(GOVERNOR_ERROR, GovernorError)
        self.assertIsInstance(PROVIDER_ERROR, ProviderError)
        self.assertIsInstance(MEMORY_ERROR, MemoryError)
        self.assertIsInstance(PERSONA_ERROR, PersonaError)
        self.assertIsInstance(CLUSTER_ERROR, ClusterError)
        self.assertIsInstance(CUSTOM_STAGE_ERROR, CustomStageError)

    def test_error_messages_are_deterministic(self) -> None:
        expected = {
            "safety": "forbidden_content",
            "governor": "token_limit_exceeded",
            "provider": "mock_provider_failure",
            "memory": "mock_memory_failure",
            "persona": "mock_persona_failure",
            "cluster": "mock_cluster_failure",
            "custom": "mock_custom_stage_failure",
        }
        for key, (error, _) in ALL_ERRORS.items():
            self.assertEqual(error.message, expected[key])
            self.assertEqual(error.args[0], expected[key])

    def test_error_metadata_is_correct(self) -> None:
        expected = {
            "safety": SAFETY_ERROR_METADATA,
            "governor": GOVERNOR_ERROR_METADATA,
            "provider": PROVIDER_ERROR_METADATA,
            "memory": MEMORY_ERROR_METADATA,
            "persona": PERSONA_ERROR_METADATA,
            "cluster": CLUSTER_ERROR_METADATA,
            "custom": CUSTOM_STAGE_ERROR_METADATA,
        }
        for key, (_, metadata) in ALL_ERRORS.items():
            self.assertEqual(metadata, expected[key])
            self.assertEqual(tuple(metadata.keys()), ("reason",))

    def test_error_serialization_shapes_are_correct(self) -> None:
        expected_shapes = {
            "safety": SAFETY_ERROR_SHAPE,
            "governor": GOVERNOR_ERROR_SHAPE,
            "provider": PROVIDER_ERROR_SHAPE,
            "memory": MEMORY_ERROR_SHAPE,
            "persona": PERSONA_ERROR_SHAPE,
            "cluster": CLUSTER_ERROR_SHAPE,
            "custom": CUSTOM_STAGE_ERROR_SHAPE,
        }
        self.assertEqual(ALL_ERROR_SHAPES, expected_shapes)

        for key, shape in ALL_ERROR_SHAPES.items():
            self.assertEqual(set(shape.keys()), {"type", "message", "metadata"})
            self.assertEqual(shape["message"], ALL_ERRORS[key][0].message)
            self.assertEqual(shape["metadata"], ALL_ERRORS[key][1])
            self.assertEqual(tuple(shape["metadata"].keys()), ("reason",))

    def test_error_registry_contains_expected_keys(self) -> None:
        expected_keys = {"safety", "governor", "provider", "memory", "persona", "cluster", "custom"}
        self.assertEqual(set(ALL_ERRORS.keys()), expected_keys)
        self.assertEqual(set(ALL_ERROR_SHAPES.keys()), expected_keys)

        snapshot_a = deepcopy(ALL_ERROR_SHAPES)
        snapshot_b = deepcopy(ALL_ERROR_SHAPES)
        self.assertEqual(snapshot_a, snapshot_b)
        _scan_nondeterministic(snapshot_a)


if __name__ == "__main__":
    unittest.main()