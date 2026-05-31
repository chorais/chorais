"""Tests for X.4.10.10 canonical metadata volume fixtures.

Validates size, determinism, key stability, schema alignment, and registry
completeness for the high-volume metadata blobs in canonical_metadata_volume.py.
"""

import unittest

from tests.fixtures.canonical_metadata import (
    CLUSTER_METADATA_SCHEMA,
    CUSTOM_STAGE_METADATA_SCHEMA,
    FINALIZE_METADATA_SCHEMA,
    GOVERNOR_METADATA_SCHEMA,
    INGRESS_METADATA_SCHEMA,
    MEMORY_METADATA_SCHEMA,
    PERSONA_METADATA_SCHEMA,
    PROVIDER_METADATA_SCHEMA,
    SAFETY_METADATA_SCHEMA,
    validate_metadata_shape,
)
from tests.fixtures.canonical_metadata_volume import (
    CLUSTER_METADATA_LARGE,
    CUSTOM_STAGE_METADATA_LARGE,
    FINALIZE_METADATA_LARGE,
    GOVERNOR_METADATA_LARGE,
    INGRESS_METADATA_LARGE,
    MEMORY_METADATA_LARGE,
    METADATA_VOLUME_FIXTURES,
    METADATA_VOLUME_LIBRARY_VERSION,
    PERSONA_METADATA_LARGE,
    PROVIDER_METADATA_LARGE,
    SAFETY_METADATA_LARGE,
    make_large_metadata,
)


# All (blob, base_schema) pairs for table-driven tests
_SUBSYSTEM_PAIRS = [
    ("ingress",  INGRESS_METADATA_LARGE,       INGRESS_METADATA_SCHEMA),
    ("safety",   SAFETY_METADATA_LARGE,        SAFETY_METADATA_SCHEMA),
    ("governor", GOVERNOR_METADATA_LARGE,      GOVERNOR_METADATA_SCHEMA),
    ("provider", PROVIDER_METADATA_LARGE,      PROVIDER_METADATA_SCHEMA),
    ("memory",   MEMORY_METADATA_LARGE,        MEMORY_METADATA_SCHEMA),
    ("persona",  PERSONA_METADATA_LARGE,       PERSONA_METADATA_SCHEMA),
    ("cluster",  CLUSTER_METADATA_LARGE,       CLUSTER_METADATA_SCHEMA),
    ("finalize", FINALIZE_METADATA_LARGE,      FINALIZE_METADATA_SCHEMA),
    ("custom",   CUSTOM_STAGE_METADATA_LARGE,  CUSTOM_STAGE_METADATA_SCHEMA),
]


class TestLargeMetadataHasExpectedSize(unittest.TestCase):
    """X.4.10.10 — blobs carry at least 500 extra fields each."""

    def test_large_metadata_has_expected_size(self):
        for name, blob, _ in _SUBSYSTEM_PAIRS:
            extra = blob.get("extra", {})
            self.assertGreaterEqual(
                len(extra), 500,
                msg=f"{name!r} blob has only {len(extra)} extra fields (expected ≥ 500)",
            )

        # make_large_metadata respects the count parameter
        small = make_large_metadata("test", count=10)
        self.assertEqual(len(small["extra"]), 10)

        large = make_large_metadata("test", count=1000)
        self.assertEqual(len(large["extra"]), 1000)

        # Default is exactly 500
        default = make_large_metadata("test")
        self.assertEqual(len(default["extra"]), 500)


class TestLargeMetadataIsDeterministic(unittest.TestCase):
    """X.4.10.10 — two calls with the same args produce identical dicts."""

    def test_large_metadata_is_deterministic(self):
        for name, blob, _ in _SUBSYSTEM_PAIRS:
            # Module-level constants are stable
            call_a = blob
            call_b = blob
            self.assertIs(call_a, call_b, msg=f"{name!r} module-level blob is not a singleton")

        # make_large_metadata is deterministic by value
        result_a = make_large_metadata("replay", count=50)
        result_b = make_large_metadata("replay", count=50)
        self.assertEqual(result_a, result_b)

        # Fixed timestamp is present and constant across blobs
        for name, blob, _ in _SUBSYSTEM_PAIRS:
            self.assertEqual(
                blob["timestamp"], "2025-01-01T00:00:00Z",
                msg=f"{name!r} blob has unexpected timestamp",
            )
            self.assertEqual(blob["call_index"], 1)

        # Trace labels are deterministic
        sample = make_large_metadata("sample")
        self.assertEqual(sample["details"]["debug"]["trace"], [
            "sample_step1", "sample_step2", "sample_step3",
        ])
        self.assertEqual(sample["details"]["debug"]["hash"], "sample_hash_001")


