"""Tests for X.4.10.8 canonical custom stage fixtures.

Validates determinism, correctness, and internal consistency of all custom
stage fixture definitions in canonical_custom_stages.py.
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
    CUSTOM_STAGE_LIBRARY_VERSION,
    CUSTOM_STAGE_ORDERS,
    CUSTOM_STAGE_OUTPUTS,
    CUSTOM_STAGE_ORDER_LONG,
    CUSTOM_STAGE_ORDER_SIMPLE,
    custom_analytics_handler,
    custom_postprocess_handler,
    custom_preprocess_handler,
)
from tests.fixtures.canonical_metadata import (
    CUSTOM_STAGE_METADATA_SCHEMA,
    validate_metadata_shape,
)


class TestCustomStageHandlersAreDeterministic(unittest.TestCase):
    """X.4.10.8 — handlers are pure, deterministic, and produce stable output."""

    def test_custom_stage_handlers_are_deterministic(self):
        sentinel = object()

        # Each handler returns the same result regardless of input or call count
        for _ in range(3):
            self.assertEqual(
                custom_preprocess_handler(sentinel),
                {"output": "preprocessed_input", "metadata": {"custom_stage": "preprocess"}},
            )
            self.assertEqual(
                custom_analytics_handler(sentinel),
                {"output": "analytics_result", "metadata": {"custom_stage": "analytics"}},
            )
            self.assertEqual(
                custom_postprocess_handler(sentinel),
                {"output": "postprocessed_output", "metadata": {"custom_stage": "postprocess"}},
            )

        # Inputs are not mutated
        mutable_input = {"data": "original"}
        custom_preprocess_handler(mutable_input)
        self.assertEqual(mutable_input, {"data": "original"})

        # Each call returns a fresh dict (no shared state between calls)
        result_a = custom_preprocess_handler(None)
        result_b = custom_preprocess_handler(None)
        self.assertIsNot(result_a, result_b)


class TestCustomStageMetadataShapesAreCorrect(unittest.TestCase):
    """X.4.10.8 — handler metadata satisfies the X.4.10.4 custom stage schema."""

    def test_custom_stage_metadata_shapes_are_correct(self):
        handlers = [
            custom_preprocess_handler,
            custom_analytics_handler,
            custom_postprocess_handler,
        ]
        for handler in handlers:
            result = handler(None)
            metadata = result["metadata"]
            self.assertTrue(
                validate_metadata_shape(metadata, CUSTOM_STAGE_METADATA_SCHEMA),
                msg=f"Metadata {metadata!r} does not satisfy CUSTOM_STAGE_METADATA_SCHEMA",
            )
            # Schema requires "custom_stage" key of type str
            self.assertIn("custom_stage", metadata)
            self.assertIsInstance(metadata["custom_stage"], str)
            self.assertTrue(metadata["custom_stage"].isascii())

        # Output fixture constants also satisfy the schema
        for output in (CUSTOM_PREPROCESS_OUTPUT, CUSTOM_ANALYTICS_OUTPUT, CUSTOM_POSTPROCESS_OUTPUT):
            self.assertTrue(
                validate_metadata_shape(output["metadata"], CUSTOM_STAGE_METADATA_SCHEMA),
                msg=f"Output metadata {output['metadata']!r} does not satisfy schema",
            )


class TestCustomStageOutputsMatchHandlers(unittest.TestCase):
    """X.4.10.8 — fixture output constants are identical to handler return values."""

    def test_custom_stage_outputs_match_handlers(self):
        pairs = [
            (custom_preprocess_handler, CUSTOM_PREPROCESS_OUTPUT),
            (custom_analytics_handler, CUSTOM_ANALYTICS_OUTPUT),
            (custom_postprocess_handler, CUSTOM_POSTPROCESS_OUTPUT),
        ]
        for handler, expected_output in pairs:
            self.assertEqual(handler(None), expected_output)

        # Registry outputs also match handlers
        self.assertEqual(
            CUSTOM_STAGE_HANDLERS[CUSTOM_PREPROCESS](None),
            CUSTOM_STAGE_OUTPUTS[CUSTOM_PREPROCESS],
        )
        self.assertEqual(
            CUSTOM_STAGE_HANDLERS[CUSTOM_ANALYTICS](None),
            CUSTOM_STAGE_OUTPUTS[CUSTOM_ANALYTICS],
        )
        self.assertEqual(
            CUSTOM_STAGE_HANDLERS[CUSTOM_POSTPROCESS](None),
            CUSTOM_STAGE_OUTPUTS[CUSTOM_POSTPROCESS],
        )


class TestCustomStageOrderingsAreDeterministic(unittest.TestCase):
    """X.4.10.8 — ordering patterns are stable, ASCII-only, and documented."""

    def test_custom_stage_orderings_are_deterministic(self):
        # Simple ordering: 11 stages, starts with preprocess, ends with finalize
        self.assertEqual(len(CUSTOM_STAGE_ORDER_SIMPLE), 11)
        self.assertEqual(CUSTOM_STAGE_ORDER_SIMPLE[0], CUSTOM_PREPROCESS)
        self.assertEqual(CUSTOM_STAGE_ORDER_SIMPLE[-1], "finalize")
        self.assertIn(CUSTOM_ANALYTICS, CUSTOM_STAGE_ORDER_SIMPLE)
        self.assertIn(CUSTOM_POSTPROCESS, CUSTOM_STAGE_ORDER_SIMPLE)

        # Long ordering: 16 stages, starts with preprocess, ends with finalize
        self.assertEqual(len(CUSTOM_STAGE_ORDER_LONG), 16)
        self.assertEqual(CUSTOM_STAGE_ORDER_LONG[0], CUSTOM_PREPROCESS)
        self.assertEqual(CUSTOM_STAGE_ORDER_LONG[-1], "finalize")

        # All stage identifiers are ASCII strings
        for stage in CUSTOM_STAGE_ORDER_SIMPLE + CUSTOM_STAGE_ORDER_LONG:
            self.assertIsInstance(stage, str)
            self.assertTrue(stage.isascii(), f"Non-ASCII stage identifier: {stage!r}")

        # Idempotent on repeated access
        self.assertEqual(CUSTOM_STAGE_ORDER_SIMPLE, CUSTOM_STAGE_ORDER_SIMPLE)
        self.assertEqual(CUSTOM_STAGE_ORDER_LONG, CUSTOM_STAGE_ORDER_LONG)

        # Core canonical stages are present in both orderings
        for core_stage in ("ingress", "safety", "governor", "provider", "memory", "finalize"):
            self.assertIn(core_stage, CUSTOM_STAGE_ORDER_SIMPLE, msg=f"Missing {core_stage!r} in simple order")
            self.assertIn(core_stage, CUSTOM_STAGE_ORDER_LONG, msg=f"Missing {core_stage!r} in long order")


class TestCustomStageRegistryContainsExpectedKeys(unittest.TestCase):
    """X.4.10.8 — registries are complete and structurally sound."""

    def test_custom_stage_registry_contains_expected_keys(self):
        canonical_ids = {CUSTOM_PREPROCESS, CUSTOM_ANALYTICS, CUSTOM_POSTPROCESS}

        # Handler registry
        self.assertEqual(set(CUSTOM_STAGE_HANDLERS.keys()), canonical_ids)
        for stage_id, handler in CUSTOM_STAGE_HANDLERS.items():
            self.assertTrue(callable(handler), msg=f"Handler for {stage_id!r} is not callable")

        # Output registry
        self.assertEqual(set(CUSTOM_STAGE_OUTPUTS.keys()), canonical_ids)
        for stage_id, output in CUSTOM_STAGE_OUTPUTS.items():
            self.assertIn("output", output)
            self.assertIn("metadata", output)

        # Order registry
        self.assertIn("simple", CUSTOM_STAGE_ORDERS)
        self.assertIn("long", CUSTOM_STAGE_ORDERS)
        self.assertIs(CUSTOM_STAGE_ORDERS["simple"], CUSTOM_STAGE_ORDER_SIMPLE)
        self.assertIs(CUSTOM_STAGE_ORDERS["long"], CUSTOM_STAGE_ORDER_LONG)

        # Library version
        self.assertEqual(CUSTOM_STAGE_LIBRARY_VERSION, "x4.10.8")


if __name__ == "__main__":
    unittest.main()
