"""Unit tests for X.4.10.4 canonical metadata schemas."""

from __future__ import annotations

import unittest
from copy import deepcopy
from typing import Any

from tests.fixtures.canonical_metadata import (
    ALL_FAILURE_METADATA_SCHEMAS,
    ALL_METADATA_SCHEMAS,
    CLUSTER_METADATA_SCHEMA,
    CUSTOM_STAGE_FAILURE_METADATA_SCHEMA,
    CUSTOM_STAGE_METADATA_SCHEMA,
    FINALIZE_METADATA_SCHEMA,
    GOVERNOR_FAILURE_METADATA_SCHEMA,
    GOVERNOR_METADATA_SCHEMA,
    INGRESS_METADATA_SCHEMA,
    MEMORY_FAILURE_METADATA_SCHEMA,
    MEMORY_METADATA_SCHEMA,
    PERSONA_FAILURE_METADATA_SCHEMA,
    PERSONA_METADATA_SCHEMA,
    PROVIDER_FAILURE_METADATA_SCHEMA,
    PROVIDER_METADATA_SCHEMA,
    SAFETY_FAILURE_METADATA_SCHEMA,
    SAFETY_METADATA_SCHEMA,
    validate_metadata_shape,
)
from tests.fixtures.canonical_mocks import clone_mock_output


def _scan_nondeterministic_terms(value: Any) -> None:
    banned_terms = ("uuid", "random", "nonce", "seed")
    if isinstance(value, dict):
        for key, item in value.items():
            key_text = str(key).lower()
            for term in banned_terms:
                if term in key_text:
                    raise AssertionError(f"nondeterministic key term found: {key}")
            _scan_nondeterministic_terms(item)
        return
    if isinstance(value, (list, tuple)):
        for item in value:
            _scan_nondeterministic_terms(item)


