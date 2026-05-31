"""Tests for X.4.10.9 canonical long-pipeline fixtures.

Validates determinism, correctness, and internal consistency of all long-pipeline
fixture definitions in canonical_long_pipeline.py.
"""

import unittest

from tests.fixtures.canonical_custom_stages import (
    CUSTOM_ANALYTICS,
    CUSTOM_ANALYTICS_OUTPUT,
    CUSTOM_POSTPROCESS,
    CUSTOM_POSTPROCESS_OUTPUT,
    CUSTOM_PREPROCESS,
    CUSTOM_PREPROCESS_OUTPUT,
    CUSTOM_STAGE_HANDLERS,
)
from tests.fixtures.canonical_long_pipeline import (
    LONG_PIPELINE_20,
    LONG_PIPELINE_50,
    LONG_PIPELINE_FIXTURES,
    LONG_PIPELINE_LIBRARY_VERSION,
    LONG_PIPELINE_METADATA,
    LONG_PIPELINE_OUTPUTS,
)
from tests.fixtures.canonical_metadata import (
    CUSTOM_STAGE_METADATA_SCHEMA,
    validate_metadata_shape,
)
from tests.fixtures.canonical_mocks import (
    CLUSTER_SUCCESS,
    FINALIZE_SUCCESS,
    GOVERNOR_SUCCESS,
    INGRESS_SUCCESS,
    MEMORY_SUCCESS,
    PERSONA_SUCCESS,
    PROVIDER_SUCCESS,
    SAFETY_SUCCESS,
)


# All valid stage type identifiers
_KNOWN_STAGES = frozenset({
    CUSTOM_PREPROCESS, CUSTOM_ANALYTICS, CUSTOM_POSTPROCESS,
    "ingress", "safety", "governor", "provider",
    "memory", "persona", "cluster", "finalize",
})

# Core stages that must appear in every long pipeline
_CORE_STAGES = ("ingress", "safety", "governor", "provider", "memory", "finalize")


class TestLongPipelineOrderingIsDeterministic(unittest.TestCase):
    """X.4.10.9 — stage orderings are stable and correctly bounded."""

    def test_long_pipeline_ordering_is_deterministic(self):
        # Lengths are exact
        self.assertEqual(len(LONG_PIPELINE_20), 20)
        self.assertEqual(len(LONG_PIPELINE_50), 50)

        # Both pipelines end with "finalize"
        self.assertEqual(LONG_PIPELINE_20[-1], "finalize")
        self.assertEqual(LONG_PIPELINE_50[-1], "finalize")

        # Both pipelines start with a custom stage
        self.assertIn(LONG_PIPELINE_20[0], {CUSTOM_PREPROCESS, CUSTOM_ANALYTICS, CUSTOM_POSTPROCESS})
        self.assertIn(LONG_PIPELINE_50[0], {CUSTOM_PREPROCESS, CUSTOM_ANALYTICS, CUSTOM_POSTPROCESS})

        # Idempotent on repeated access
        self.assertEqual(LONG_PIPELINE_20, LONG_PIPELINE_20)
        self.assertEqual(LONG_PIPELINE_50, LONG_PIPELINE_50)

        # All stages are ASCII strings
        for stage in LONG_PIPELINE_20 + LONG_PIPELINE_50:
            self.assertIsInstance(stage, str)
            self.assertTrue(stage.isascii(), f"Non-ASCII stage: {stage!r}")


class TestLongPipelineContainsValidStageTypes(unittest.TestCase):
    """X.4.10.9 — every stage identifier is from the known canonical set."""

    def test_long_pipeline_contains_valid_stage_types(self):
        for stage in LONG_PIPELINE_20:
            self.assertIn(stage, _KNOWN_STAGES, msg=f"Unknown stage in 20-stage pipeline: {stage!r}")
        for stage in LONG_PIPELINE_50:
            self.assertIn(stage, _KNOWN_STAGES, msg=f"Unknown stage in 50-stage pipeline: {stage!r}")

        # Core stages are all present in both pipelines
        for core in _CORE_STAGES:
            self.assertIn(core, LONG_PIPELINE_20, msg=f"Core stage {core!r} missing from 20-stage pipeline")
            self.assertIn(core, LONG_PIPELINE_50, msg=f"Core stage {core!r} missing from 50-stage pipeline")

        # Custom stages appear multiple times in the large pipeline (stress characteristic)
        self.assertGreater(LONG_PIPELINE_50.count(CUSTOM_ANALYTICS), 1)
        self.assertGreater(LONG_PIPELINE_50.count(CUSTOM_PREPROCESS), 1)