class TestLargeMetadataKeysAreAsciiAndStable(unittest.TestCase):
    """X.4.10.10 — all keys and scalar values are ASCII strings, ints, or bools."""

    def _check_dict_recursively(self, d: dict, path: str) -> None:
        for key, value in d.items():
            self.assertIsInstance(key, str, msg=f"Non-string key at {path}.{key!r}")
            self.assertTrue(key.isascii(), msg=f"Non-ASCII key at {path}.{key!r}")
            if isinstance(value, dict):
                self._check_dict_recursively(value, f"{path}.{key}")
            elif isinstance(value, list):
                for item in value:
                    self.assertIsInstance(
                        item, (str, int, bool),
                        msg=f"Unexpected list item type at {path}.{key}: {type(item)}",
                    )
                    if isinstance(item, str):
                        self.assertTrue(item.isascii(), msg=f"Non-ASCII list item at {path}.{key}")
            else:
                self.assertIsInstance(
                    value, (str, int, bool),
                    msg=f"Unexpected value type at {path}.{key}: {type(value)}",
                )
                if isinstance(value, str):
                    self.assertTrue(value.isascii(), msg=f"Non-ASCII value at {path}.{key}")

    def test_large_metadata_keys_are_ascii_and_stable(self):
        for name, blob, _ in _SUBSYSTEM_PAIRS:
            self._check_dict_recursively(blob, name)

        # Extra field keys follow the deterministic naming pattern
        for name, blob, _ in _SUBSYSTEM_PAIRS:
            extra = blob["extra"]
            first_key = f"{name}_field_001"
            last_key = f"{name}_field_500"
            self.assertIn(first_key, extra, msg=f"Missing {first_key!r} in {name!r} extra")
            self.assertIn(last_key, extra, msg=f"Missing {last_key!r} in {name!r} extra")
            self.assertEqual(extra[first_key], f"{name}_value_001")
            self.assertEqual(extra[last_key], f"{name}_value_500")


class TestLargeMetadataAlignsWithBaseSchemas(unittest.TestCase):
    """X.4.10.10 — each blob satisfies its X.4.10.4 base schema at the top level."""

    def test_large_metadata_aligns_with_base_schemas(self):
        for name, blob, schema in _SUBSYSTEM_PAIRS:
            self.assertTrue(
                validate_metadata_shape(blob, schema),
                msg=(
                    f"{name!r} large blob does not satisfy its base schema.\n"
                    f"Schema: {schema}\n"
                    f"Top-level blob keys: {list(blob.keys())}"
                ),
            )

        # Structural top-level keys are always present
        for name, blob, _ in _SUBSYSTEM_PAIRS:
            for required in ("call_index", "timestamp", "details", "extra"):
                self.assertIn(
                    required, blob,
                    msg=f"{name!r} blob missing top-level key {required!r}",
                )


class TestMetadataVolumeRegistryContainsExpectedKeys(unittest.TestCase):
    """X.4.10.10 — registry is complete and each entry is the canonical blob."""

    def test_metadata_volume_registry_contains_expected_keys(self):
        expected_keys = {
            "ingress", "safety", "governor", "provider",
            "memory", "persona", "cluster", "finalize", "custom",
        }
        self.assertEqual(set(METADATA_VOLUME_FIXTURES.keys()), expected_keys)

        # Registry entries are the canonical module-level constants (identity)
        self.assertIs(METADATA_VOLUME_FIXTURES["ingress"],  INGRESS_METADATA_LARGE)
        self.assertIs(METADATA_VOLUME_FIXTURES["safety"],   SAFETY_METADATA_LARGE)
        self.assertIs(METADATA_VOLUME_FIXTURES["governor"], GOVERNOR_METADATA_LARGE)
        self.assertIs(METADATA_VOLUME_FIXTURES["provider"], PROVIDER_METADATA_LARGE)
        self.assertIs(METADATA_VOLUME_FIXTURES["memory"],   MEMORY_METADATA_LARGE)
        self.assertIs(METADATA_VOLUME_FIXTURES["persona"],  PERSONA_METADATA_LARGE)
        self.assertIs(METADATA_VOLUME_FIXTURES["cluster"],  CLUSTER_METADATA_LARGE)
        self.assertIs(METADATA_VOLUME_FIXTURES["finalize"], FINALIZE_METADATA_LARGE)
        self.assertIs(METADATA_VOLUME_FIXTURES["custom"],   CUSTOM_STAGE_METADATA_LARGE)

        # Library version tag is present
        self.assertEqual(METADATA_VOLUME_LIBRARY_VERSION, "x4.10.10")


if __name__ == "__main__":
    unittest.main()
