"""Tests for X.4.10.11 canonical error-storm fixtures.

Validates determinism, correctness, and internal consistency of all error-storm
fixture definitions in canonical_error_storm.py.
"""

import unittest

from tests.fixtures.canonical_error_storm import (
    ERROR_BUNDLES,
    ERROR_STORM_CLUSTER_FIRST,
    ERROR_STORM_FIXTURES,
    ERROR_STORM_GOVERNOR_FIRST,
    ERROR_STORM_HALTING_EXPECTATIONS,
    ERROR_STORM_LIBRARY_VERSION,
    ERROR_STORM_MEMORY_FIRST,
    ERROR_STORM_PERSONA_FIRST,
    ERROR_STORM_PROVIDER_FIRST,
    ERROR_STORM_SAFETY_FIRST,
    ERROR_STORM_SCENA_OVERLAYS,
    HALTING_PRECEDENCE,
    overlay_error_storm,
)
from tests.fixtures.canonical_errors import (
    CLUSTER_ERROR,
    CLUSTER_ERROR_METADATA,
    GOVERNOR_ERROR,
    GOVERNOR_ERROR_METADATA,
    MEMORY_ERROR,
    MEMORY_ERROR_METADATA,
    PERSONA_ERROR,
    PERSONA_ERROR_METADATA,
    PROVIDER_ERROR,
    PROVIDER_ERROR_METADATA,
    SAFETY_ERROR,
    SAFETY_ERROR_METADATA,
)


_VARIANT_KEYS = [
    "safety_first", "governor_first", "provider_first",
    "memory_first", "persona_first", "cluster_first",
]

_ALL_SUBSYSTEMS = ["safety", "governor", "provider", "memory", "persona", "cluster"]

_FAILURE_MAPS = {
    "safety_first":   ERROR_STORM_SAFETY_FIRST,
    "governor_first": ERROR_STORM_GOVERNOR_FIRST,
    "provider_first": ERROR_STORM_PROVIDER_FIRST,
    "memory_first":   ERROR_STORM_MEMORY_FIRST,
    "persona_first":  ERROR_STORM_PERSONA_FIRST,
    "cluster_first":  ERROR_STORM_CLUSTER_FIRST,
}


class TestFailureMapsAreDeterministic(unittest.TestCase):
    """X.4.10.11 — failure maps are stable, complete, and bool-valued."""

    def test_failure_maps_are_deterministic(self):
        for variant, fmap in _FAILURE_MAPS.items():
            # Exactly the 6 subsystem keys, no extras
            self.assertEqual(
                set(fmap.keys()), set(_ALL_SUBSYSTEMS),
                msg=f"{variant!r} failure map has unexpected keys",
            )
            # All values are bools
            for subsystem, failing in fmap.items():
                self.assertIsInstance(
                    failing, bool,
                    msg=f"{variant!r}[{subsystem!r}] is not a bool",
                )

        # Safety-first: all subsystems fail
        self.assertTrue(all(ERROR_STORM_SAFETY_FIRST.values()))

        # Cluster-first: only cluster fails
        self.assertEqual(
            [k for k, v in ERROR_STORM_CLUSTER_FIRST.items() if v],
            ["cluster"],
        )

        # Successive variants have exactly one fewer failing subsystem
        prev_failing = sum(v for v in ERROR_STORM_SAFETY_FIRST.values())
        for variant in _VARIANT_KEYS[1:]:
            curr_failing = sum(v for v in _FAILURE_MAPS[variant].values())
            self.assertLess(curr_failing, prev_failing,
                            msg=f"{variant!r} does not have fewer failures than its predecessor")
            prev_failing = curr_failing

        # Idempotent on repeated access
        self.assertIs(ERROR_STORM_SAFETY_FIRST, ERROR_STORM_SAFETY_FIRST)


class TestHaltingPrecedenceIsCorrect(unittest.TestCase):
    """X.4.10.11 — HALTING_PRECEDENCE is the canonical 6-entry ordered list."""

    def test_halting_precedence_is_correct(self):
        self.assertEqual(HALTING_PRECEDENCE, [
            "safety",
            "governor",
            "provider",
            "memory",
            "persona",
            "cluster",
        ])
        # Exactly 6 entries, all ASCII strings
        self.assertEqual(len(HALTING_PRECEDENCE), 6)
        for entry in HALTING_PRECEDENCE:
            self.assertIsInstance(entry, str)
            self.assertTrue(entry.isascii())

        # Registry exposes the same object
        self.assertIs(ERROR_STORM_FIXTURES["precedence"], HALTING_PRECEDENCE)


class TestExpectedHaltingStageMatchesPrecedence(unittest.TestCase):
    """X.4.10.11 — halting expectations match the precedence-derived first failure."""

    def test_expected_halting_stage_matches_precedence(self):
        self.assertEqual(set(ERROR_STORM_HALTING_EXPECTATIONS.keys()), set(_VARIANT_KEYS))

        for variant, fmap in _FAILURE_MAPS.items():
            # The expected halting stage is the first entry in HALTING_PRECEDENCE that is failing
            expected = next(s for s in HALTING_PRECEDENCE if fmap[s])
            self.assertEqual(
                ERROR_STORM_HALTING_EXPECTATIONS[variant], expected,
                msg=f"Halting expectation for {variant!r} does not match precedence-derived stage",
            )