class TestLongPipelineOutputsMatchExpected(unittest.TestCase):
    """X.4.10.9 — output map agrees with X.4.10.3 and X.4.10.8 constants."""

    def test_long_pipeline_outputs_match_expected(self):
        # Output map covers all known stage types
        self.assertEqual(set(LONG_PIPELINE_OUTPUTS.keys()), _KNOWN_STAGES)

        # Core stage values match X.4.10.3 success fixtures
        self.assertIs(LONG_PIPELINE_OUTPUTS["ingress"], INGRESS_SUCCESS)
        self.assertIs(LONG_PIPELINE_OUTPUTS["safety"], SAFETY_SUCCESS)
        self.assertIs(LONG_PIPELINE_OUTPUTS["governor"], GOVERNOR_SUCCESS)
        self.assertIs(LONG_PIPELINE_OUTPUTS["provider"], PROVIDER_SUCCESS)
        self.assertIs(LONG_PIPELINE_OUTPUTS["memory"], MEMORY_SUCCESS)
        self.assertIs(LONG_PIPELINE_OUTPUTS["persona"], PERSONA_SUCCESS)
        self.assertIs(LONG_PIPELINE_OUTPUTS["cluster"], CLUSTER_SUCCESS)
        self.assertIs(LONG_PIPELINE_OUTPUTS["finalize"], FINALIZE_SUCCESS)

        # Custom stage values match X.4.10.8 output constants
        self.assertIs(LONG_PIPELINE_OUTPUTS[CUSTOM_PREPROCESS], CUSTOM_PREPROCESS_OUTPUT)
        self.assertIs(LONG_PIPELINE_OUTPUTS[CUSTOM_ANALYTICS], CUSTOM_ANALYTICS_OUTPUT)
        self.assertIs(LONG_PIPELINE_OUTPUTS[CUSTOM_POSTPROCESS], CUSTOM_POSTPROCESS_OUTPUT)

        # Custom stage entries also match handler return values (cross-validates X.4.10.8)
        for stage_id in (CUSTOM_PREPROCESS, CUSTOM_ANALYTICS, CUSTOM_POSTPROCESS):
            self.assertEqual(
                LONG_PIPELINE_OUTPUTS[stage_id],
                CUSTOM_STAGE_HANDLERS[stage_id](None),
            )


class TestLongPipelineMetadataShapesAreCorrect(unittest.TestCase):
    """X.4.10.9 — metadata schema map agrees with X.4.10.4 schemas."""

    def test_long_pipeline_metadata_shapes_are_correct(self):
        # Metadata map covers all known stage types
        self.assertEqual(set(LONG_PIPELINE_METADATA.keys()), _KNOWN_STAGES)

        # Custom stage keys all map to the canonical custom stage schema
        for custom_id in (CUSTOM_PREPROCESS, CUSTOM_ANALYTICS, CUSTOM_POSTPROCESS):
            self.assertIs(
                LONG_PIPELINE_METADATA[custom_id],
                CUSTOM_STAGE_METADATA_SCHEMA,
                msg=f"{custom_id!r} should map to CUSTOM_STAGE_METADATA_SCHEMA",
            )

        # Spot-check: actual custom stage output metadata satisfies its schema
        for stage_id in (CUSTOM_PREPROCESS, CUSTOM_ANALYTICS, CUSTOM_POSTPROCESS):
            output = LONG_PIPELINE_OUTPUTS[stage_id]
            schema = LONG_PIPELINE_METADATA[stage_id]
            self.assertTrue(
                validate_metadata_shape(output["metadata"], schema),
                msg=f"Output metadata for {stage_id!r} does not satisfy its schema",
            )

        # All schema values are dicts mapping str → type
        for stage_id, schema in LONG_PIPELINE_METADATA.items():
            self.assertIsInstance(schema, dict, msg=f"Schema for {stage_id!r} is not a dict")
            for key, val_type in schema.items():
                self.assertIsInstance(key, str)
                self.assertIsInstance(val_type, type)


class TestLongPipelineRegistryContainsExpectedKeys(unittest.TestCase):
    """X.4.10.9 — registry is complete with correct structure."""

    def test_long_pipeline_registry_contains_expected_keys(self):
        self.assertIn("20_stage", LONG_PIPELINE_FIXTURES)
        self.assertIn("50_stage", LONG_PIPELINE_FIXTURES)

        required_keys = {"order", "outputs", "metadata"}
        for fixture_key in ("20_stage", "50_stage"):
            fixture = LONG_PIPELINE_FIXTURES[fixture_key]
            self.assertEqual(set(fixture.keys()), required_keys,
                             msg=f"Missing keys in {fixture_key!r} fixture")

        # Order lists are the canonical sequences (identity check)
        self.assertIs(LONG_PIPELINE_FIXTURES["20_stage"]["order"], LONG_PIPELINE_20)
        self.assertIs(LONG_PIPELINE_FIXTURES["50_stage"]["order"], LONG_PIPELINE_50)

        # Both fixtures share the same output and metadata maps
        self.assertIs(
            LONG_PIPELINE_FIXTURES["20_stage"]["outputs"],
            LONG_PIPELINE_FIXTURES["50_stage"]["outputs"],
        )
        self.assertIs(
            LONG_PIPELINE_FIXTURES["20_stage"]["metadata"],
            LONG_PIPELINE_FIXTURES["50_stage"]["metadata"],
        )

        # Library version is present
        self.assertEqual(LONG_PIPELINE_LIBRARY_VERSION, "x4.10.9")


if __name__ == "__main__":
    unittest.main()