class TestCanonicalMetadataX4104(unittest.TestCase):
    def test_metadata_schemas_are_valid(self) -> None:
        allowed_scalar_types = {str, int, bool, list, dict}
        for registry in (ALL_METADATA_SCHEMAS, ALL_FAILURE_METADATA_SCHEMAS):
            for namespace, schema in registry.items():
                self.assertIsInstance(schema, dict)
                self.assertGreater(len(schema), 0, f"{namespace} schema must not be empty")
                for key, expected_type in schema.items():
                    self.assertIsInstance(key, str)
                    self.assertTrue(key, f"{namespace} schema key must be non-empty")
                    self.assertIn(
                        expected_type,
                        allowed_scalar_types,
                        f"{namespace}.{key} uses unsupported type {expected_type}",
                    )

    def test_metadata_schemas_are_deterministic(self) -> None:
        expected_success_key_order = {
            "ingress": ("ingress_version", "received"),
            "safety": ("safety_checks", "risk_score"),
            "governor": ("token_usage", "quota_remaining"),
            "provider": ("model", "latency_ms"),
            "memory": ("memory_write_count",),
            "persona": ("transition_from", "transition_to"),
            "cluster": ("transition_from", "transition_to"),
            "finalize": ("finalized",),
            "custom": ("custom_stage",),
        }
        for namespace, expected_order in expected_success_key_order.items():
            schema = ALL_METADATA_SCHEMAS[namespace]
            self.assertEqual(tuple(schema.keys()), expected_order)

        expected_failure_key_order = {
            "safety": ("reason",),
            "governor": ("reason",),
            "provider": ("reason",),
            "memory": ("reason",),
            "persona": ("reason",),
            "cluster": ("reason",),
            "custom": ("reason",),
        }
        for namespace, expected_order in expected_failure_key_order.items():
            schema = ALL_FAILURE_METADATA_SCHEMAS[namespace]
            self.assertEqual(tuple(schema.keys()), expected_order)

        self.assertEqual(deepcopy(ALL_METADATA_SCHEMAS), ALL_METADATA_SCHEMAS)
        self.assertEqual(deepcopy(ALL_FAILURE_METADATA_SCHEMAS), ALL_FAILURE_METADATA_SCHEMAS)

        _scan_nondeterministic_terms(ALL_METADATA_SCHEMAS)
        _scan_nondeterministic_terms(ALL_FAILURE_METADATA_SCHEMAS)

    def test_metadata_registry_contains_expected_keys(self) -> None:
        expected_success = {
            "ingress",
            "safety",
            "governor",
            "provider",
            "memory",
            "persona",
            "cluster",
            "finalize",
            "custom",
        }
        expected_failure = {
            "safety",
            "governor",
            "provider",
            "memory",
            "persona",
            "cluster",
            "custom",
        }
        self.assertEqual(set(ALL_METADATA_SCHEMAS.keys()), expected_success)
        self.assertEqual(set(ALL_FAILURE_METADATA_SCHEMAS.keys()), expected_failure)

    def test_metadata_schemas_match_mock_outputs(self) -> None:
        success_expectations = {
            "ingress_success": INGRESS_METADATA_SCHEMA,
            "safety_success": SAFETY_METADATA_SCHEMA,
            "governor_success": GOVERNOR_METADATA_SCHEMA,
            "provider_success": PROVIDER_METADATA_SCHEMA,
            "memory_success": MEMORY_METADATA_SCHEMA,
            "persona_success": PERSONA_METADATA_SCHEMA,
            "cluster_success": CLUSTER_METADATA_SCHEMA,
            "finalize_success": FINALIZE_METADATA_SCHEMA,
            "custom_preprocess_output": CUSTOM_STAGE_METADATA_SCHEMA,
            "custom_analytics_output": CUSTOM_STAGE_METADATA_SCHEMA,
            "custom_postprocess_output": CUSTOM_STAGE_METADATA_SCHEMA,
        }
        for fixture_name, schema in success_expectations.items():
            metadata = clone_mock_output(fixture_name).get("metadata", {})
            self.assertTrue(
                validate_metadata_shape(metadata, schema),
                f"{fixture_name} metadata should match canonical schema",
            )

        failure_expectations = {
            "safety_failure": SAFETY_FAILURE_METADATA_SCHEMA,
            "governor_failure": GOVERNOR_FAILURE_METADATA_SCHEMA,
            "provider_failure": PROVIDER_FAILURE_METADATA_SCHEMA,
            "memory_failure": MEMORY_FAILURE_METADATA_SCHEMA,
            "persona_failure": PERSONA_FAILURE_METADATA_SCHEMA,
            "cluster_failure": ALL_FAILURE_METADATA_SCHEMAS["cluster"],
            "custom_stage_failure": CUSTOM_STAGE_FAILURE_METADATA_SCHEMA,
        }
        for fixture_name, schema in failure_expectations.items():
            metadata = clone_mock_output(fixture_name).get("metadata", {})
            self.assertTrue(
                validate_metadata_shape(metadata, schema),
                f"{fixture_name} failure metadata should match canonical schema",
            )

    def test_metadata_schemas_match_stage_expectations(self) -> None:
        expected_stage_shapes = {
            "ingress": INGRESS_METADATA_SCHEMA,
            "safety": SAFETY_METADATA_SCHEMA,
            "governor": GOVERNOR_METADATA_SCHEMA,
            "provider": PROVIDER_METADATA_SCHEMA,
            "memory": MEMORY_METADATA_SCHEMA,
            "persona": PERSONA_METADATA_SCHEMA,
            "cluster": CLUSTER_METADATA_SCHEMA,
            "finalize": FINALIZE_METADATA_SCHEMA,
            "custom": CUSTOM_STAGE_METADATA_SCHEMA,
        }
        self.assertEqual(ALL_METADATA_SCHEMAS, expected_stage_shapes)

        expected_failure_shapes = {
            "safety": SAFETY_FAILURE_METADATA_SCHEMA,
            "governor": GOVERNOR_FAILURE_METADATA_SCHEMA,
            "provider": PROVIDER_FAILURE_METADATA_SCHEMA,
            "memory": MEMORY_FAILURE_METADATA_SCHEMA,
            "persona": PERSONA_FAILURE_METADATA_SCHEMA,
            "cluster": ALL_FAILURE_METADATA_SCHEMAS["cluster"],
            "custom": CUSTOM_STAGE_FAILURE_METADATA_SCHEMA,
        }
        self.assertEqual(ALL_FAILURE_METADATA_SCHEMAS, expected_failure_shapes)


if __name__ == "__main__":
    unittest.main()