class TestErrorBundlesMatchCanonicalErrors(unittest.TestCase):
    """X.4.10.11 — ERROR_BUNDLES are exactly the X.4.10.5 canonical pairs."""

    def test_error_bundles_match_canonical_errors(self):
        self.assertEqual(set(ERROR_BUNDLES.keys()), set(_ALL_SUBSYSTEMS))

        canonical_pairs = {
            "safety":   (SAFETY_ERROR,   SAFETY_ERROR_METADATA),
            "governor": (GOVERNOR_ERROR, GOVERNOR_ERROR_METADATA),
            "provider": (PROVIDER_ERROR, PROVIDER_ERROR_METADATA),
            "memory":   (MEMORY_ERROR,   MEMORY_ERROR_METADATA),
            "persona":  (PERSONA_ERROR,  PERSONA_ERROR_METADATA),
            "cluster":  (CLUSTER_ERROR,  CLUSTER_ERROR_METADATA),
        }

        for subsystem, (error_obj, metadata) in ERROR_BUNDLES.items():
            expected_error, expected_metadata = canonical_pairs[subsystem]
            # Error objects are the canonical singleton instances
            self.assertIs(error_obj, expected_error,
                          msg=f"ERROR_BUNDLES[{subsystem!r}] error is not the canonical singleton")
            # Metadata dicts equal the canonical metadata
            self.assertEqual(metadata, expected_metadata,
                             msg=f"ERROR_BUNDLES[{subsystem!r}] metadata does not match canonical")

        # Each bundle is a 2-tuple
        for subsystem, bundle in ERROR_BUNDLES.items():
            self.assertIsInstance(bundle, tuple, msg=f"Bundle for {subsystem!r} is not a tuple")
            self.assertEqual(len(bundle), 2, msg=f"Bundle for {subsystem!r} is not a 2-tuple")


class TestScenaOverlaysApplyCorrectly(unittest.TestCase):
    """X.4.10.11 — overlays inject failure_map and halting_precedence into a copy."""

    def _make_base_scena(self) -> dict:
        return {"name": "test_scena", "stages": ["safety", "provider"]}

    def test_scena_overlays_apply_correctly(self):
        self.assertEqual(set(ERROR_STORM_SCENA_OVERLAYS.keys()), set(_VARIANT_KEYS))

        base = self._make_base_scena()

        for variant in _VARIANT_KEYS:
            overlay_fn = ERROR_STORM_SCENA_OVERLAYS[variant]
            self.assertTrue(callable(overlay_fn),
                            msg=f"Overlay for {variant!r} is not callable")

            result = overlay_fn(base)

            # Overlay injects both required keys
            self.assertIn("error_injection", result,
                          msg=f"{variant!r} overlay missing 'error_injection'")
            self.assertIn("halting_precedence", result,
                          msg=f"{variant!r} overlay missing 'halting_precedence'")

            # error_injection matches the canonical failure map for this variant
            self.assertEqual(result["error_injection"], _FAILURE_MAPS[variant])

            # halting_precedence is the canonical ordering
            self.assertEqual(result["halting_precedence"], HALTING_PRECEDENCE)

            # Original scena is not mutated
            self.assertNotIn("error_injection", base)
            self.assertNotIn("halting_precedence", base)

            # Result is a distinct object (deep copy)
            self.assertIsNot(result, base)

        # overlay_error_storm directly: result has the correct structure
        direct = overlay_error_storm(base, ERROR_STORM_PROVIDER_FIRST)
        self.assertEqual(direct["error_injection"], ERROR_STORM_PROVIDER_FIRST)
        self.assertEqual(direct["halting_precedence"], HALTING_PRECEDENCE)
        self.assertIsNot(direct, base)

        # Existing scena keys are preserved
        self.assertEqual(direct["name"], "test_scena")
        self.assertEqual(direct["stages"], ["safety", "provider"])


class TestErrorStormRegistryContainsExpectedKeys(unittest.TestCase):
    """X.4.10.11 — registry is complete and structurally sound."""

    def test_error_storm_registry_contains_expected_keys(self):
        required_top_keys = {
            "failure_maps", "halting_expectations", "overlays",
            "error_bundles", "precedence",
        }
        self.assertEqual(set(ERROR_STORM_FIXTURES.keys()), required_top_keys)

        # failure_maps sub-registry
        self.assertEqual(
            set(ERROR_STORM_FIXTURES["failure_maps"].keys()), set(_VARIANT_KEYS)
        )
        for variant in _VARIANT_KEYS:
            self.assertIs(
                ERROR_STORM_FIXTURES["failure_maps"][variant],
                _FAILURE_MAPS[variant],
            )

        # halting_expectations sub-registry
        self.assertIs(
            ERROR_STORM_FIXTURES["halting_expectations"],
            ERROR_STORM_HALTING_EXPECTATIONS,
        )

        # overlays sub-registry
        self.assertIs(ERROR_STORM_FIXTURES["overlays"], ERROR_STORM_SCENA_OVERLAYS)

        # error_bundles sub-registry
        self.assertIs(ERROR_STORM_FIXTURES["error_bundles"], ERROR_BUNDLES)

        # precedence entry
        self.assertIs(ERROR_STORM_FIXTURES["precedence"], HALTING_PRECEDENCE)

        # Library version
        self.assertEqual(ERROR_STORM_LIBRARY_VERSION, "x4.10.11")


if __name__ == "__main__":
    unittest.main()
